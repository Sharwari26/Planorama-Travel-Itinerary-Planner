import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from itinerary_generator import ItineraryGenerator
from flashcards import FlashcardGenerator

# Page configuration
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #FF6B6B;
        --secondary-color: #4ECDC4;
        --accent-color: #FFE66D;
        --dark-bg: #1A1A2E;
        --light-bg: #F8F9FA;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .main-header h1 {
        color: white;
        font-size: 3rem;
        font-weight: 800;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        color: #E0E7FF;
        font-size: 1.2rem;
        margin-top: 0.5rem;
    }
    
    /* Card styling */
    .stCard {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .stCard:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
    }
    
    /* Flashcard styling */
    .flashcard {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        border-left: 5px solid #667eea;
        transition: all 0.3s ease;
    }
    
    .flashcard:hover {
        transform: scale(1.02);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
    }
    
    .flashcard-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #2d3748;
        margin-bottom: 0.5rem;
    }
    
    .flashcard-badge {
        display: inline-block;
        background: #667eea;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        margin: 0.3rem;
        font-weight: 600;
    }
    
    /* Day card styling */
    .day-card {
        background: linear-gradient(to right, #ffecd2 0%, #fcb69f 100%);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 6px solid #f093fb;
    }
    
    .day-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: #2d3748;
        margin-bottom: 1rem;
    }
    
    .attraction-item {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.8rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .attraction-name {
        font-size: 1.2rem;
        font-weight: 600;
        color: #4a5568;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Input fields */
    .stTextInput>div>div>input {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        padding: 0.75rem;
        font-size: 1rem;
    }
    
    .stTextInput>div>div>input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Metrics styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
    }
    
    .metric-label {
        font-size: 1rem;
        opacity: 0.9;
        margin-top: 0.5rem;
    }
    
    /* Success/Info boxes */
    .success-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
    }
    
    /* Emoji sizing */
    .big-emoji {
        font-size: 3rem;
        display: inline-block;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'itinerary' not in st.session_state:
    st.session_state.itinerary = None
if 'show_flashcards' not in st.session_state:
    st.session_state.show_flashcards = True

# Initialize generators
@st.cache_resource
def load_generators():
    try:
        itinerary_gen = ItineraryGenerator()
        flashcard_gen = FlashcardGenerator()
        return itinerary_gen, flashcard_gen
    except Exception as e:
        st.error(f"⚠️ Error loading models: {str(e)}")
        st.info("💡 Please run data preprocessing and model training first!")
        return None, None

itinerary_gen, flashcard_gen = load_generators()

# Header
st.markdown("""
<div class="main-header">
    <h1>✈️ Planorama: Travel Itinerary Planner</h1>
    <p>Plan your perfect Indian getaway with AI-powered recommendations</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 🎯 Quick Actions")
    
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🎴 Popular Itineraries", "✨ Custom Planner", "📊 Travel Insights"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    This AI-powered travel planner helps you create perfect itineraries for exploring India.
    
    **Features:**
    - 🤖 AI-generated itineraries
    - 🎴 Popular trip suggestions
    - 💰 Budget estimation
    - 🗺️ Smart route planning
    """)
    
    st.markdown("---")
    st.markdown("#### 🌟 Quick Stats")
    if itinerary_gen:
        st.metric("Destinations", len(itinerary_gen.df))
        st.metric("Popular Routes", "10+")

# Main content based on page selection
if page == "🏠 Home":
    # Hero section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="big-emoji">🗺️</div>
            <div class="metric-value">500+</div>
            <div class="metric-label">Destinations</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="big-emoji">⭐</div>
            <div class="metric-value">10+</div>
            <div class="metric-label">Popular Routes</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="big-emoji">🎯</div>
            <div class="metric-value">AI</div>
            <div class="metric-label">Powered Planning</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Quick start
    st.markdown("### 🚀 Quick Start")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="flashcard">
            <div class="flashcard-title">✨ Create Custom Itinerary</div>
            <p>Enter your destination and number of days, and let our AI create a personalized travel plan for you.</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Start Planning →", key="custom_btn"):
            st.session_state.page = "✨ Custom Planner"
            st.rerun()
    
    with col2:
        st.markdown("""
        <div class="flashcard">
            <div class="flashcard-title">🎴 Browse Popular Routes</div>
            <p>Explore our curated collection of popular itineraries including Golden Triangle, Kerala, and more.</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("View Flashcards →", key="flash_btn"):
            st.session_state.page = "🎴 Popular Itineraries"
            st.rerun()

elif page == "🎴 Popular Itineraries":
    st.markdown("## 🎴 Popular Travel Routes")
    st.markdown("Explore our handpicked collection of popular itineraries across India")
    
    if flashcard_gen:
        # Filter options
        col1, col2, col3 = st.columns(3)
        
        with col1:
            trip_filter = st.selectbox(
                "Filter by Type",
                ["All", "Heritage", "Nature", "Adventure", "Beach", "Spiritual", "Wildlife"]
            )
        
        with col2:
            budget_filter = st.selectbox(
                "Filter by Budget",
                ["All", "Low", "Medium", "High"]
            )
        
        with col3:
            days_filter = st.slider("Days", 3, 10, (3, 10))
        
        # Get flashcards
        all_flashcards = flashcard_gen.get_all_flashcards()
        
        # Apply filters
        filtered_cards = {}
        for name, details in all_flashcards.items():
            # Type filter
            if trip_filter != "All" and trip_filter.lower() not in details['type'].lower():
                continue
            
            # Budget filter
            if budget_filter != "All" and budget_filter.lower() not in details['budget'].lower():
                continue
            
            # Days filter
            if not (days_filter[0] <= details['days'] <= days_filter[1]):
                continue
            
            filtered_cards[name] = details
        
        # Display flashcards
        if filtered_cards:
            for name, details in filtered_cards.items():
                st.markdown(f"""
                <div class="flashcard">
                    <div class="flashcard-title">
                        <span class="big-emoji">{details['image_emoji']}</span> {name}
                    </div>
                    <p style="font-size: 1.1rem; color: #4a5568; margin: 1rem 0;">
                        {details['description']}
                    </p>
                    <div style="margin: 1rem 0;">
                        <span class="flashcard-badge">📅 {details['days']} Days</span>
                        <span class="flashcard-badge">💰 {details['budget']}</span>
                        <span class="flashcard-badge">🎯 {details['difficulty']}</span>
                        <span class="flashcard-badge">🌤️ {details['best_season']}</span>
                    </div>
                    <div style="margin: 1rem 0;">
                        <strong style="color: #2d3748;">📍 Destinations:</strong> 
                        <span style="color: #4a5568;">{', '.join(details['destinations'])}</span>
                    </div>
                    <div style="margin: 1rem 0;">
                        <strong style="color: #2d3748;">✨ Highlights:</strong> 
                        <span style="color: #4a5568;">{', '.join(details['highlights'])}</span>
                    </div>
                    <div style="margin-top: 1rem;">
                        <strong style="color: #2d3748;">👥 Ideal For:</strong> 
                        <span style="color: #4a5568;">{details['ideal_for']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No itineraries match your filters. Try adjusting your criteria!")

elif page == "✨ Custom Planner":
    st.markdown("## ✨ Create Your Custom Itinerary")
    
    if itinerary_gen:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            destination = st.text_input(
                "🗺️ Where do you want to go?",
                placeholder="e.g., Rajasthan, Kerala, Goa, Agra...",
                help="Enter a state, city, or region in India"
            )
        
        with col2:
            num_days = st.number_input(
                "📅 Number of Days",
                min_value=1,
                max_value=30,
                value=3,
                help="How many days do you plan to travel?"
            )
        
        # Additional preferences
        with st.expander("⚙️ Advanced Options"):
            col1, col2 = st.columns(2)
            
            with col1:
                budget_pref = st.select_slider(
                    "💰 Budget Preference",
                    options=["Low", "Medium", "High"]
                )
            
            with col2:
                trip_type = st.multiselect(
                    "🎯 Interests",
                    ["Heritage", "Nature", "Adventure", "Spiritual", "Beach", "Wildlife"]
                )
        
        if st.button("🚀 Generate Itinerary", type="primary"):
            if destination:
                with st.spinner("✨ Creating your perfect itinerary..."):
                    itinerary = itinerary_gen.generate_itinerary(
                        destination, 
                        num_days
                    )
                    st.session_state.itinerary = itinerary
            else:
                st.warning("⚠️ Please enter a destination!")
        
        # Display itinerary
        if st.session_state.itinerary and not st.session_state.itinerary.get('error'):
            itinerary = st.session_state.itinerary
            
            st.markdown(f"""
            <div class="success-box">
                <h2 style="margin: 0;">✈️ Your {itinerary['num_days']}-Day {itinerary['destination']} Itinerary</h2>
                <p style="margin: 0.5rem 0 0 0;">Start Date: {itinerary['start_date']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Summary
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("📍 Total Places", itinerary['summary']['total_attractions'])
            
            with col2:
                st.metric("💰 Estimated Budget", f"₹{itinerary['summary']['total_budget']:,}")
            
            with col3:
                st.metric("🌤️ Best Season", itinerary['summary']['best_season'])
            
            st.markdown("---")
            
            # Day-wise itinerary
            for day_info in itinerary['days']:
                st.markdown(f"""
                <div class="day-card">
                    <div class="day-header">📅 Day {day_info['day']} - {day_info['date']}</div>
                    <p style="font-size: 1.1rem; color: #2d3748;">
                        💰 Budget: ₹{day_info['estimated_budget']:,} | ⏰ Duration: {day_info['total_time']}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                for idx, attraction in enumerate(day_info['attractions'], 1):
                    st.markdown(f"""
                    <div class="attraction-item">
                        <div class="attraction-name">{idx}. {attraction['name']}</div>
                        <p style="color: #718096; margin: 0.5rem 0;">
                            📍 {attraction['city']} | 🏷️ {attraction['type']} | ⏱️ {attraction['estimated_time']}
                        </p>
                        <p style="color: #4a5568; margin: 0.5rem 0;">{attraction['description']}</p>
                        <div style="margin-top: 0.5rem;">
                            <span style="background: #e6fffa; color: #234e52; padding: 0.25rem 0.75rem; border-radius: 12px; font-size: 0.85rem;">
                                🌤️ {attraction['best_time']}
                            </span>
                            <span style="background: #fef5e7; color: #7d6608; padding: 0.25rem 0.75rem; border-radius: 12px; font-size: 0.85rem; margin-left: 0.5rem;">
                                💰 {attraction['budget']} Budget
                            </span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Travel tips
            st.markdown("### 💡 Travel Tips")
            tips = itinerary_gen.get_travel_tips(destination)
            for tip in tips:
                st.info(tip)
            
            # Export button
            if st.button("📥 Download Itinerary (Coming Soon)"):
                st.info("PDF export feature will be available soon!")
        
        elif st.session_state.itinerary and st.session_state.itinerary.get('error'):
            st.error(st.session_state.itinerary['message'])

elif page == "📊 Travel Insights":
    st.markdown("## 📊 Travel Insights & Analytics")
    
    if itinerary_gen:
        df = itinerary_gen.df
        
        # State distribution
        st.markdown("### 📍 Destinations by State")
        if 'state' in df.columns:
            state_counts = df['state'].value_counts().head(10)
            
            fig = px.bar(
                x=state_counts.values,
                y=state_counts.index,
                orientation='h',
                title="Top 10 States by Number of Attractions",
                labels={'x': 'Number of Attractions', 'y': 'State'},
                color=state_counts.values,
                color_continuous_scale='Viridis'
            )
            fig.update_layout(showlegend=False, height=500)
            st.plotly_chart(fig, use_container_width=True)
        
        # Type distribution
        st.markdown("### 🏷️ Attraction Types")
        if 'type' in df.columns:
            col1, col2 = st.columns(2)
            
            with col1:
                type_counts = df['type'].value_counts()
                fig = px.pie(
                    values=type_counts.values,
                    names=type_counts.index,
                    title="Distribution by Type",
                    hole=0.4
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Budget distribution
                if 'budget' in df.columns:
                    budget_counts = df['budget'].value_counts()
                    fig = px.pie(
                        values=budget_counts.values,
                        names=budget_counts.index,
                        title="Distribution by Budget",
                        hole=0.4,
                        color_discrete_sequence=px.colors.sequential.RdBu
                    )
                    st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #718096; padding: 2rem 0;">
    <p style="font-size: 1rem;">Made with ❤️ for travelers | Powered by AI</p>
    <p style="font-size: 0.9rem;">Data source: Travel Destinations India Dataset</p>
</div>
""", unsafe_allow_html=True)