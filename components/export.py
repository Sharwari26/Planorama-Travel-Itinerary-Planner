"""
Export functionality for Travel Itinerary Planner
Export itineraries to PDF, JSON, and other formats
"""
 
import streamlit as st
import json
from datetime import datetime
from fpdf import FPDF
import io

class ItineraryPDF(FPDF):
    """Custom PDF class for itinerary generation"""
    
    def header(self):
        """PDF Header"""
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Travel Itinerary', 0, 1, 'C')
        self.ln(5)
    
    def footer(self):
        """PDF Footer"""
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')
    
    def chapter_title(self, title):
        """Add chapter title"""
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(102, 126, 234)
        self.set_text_color(255, 255, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)
    
    def chapter_body(self, body):
        """Add chapter body"""
        self.set_font('Arial', '', 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 8, body)
        self.ln()

def export_to_json(itinerary, filename=None):
    """
    Export itinerary to JSON format
    
    Args:
        itinerary: Itinerary dictionary
        filename: Optional filename (default: auto-generated)
    
    Returns:
        str: JSON string
    """
    if filename is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"itinerary_{timestamp}.json"
    
    # Format for export
    export_data = {
        'title': f"{itinerary['num_days']}-Day {itinerary['destination']} Itinerary",
        'destination': itinerary['destination'],
        'duration_days': itinerary['num_days'],
        'generated_on': datetime.now().isoformat(),
        'summary': itinerary.get('summary', {}),
        'itinerary': []
    }
    
    for day in itinerary.get('days', []):
        day_data = {
            'day': day['day'],
            'date': day['date'],
            'estimated_budget': day['estimated_budget'],
            'total_time': day['total_time'],
            'attractions': []
        }
        
        for attr in day['attractions']:
            attraction_data = {
                'name': attr['name'],
                'type': attr['type'],
                'city': attr['city'],
                'description': attr['description'],
                'estimated_time': attr['estimated_time'],
                'budget_category': attr['budget'],
                'best_time': attr.get('best_time', 'Anytime')
            }
            day_data['attractions'].append(attraction_data)
        
        export_data['itinerary'].append(day_data)
    
    # Convert to JSON
    json_str = json.dumps(export_data, indent=2, ensure_ascii=False)
    
    return json_str

def export_to_pdf(itinerary):
    """
    Export itinerary to PDF format
    
    Args:
        itinerary: Itinerary dictionary
    
    Returns:
        bytes: PDF file as bytes
    """
    pdf = ItineraryPDF()
    pdf.add_page()
    
    # Title section
    pdf.set_font('Arial', 'B', 20)
    pdf.cell(0, 15, f"{itinerary['num_days']}-Day Trip to {itinerary['destination']}", 0, 1, 'C')
    pdf.ln(5)
    
    # Summary section
    pdf.chapter_title('Trip Summary')
    summary_text = f"""
Destination: {itinerary['destination']}
Duration: {itinerary['num_days']} days
Start Date: {itinerary['start_date']}
Total Attractions: {itinerary['summary']['total_attractions']}
Estimated Budget: Rs. {itinerary['summary']['total_budget']:,}
Best Season: {itinerary['summary']['best_season']}
Generated on: {datetime.now().strftime('%B %d, %Y at %H:%M')}
    """
    pdf.chapter_body(summary_text.strip())
    
    # Day-wise itinerary
    for day_info in itinerary.get('days', []):
        pdf.add_page()
        
        # Day header
        pdf.chapter_title(f"Day {day_info['day']} - {day_info['date']}")
        
        # Day summary
        day_summary = f"Estimated Budget: Rs. {day_info['estimated_budget']:,}\nTotal Time: {day_info['total_time']}\n"
        pdf.set_font('Arial', 'I', 10)
        pdf.multi_cell(0, 6, day_summary)
        pdf.ln(3)
        
        # Attractions
        for idx, attraction in enumerate(day_info['attractions'], 1):
            # Attraction name
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, f"{idx}. {attraction['name']}", 0, 1)
            
            # Attraction details
            pdf.set_font('Arial', '', 10)
            details = f"""
Location: {attraction['city']}
Type: {attraction['type']}
Duration: {attraction['estimated_time']}
Budget: {attraction['budget']}
Best Time: {attraction.get('best_time', 'Anytime')}

{attraction['description']}
            """
            pdf.multi_cell(0, 6, details.strip())
            pdf.ln(5)
    
    # Travel tips
    pdf.add_page()
    pdf.chapter_title('Travel Tips')
    tips = """
- Book accommodations in advance, especially during peak season
- Carry sufficient cash as some places may not accept cards
- Download offline maps before traveling
- Start your day early to avoid crowds at popular attractions
- Try local cuisine at recommended restaurants
- Dress appropriately for religious sites
- Keep emergency contacts handy
- Stay hydrated and carry water bottles
    """
    pdf.chapter_body(tips.strip())
    
    # Output PDF to bytes
    pdf_output = pdf.output(dest='S').encode('latin1')
    return pdf_output

