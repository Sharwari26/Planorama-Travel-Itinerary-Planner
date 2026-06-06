"""
Utility functions for Travel Itinerary Planner
"""
 
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import re
import json

def format_currency(amount, currency="₹"):
    """Format number as currency"""
    return f"{currency}{amount:,.0f}"

def calculate_travel_time(distance_km, mode="car"):
    """Calculate estimated travel time based on distance and mode"""
    # Average speeds in km/h
    speeds = {
        "car": 50,
        "train": 60,
        "bus": 40,
        "flight": 500,
        "walk": 5
    }
    
    speed = speeds.get(mode.lower(), 50)
    hours = distance_km / speed
    
    if hours < 1:
        return f"{int(hours * 60)} minutes"
    elif hours < 24:
        return f"{hours:.1f} hours"
    else:
        days = int(hours / 24)
        remaining_hours = hours % 24
        return f"{days} day(s) {remaining_hours:.1f} hours"

def get_season_from_month(month):
    """Get season name from month number"""
    seasons = {
        (12, 1, 2): "Winter",
        (3, 4, 5): "Spring",
        (6, 7, 8): "Summer/Monsoon",
        (9, 10, 11): "Autumn"
    }
    
    for months, season in seasons.items():
        if month in months:
            return season
    return "Year Round"

def get_best_season(best_time_string):
    """Parse best time to visit string"""
    if not best_time_string or pd.isna(best_time_string):
        return "Year Round"
    
    best_time_string = str(best_time_string).lower()
    
    # Check for specific months
    months = {
        "january": "Winter", "february": "Winter", "march": "Spring",
        "april": "Spring", "may": "Summer", "june": "Monsoon",
        "july": "Monsoon", "august": "Monsoon", "september": "Autumn",
        "october": "Autumn", "november": "Winter", "december": "Winter"
    }
    
    for month, season in months.items():
        if month in best_time_string:
            return season
    
    # Check for season keywords
    if "winter" in best_time_string:
        return "Winter (Oct-Mar)"
    elif "summer" in best_time_string:
        return "Summer (Apr-Jun)"
    elif "monsoon" in best_time_string:
        return "Monsoon (Jul-Sep)"
    elif "autumn" in best_time_string or "fall" in best_time_string:
        return "Autumn (Sep-Nov)"
    
    return "Year Round"

def clean_text(text):
    """Clean and format text"""
    if not text or pd.isna(text):
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', str(text))
    
    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^\w\s.,!?-]', '', text)
    
    return text.strip()

def truncate_text(text, max_length=150, suffix="..."):
    """Truncate text to specified length"""
    if not text or len(text) <= max_length:
        return text
    
    return text[:max_length].rsplit(' ', 1)[0] + suffix

def get_budget_estimate(budget_category, days=1):
    """Get budget estimate based on category"""
    base_budgets = {
        "Low": 1000,
        "Medium": 2500,
        "High": 5000,
        "Luxury": 10000
    }
    
    base = base_budgets.get(budget_category, 2500)
    return base * days

