"""
Map visualization component for Travel Itinerary Planner
"""

import streamlit as st
import folium
from streamlit_folium import folium_static
import pandas as pd

# Approximate coordinates for major Indian destinations
DESTINATION_COORDS = {
    # North India
    'Delhi': (28.6139, 77.2090),
    'New Delhi': (28.6139, 77.2090),
    'Agra': (27.1767, 78.0081),
    'Jaipur': (26.9124, 75.7873),
    'Udaipur': (24.5854, 73.7125),
    'Jodhpur': (26.2389, 73.0243),
    'Jaisalmer': (26.9157, 70.9083),
    'Amritsar': (31.6340, 74.8723),
    'Varanasi': (25.3176, 82.9739),
    'Rishikesh': (30.0869, 78.2676),
    'Haridwar': (29.9457, 78.1642),
    'Manali': (32.2396, 77.1887),
    'Shimla': (31.1048, 77.1734),
    'Leh': (34.1526, 77.5771),
    'Ladakh': (34.1526, 77.5771),
    
    # South India
    'Chennai': (13.0827, 80.2707),
    'Bangalore': (12.9716, 77.5946),
    'Bengaluru': (12.9716, 77.5946),
    'Hyderabad': (17.3850, 78.4867),
    'Kochi': (9.9312, 76.2673),
    'Cochin': (9.9312, 76.2673),
    'Mysore': (12.2958, 76.6394),
    'Coimbatore': (11.0168, 76.9558),
    'Madurai': (9.9252, 78.1198),
    'Trivandrum': (8.5241, 76.9366),
    'Munnar': (10.0889, 77.0595),
    'Alleppey': (9.4981, 76.3388),
    'Alappuzha': (9.4981, 76.3388),
    
    # West India
    'Mumbai': (19.0760, 72.8777),
    'Bombay': (19.0760, 72.8777),
    'Pune': (18.5204, 73.8567),
    'Goa': (15.2993, 74.1240),
    'Ahmedabad': (23.0225, 72.5714),
    'Surat': (21.1702, 72.8311),
    'Rajkot': (22.3039, 70.8022),
    'Vadodara': (22.3072, 73.1812),
    
    # East India
    'Kolkata': (22.5726, 88.3639),
    'Calcutta': (22.5726, 88.3639),
    'Bhubaneswar': (20.2961, 85.8245),
    'Puri': (19.8135, 85.8312),
    'Darjeeling': (27.0410, 88.2663),
    
    # Northeast India
    'Guwahati': (26.1445, 91.7362),
    'Shillong': (25.5788, 91.8933),
    'Gangtok': (27.3389, 88.6065),
    'Imphal': (24.8170, 93.9368),
    'Tawang': (27.5861, 91.8589),
    
    # Central India
    'Bhopal': (23.2599, 77.4126),
    'Indore': (22.7196, 75.8577),
    'Nagpur': (21.1458, 79.0882),
    'Raipur': (21.2514, 81.6296),
    
    # States (center coordinates)
    'Rajasthan': (27.0238, 74.2179),
    'Kerala': (10.8505, 76.2711),
    'Karnataka': (15.3173, 75.7139),
    'Maharashtra': (19.7515, 75.7139),
    'Tamil Nadu': (11.1271, 78.6569),
    'Uttar Pradesh': (26.8467, 80.9462),
    'Gujarat': (22.2587, 71.1924),
    'West Bengal': (22.9868, 87.8550),
}

def get_coordinates(location_name):
    """
    Get coordinates for a location
    
    Args:
        location_name: Name of location
    
    Returns:
        tuple: (latitude, longitude) or None
    """
    if not location_name:
        return None
    
    # Direct match
    if location_name in DESTINATION_COORDS:
        return DESTINATION_COORDS[location_name]
    
    # Try case-insensitive match
    location_lower = location_name.lower()
    for key, coords in DESTINATION_COORDS.items():
        if key.lower() == location_lower:
            return coords
    
    # Try partial match
    for key, coords in DESTINATION_COORDS.items():
        if location_lower in key.lower() or key.lower() in location_lower:
            return coords
    
    return None

def render_map(itinerary=None, center=None, zoom=6):
    """
    Render an interactive map with itinerary locations
    
    Args:
        itinerary: Itinerary dictionary with days and attractions
        center: Tuple of (lat, lon) for map center
        zoom: Initial zoom level
    
    Returns:
        folium.Map: The created map object
    """
    
    # Default center (India)
    if center is None:
        center = (20.5937, 78.9629)
    
    # Create map
    m = folium.Map(
        location=center,
        zoom_start=zoom,
        tiles='OpenStreetMap'
    )
    
    if itinerary and not itinerary.get('error'):
        # Extract all unique locations
        locations = []
        
        for day in itinerary.get('days', []):
            for attraction in day.get('attractions', []):
                city = attraction.get('city', '')
                name = attraction.get('name', '')
                
                coords = get_coordinates(city)
                
                if coords:
                    locations.append({
                        'name': name,
                        'city': city,
                        'coords': coords,
                        'day': day['day'],
                        'type': attraction.get('type', 'Attraction'),
                        'description': attraction.get('description', '')[:100]
                    })
        
        # Add markers for each location
        colors = ['red', 'blue', 'green', 'purple', 'orange', 'darkred', 'lightred', 'beige', 'darkblue', 'darkgreen']
        
        for idx, loc in enumerate(locations):
            color = colors[loc['day'] % len(colors)]
            
            # Create popup content
            popup_html = f"""
            <div style="width: 200px;">
                <h4 style="margin: 0 0 10px 0;">{loc['name']}</h4>
                <p style="margin: 5px 0;"><strong>Day:</strong> {loc['day']}</p>
                <p style="margin: 5px 0;"><strong>City:</strong> {loc['city']}</p>
                <p style="margin: 5px 0;"><strong>Type:</strong> {loc['type']}</p>
                <p style="margin: 5px 0; font-size: 0.9em;">{loc['description']}...</p>
            </div>
            """
            
            folium.Marker(
                location=loc['coords'],
                popup=folium.Popup(popup_html, max_width=250),
                tooltip=f"Day {loc['day']}: {loc['name']}",
                icon=folium.Icon(color=color, icon='info-sign')
            ).add_to(m)
        
        # Draw lines between consecutive locations
        if len(locations) > 1:
            for i in range(len(locations) - 1):
                folium.PolyLine(
                    locations=[locations[i]['coords'], locations[i+1]['coords']],
                    color='blue',
                    weight=2,
                    opacity=0.5,
                    dash_array='5, 5'
                ).add_to(m)
        
        # Adjust map bounds to fit all markers
        if locations:
            coords_list = [loc['coords'] for loc in locations]
            m.fit_bounds(coords_list)
    
    return m

