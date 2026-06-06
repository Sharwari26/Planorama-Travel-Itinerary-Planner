"""
Sidebar component for Travel Itinerary Planner
"""

import streamlit as st
from datetime import datetime

def render_sidebar(itinerary_gen=None, flashcard_gen=None):
    """
    Render the sidebar with navigation and information
    
    Args:
        itinerary_gen: ItineraryGenerator instance
        flashcard_gen: FlashcardGenerator instance
    
    Returns:
        str: Selected page name
    """
    
    with st.sidebar:
        # Logo/Header
        st.markdown("""
        <div style="text-align: center; padding: 1rem 0;">
            <h1 style="font-size: 2.5rem; margin: 0;">✈️</h1>
            <h3 style="margin: 0.5rem 0 0 0; color: #667eea;">Travel Planner</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Navigation
        st.markdown("### 🎯 Navigation")
        page = st.radio(
            "Go to",
            ["🏠 Home", "🎴 Popular Itineraries", "✨ Custom Planner", "📊 Travel Insights"],
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        
        # Quick Stats
        st.markdown("### 📈 Quick Stats")
        
        if itinerary_gen and itinerary_gen.df is not None:
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric(
                    "Destinations",
                    f"{len(itinerary_gen.df):,}",
                    delta="Active"
                )
            
            with col2:
                st.metric(
                    "Routes",
                    "10+",
                    delta="Popular"
                )
            
            # States covered
            if 'state' in itinerary_gen.df.columns:
                unique_states = itinerary_gen.df['state'].nunique()
                st.metric("States Covered", unique_states)
        
        st.markdown("---")
        
        # About Section
        st.markdown("### ℹ️ About")
        st.markdown("""
        AI-powered travel planner that helps you create perfect itineraries for exploring India.
        
        **Features:**
        - 🤖 Smart itinerary generation
        - 🎴 Pre-made popular routes
        - 💰 Budget estimation
        - 🗺️ Location-based planning
        """)
        
        st.markdown("---")
        
        # Filters (if on custom planner page)
        if "Custom Planner" in page:
            st.markdown("### 🔧 Preferences")
            
            # Budget preference
            budget_pref = st.select_slider(
                "💰 Budget",
                options=["Low", "Medium", "High"],
                value="Medium"
            )
            
            # Trip type
            trip_types = st.multiselect(
                "🎯 Interests",
                ["Heritage", "Nature", "Adventure", "Beach", "Spiritual", "Wildlife", "Culture"],
                default=[]
            )
            
            # Store in session state
            st.session_state['budget_preference'] = budget_pref
            st.session_state['trip_types'] = trip_types
        
        st.markdown("---")
        
        # Help Section
        with st.expander("❓ Help & Tips"):
            st.markdown("""
            **How to use:**
            1. Choose between popular routes or custom planning
            2. Enter your destination and duration
            3. Get your personalized itinerary
            4. Download or share your plan
            
            **Tips:**
            - Use state names for broader searches
            - 3-5 days works best for single states
            - Check best season before booking
            """)
        
        # Footer
        st.markdown("---")
        st.markdown("""
        <div style="text-align: center; font-size: 0.8rem; color: #718096;">
            <p>Made with ❤️ for travelers</p>
            <p>© 2025 Travel Planner AI</p>
        </div>
        """, unsafe_allow_html=True)
    
    return page

def render_filter_section(data_df):
    """
    Render filters in sidebar for data exploration
    
    Args:
        data_df: DataFrame to filter
    
    Returns:
        dict: Selected filters
    """
    filters = {}
    
    st.sidebar.markdown("### 🔍 Filters")
    
    # State filter
    if 'state' in data_df.columns:
        states = ['All'] + sorted(data_df['state'].unique().tolist())
        filters['state'] = st.sidebar.selectbox("Select State", states)
    
    # Type filter
    if 'type' in data_df.columns:
        types = ['All'] + sorted(data_df['type'].unique().tolist())
        filters['type'] = st.sidebar.selectbox("Select Type", types)
    
    # Budget filter
    if 'budget' in data_df.columns:
        budgets = ['All'] + sorted(data_df['budget'].unique().tolist())
        filters['budget'] = st.sidebar.selectbox("Select Budget", budgets)
    
    return filters

def apply_filters(data_df, filters):
    """
    Apply selected filters to dataframe
    
    Args:
        data_df: DataFrame to filter
        filters: Dict of filter selections
    
    Returns:
        DataFrame: Filtered data
    """
    filtered_df = data_df.copy()
    
    for column, value in filters.items():
        if value != 'All' and column in filtered_df.columns:
            filtered_df = filtered_df[filtered_df[column] == value]
    
    return filtered_df

def render_user_preferences():
    """Render user preference settings in sidebar"""
    
    st.sidebar.markdown("### ⚙️ Settings")
    
    preferences = {}
    
    # Start date preference
    preferences['start_date'] = st.sidebar.date_input(
        "Preferred Start Date",
        value=datetime.now()
    )
    
    # Group size
    preferences['group_size'] = st.sidebar.selectbox(
        "Group Size",
        ["Solo", "Couple", "Family (3-5)", "Group (6+)"]
    )
    
    # Pace preference
    preferences['pace'] = st.sidebar.select_slider(
        "Travel Pace",
        options=["Relaxed", "Moderate", "Fast-paced"],
        value="Moderate"
    )
    
    # Transportation
    preferences['transport'] = st.sidebar.multiselect(
        "Preferred Transport",
        ["Car", "Train", "Bus", "Flight"],
        default=["Car"]
    )
    
    return preferences

if __name__ == "__main__":
    # Test the sidebar component
    print("Sidebar component loaded successfully!")