def generate_date_range(start_date, num_days):
    """Generate list of dates for itinerary"""
    if isinstance(start_date, str):
        start_date = datetime.strptime(start_date, '%Y-%m-%d')
    
    dates = []
    for i in range(num_days):
        date = start_date + timedelta(days=i)
        dates.append({
            'date': date.strftime('%Y-%m-%d'),
            'day_name': date.strftime('%A'),
            'formatted': date.strftime('%B %d, %Y')
        })
    
    return dates

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates (Haversine formula)"""
    from math import radians, sin, cos, sqrt, atan2
    
    # Earth radius in kilometers
    R = 6371.0
    
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    
    distance = R * c
    return distance

def get_travel_tips_by_season(season):
    """Get travel tips based on season"""
    tips = {
        "Winter": [
            "Pack warm clothes, especially for northern regions",
            "Best time for beach destinations in South India",
            "Book hotels in advance as it's peak season",
            "Carry sunscreen even in winter"
        ],
        "Summer": [
            "Stay hydrated and carry water bottles",
            "Visit hill stations to escape the heat",
            "Avoid traveling during peak afternoon hours",
            "Light, breathable clothing recommended"
        ],
        "Monsoon": [
            "Carry rain gear and waterproof bags",
            "Check weather forecasts regularly",
            "Avoid coastal and hilly areas prone to landslides",
            "Great time for waterfall visits"
        ],
        "Autumn": [
            "Pleasant weather for most destinations",
            "Good time for trekking and outdoor activities",
            "Festival season - experience local culture",
            "Less crowded than winter peak season"
        ]
    }
    
    return tips.get(season, tips["Winter"])

def validate_destination_name(name):
    """Validate and clean destination name"""
    if not name or pd.isna(name):
        return None
    
    # Remove extra spaces and special characters
    name = clean_text(name)
    
    # Capitalize properly
    name = name.title()
    
    return name if name else None

def group_by_proximity(attractions_df, max_groups=None):
    """Group attractions by proximity/city"""
    if 'city' not in attractions_df.columns:
        return [attractions_df]
    
    grouped = []
    for city, group in attractions_df.groupby('city'):
        grouped.append(group)
    
    if max_groups and len(grouped) > max_groups:
        # Take largest groups
        grouped = sorted(grouped, key=len, reverse=True)[:max_groups]
    
    return grouped

def create_summary_stats(itinerary):
    """Create summary statistics for an itinerary"""
    stats = {
        'total_days': len(itinerary.get('days', [])),
        'total_places': 0,
        'total_budget': 0,
        'cities_covered': set(),
        'attraction_types': {}
    }
    
    for day in itinerary.get('days', []):
        stats['total_places'] += len(day.get('attractions', []))
        stats['total_budget'] += day.get('estimated_budget', 0)
        
        for attraction in day.get('attractions', []):
            # Count cities
            city = attraction.get('city', 'Unknown')
            stats['cities_covered'].add(city)
            
            # Count attraction types
            attr_type = attraction.get('type', 'Other')
            stats['attraction_types'][attr_type] = stats['attraction_types'].get(attr_type, 0) + 1
    
    stats['cities_covered'] = len(stats['cities_covered'])
    
    return stats

def format_itinerary_for_export(itinerary):
    """Format itinerary for export (JSON/PDF)"""
    formatted = {
        'title': f"{itinerary['num_days']}-Day {itinerary['destination']} Itinerary",
        'generated_on': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'summary': itinerary.get('summary', {}),
        'days': []
    }
    
    for day in itinerary.get('days', []):
        day_formatted = {
            'day_number': day['day'],
            'date': day['date'],
            'budget': format_currency(day['estimated_budget']),
            'duration': day['total_time'],
            'places': []
        }
        
        for attraction in day['attractions']:
            place = {
                'name': attraction['name'],
                'type': attraction['type'],
                'city': attraction['city'],
                'description': attraction['description'],
                'time': attraction['estimated_time'],
                'budget_category': attraction['budget']
            }
            day_formatted['places'].append(place)
        
        formatted['days'].append(day_formatted)
    
    return formatted

def save_itinerary_json(itinerary, filename):
    """Save itinerary as JSON file"""
    formatted = format_itinerary_for_export(itinerary)
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(formatted, f, indent=2, ensure_ascii=False)
    
    return filename

def get_emoji_for_type(attraction_type):
    """Get appropriate emoji for attraction type"""
    emoji_map = {
        'Temple': '🛕',
        'Fort': '🏰',
        'Palace': '👑',
        'Beach': '🏖️',
        'Mountain': '⛰️',
        'Lake': '🏞️',
        'Museum': '🏛️',
        'Garden': '🌳',
        'Market': '🛍️',
        'Religious': '🕉️',
        'Historical': '📜',
        'Nature': '🌿',
        'Adventure': '🎿',
        'Wildlife': '🦁',
        'Monument': '🗿'
    }
    
    return emoji_map.get(attraction_type, '📍')

def calculate_popularity_score(row):
    """Calculate popularity score based on various factors"""
    score = 0
    
    # Significance
    if 'significance' in row:
        sig_scores = {'Major': 10, 'Medium': 5, 'Minor': 2}
        score += sig_scores.get(row['significance'], 0)
    
    # Type (some types are more popular)
    if 'type' in row:
        popular_types = ['Temple', 'Fort', 'Beach', 'Monument', 'Palace']
        if row['type'] in popular_types:
            score += 3
    
    # Budget (medium budget places are often most visited)
    if 'budget' in row:
        if row['budget'] == 'Medium':
            score += 2
    
    return score

def normalize_location_name(location):
    """Normalize location name for better matching"""
    if not location:
        return ""
    
    # Common variations
    replacements = {
        'Delhi': ['New Delhi', 'NCR'],
        'Mumbai': ['Bombay'],
        'Kolkata': ['Calcutta'],
        'Chennai': ['Madras'],
        'Bengaluru': ['Bangalore'],
        'Pune': ['Poona']
    }
    
    location = str(location).strip()
    
    for standard, variations in replacements.items():
        if location in variations:
            return standard
    
    return location

# Data validation functions
def validate_dataframe(df, required_columns):
    """Validate if dataframe has required columns"""
    missing = [col for col in required_columns if col not in df.columns]
    
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    
    return True

def check_data_quality(df):
    """Check data quality and return report"""
    report = {
        'total_rows': len(df),
        'missing_values': df.isnull().sum().to_dict(),
        'duplicate_rows': df.duplicated().sum(),
        'data_types': df.dtypes.to_dict()
    }
    
    return report

if __name__ == "__main__":
    # Test functions
    print("Testing utility functions...")
    
    print(f"Currency: {format_currency(5000)}")
    print(f"Travel time: {calculate_travel_time(150)}")
    print(f"Season: {get_season_from_month(3)}")
    print(f"Budget: {format_currency(get_budget_estimate('Medium', 5))}")
    
    print("\n✅ All utility functions working!")