def render_simple_map(location_name, zoom=10):
    """
    Render a simple map for a single location
    
    Args:
        location_name: Name of the location
        zoom: Zoom level
    
    Returns:
        folium.Map: The created map object
    """
    coords = get_coordinates(location_name)
    
    if coords is None:
        # Default to India center if location not found
        coords = (20.5937, 78.9629)
        zoom = 5
    
    m = folium.Map(location=coords, zoom_start=zoom)
    
    folium.Marker(
        location=coords,
        popup=location_name,
        tooltip=location_name,
        icon=folium.Icon(color='red', icon='info-sign')
    ).add_to(m)
    
    return m

def render_state_map(state_name, attractions_df=None):
    """
    Render map for a state with all attractions
    
    Args:
        state_name: Name of the state
        attractions_df: DataFrame with attractions in the state
    
    Returns:
        folium.Map: The created map object
    """
    coords = get_coordinates(state_name)
    
    if coords is None:
        coords = (20.5937, 78.9629)
    
    m = folium.Map(location=coords, zoom_start=7)
    
    if attractions_df is not None and not attractions_df.empty:
        for idx, row in attractions_df.iterrows():
            # Try to get coordinates for the city
            city_coords = get_coordinates(row.get('city', ''))
            
            if city_coords:
                popup_html = f"""
                <div style="width: 200px;">
                    <h4 style="margin: 0 0 10px 0;">{row.get('name', 'Unknown')}</h4>
                    <p style="margin: 5px 0;"><strong>Type:</strong> {row.get('type', 'N/A')}</p>
                    <p style="margin: 5px 0;"><strong>Budget:</strong> {row.get('budget', 'N/A')}</p>
                    <p style="margin: 5px 0; font-size: 0.9em;">{row.get('description', '')[:100]}...</p>
                </div>
                """
                
                folium.Marker(
                    location=city_coords,
                    popup=folium.Popup(popup_html, max_width=250),
                    tooltip=row.get('name', 'Unknown'),
                    icon=folium.Icon(color='blue', icon='info-sign')
                ).add_to(m)
    
    return m

def display_map(map_object, width=700, height=500):
    """
    Display a folium map in Streamlit
    
    Args:
        map_object: folium.Map object
        width: Width in pixels
        height: Height in pixels
    """
    folium_static(map_object, width=width, height=height)

def create_route_map(locations_list):
    """
    Create a map showing route between multiple locations
    
    Args:
        locations_list: List of location names
    
    Returns:
        folium.Map: The created map object
    """
    # Get coordinates for all locations
    coords_list = []
    for loc in locations_list:
        coords = get_coordinates(loc)
        if coords:
            coords_list.append({
                'name': loc,
                'coords': coords
            })
    
    if not coords_list:
        # Return empty map
        return folium.Map(location=(20.5937, 78.9629), zoom_start=5)
    
    # Calculate center
    avg_lat = sum(c['coords'][0] for c in coords_list) / len(coords_list)
    avg_lon = sum(c['coords'][1] for c in coords_list) / len(coords_list)
    
    m = folium.Map(location=(avg_lat, avg_lon), zoom_start=6)
    
    # Add markers and connect with lines
    for idx, loc in enumerate(coords_list):
        folium.Marker(
            location=loc['coords'],
            popup=f"{idx + 1}. {loc['name']}",
            tooltip=f"Stop {idx + 1}: {loc['name']}",
            icon=folium.Icon(
                color='red' if idx == 0 else ('green' if idx == len(coords_list) - 1 else 'blue'),
                icon='info-sign'
            )
        ).add_to(m)
         
        # Draw line to next location
        if idx < len(coords_list) - 1:
            folium.PolyLine(
                locations=[loc['coords'], coords_list[idx + 1]['coords']],
                color='blue',
                weight=3,
                opacity=0.7
            ).add_to(m)
    
    # Fit bounds
    if len(coords_list) > 1:
        m.fit_bounds([loc['coords'] for loc in coords_list])
    
    return m

if __name__ == "__main__":
    # Test the map component
    print("Map component loaded successfully!")
    print(f"Available destinations: {len(DESTINATION_COORDS)}")