def create_download_button_json(itinerary, button_text="📥 Download as JSON"):
    """
    Create a Streamlit download button for JSON export
    
    Args:
        itinerary: Itinerary dictionary
        button_text: Text for the button
    
    Returns:
        bool: True if button was clicked
    """
    json_str = export_to_json(itinerary)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"itinerary_{itinerary['destination']}_{timestamp}.json"
    
    return st.download_button(
        label=button_text,
        data=json_str,
        file_name=filename,
        mime='application/json'
    )

def create_download_button_pdf(itinerary, button_text="📥 Download as PDF"):
    """
    Create a Streamlit download button for PDF export
    
    Args:
        itinerary: Itinerary dictionary
        button_text: Text for the button
    
    Returns:
        bool: True if button was clicked
    """
    try:
        pdf_bytes = export_to_pdf(itinerary)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"itinerary_{itinerary['destination']}_{timestamp}.pdf"
        
        return st.download_button(
            label=button_text,
            data=pdf_bytes,
            file_name=filename,
            mime='application/pdf'
        )
    except Exception as e:
        st.error(f"Error generating PDF: {str(e)}")
        return False

def export_to_text(itinerary):
    """
    Export itinerary to plain text format
    
    Args:
        itinerary: Itinerary dictionary
    
    Returns:
        str: Text representation
    """
    text = f"""
{'=' * 70}
{itinerary['num_days']}-DAY TRIP TO {itinerary['destination'].upper()}
{'=' * 70}

TRIP SUMMARY
------------
Destination: {itinerary['destination']}
Duration: {itinerary['num_days']} days
Start Date: {itinerary['start_date']}
Total Attractions: {itinerary['summary']['total_attractions']}
Estimated Budget: Rs. {itinerary['summary']['total_budget']:,}
Best Season: {itinerary['summary']['best_season']}
Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}

"""
    
    for day_info in itinerary.get('days', []):
        text += f"\n{'=' * 70}\n"
        text += f"DAY {day_info['day']} - {day_info['date']}\n"
        text += f"{'=' * 70}\n"
        text += f"Budget: Rs. {day_info['estimated_budget']:,} | Duration: {day_info['total_time']}\n\n"
        
        for idx, attraction in enumerate(day_info['attractions'], 1):
            text += f"{idx}. {attraction['name']}\n"
            text += f"   Location: {attraction['city']}\n"
            text += f"   Type: {attraction['type']}\n"
            text += f"   Duration: {attraction['estimated_time']}\n"
            text += f"   Budget: {attraction['budget']}\n"
            text += f"   Description: {attraction['description']}\n\n"
    
    text += f"\n{'=' * 70}\n"
    text += "TRAVEL TIPS\n"
    text += f"{'=' * 70}\n"
    text += """
- Book accommodations in advance
- Carry sufficient cash
- Download offline maps
- Start early to avoid crowds
- Try local cuisine
- Dress appropriately for religious sites
- Stay hydrated
    """
    
    return text

def create_download_button_text(itinerary, button_text="📥 Download as Text"):
    """
    Create a Streamlit download button for text export
    
    Args:
        itinerary: Itinerary dictionary
        button_text: Text for the button
    
    Returns:
        bool: True if button was clicked
    """
    text_content = export_to_text(itinerary)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"itinerary_{itinerary['destination']}_{timestamp}.txt"
    
    return st.download_button(
        label=button_text,
        data=text_content,
        file_name=filename,
        mime='text/plain'
    )

def render_export_options(itinerary):
    """
    Render all export options in a nice layout
    
    Args:
        itinerary: Itinerary dictionary
    """
    st.markdown("### 📥 Export Your Itinerary")
    st.markdown("Download your personalized travel plan in your preferred format:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 📄 PDF Format")
        st.markdown("*Professional printable document*")
        create_download_button_pdf(itinerary, "Download PDF")
    
    with col2:
        st.markdown("#### 💾 JSON Format")
        st.markdown("*Structured data format*")
        create_download_button_json(itinerary, "Download JSON")
    
    with col3:
        st.markdown("#### 📝 Text Format")
        st.markdown("*Simple plain text*")
        create_download_button_text(itinerary, "Download TXT")

def share_itinerary_link(itinerary):
    """
    Generate shareable link (placeholder for future implementation)
    
    Args:
        itinerary: Itinerary dictionary
    
    Returns:
        str: Shareable link
    """
    # This would require a backend to store itineraries
    # For now, return a placeholder
    return "Feature coming soon!"

if __name__ == "__main__":
    # Test the export component
    print("Export component loaded successfully!")