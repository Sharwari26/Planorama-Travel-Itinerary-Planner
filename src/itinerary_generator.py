import pandas as pd
import numpy as np
import pickle
from datetime import datetime, timedelta
import random

class ItineraryGenerator:
    def __init__(self, data_path='data/processed/destinations_processed.csv',
                 model_dir='data/models'):
        self.data_path = data_path
        self.model_dir = model_dir
        self.df = pd.read_csv(data_path)
        self.load_models()
    
    def load_models(self):
        """Load pre-trained models"""
        try:
            with open(f'{self.model_dir}/knn_model.pkl', 'rb') as f:
                self.knn_model = pickle.load(f)
            with open(f'{self.model_dir}/tfidf_matrix.pkl', 'rb') as f:
                self.tfidf_matrix = pickle.load(f)
            with open(f'{self.model_dir}/feature_matrix.pkl', 'rb') as f:
                self.feature_matrix = pickle.load(f)
        except FileNotFoundError:
            print("Models not found. Please train the model first.")
            self.knn_model = None
    
    def find_destination(self, destination_query):
        """Find destination in dataset"""
        # Case-insensitive search
        matches = self.df[
            self.df['name'].str.lower().str.contains(destination_query.lower(), na=False) |
            self.df['city'].str.lower().str.contains(destination_query.lower(), na=False) |
            self.df['state'].str.lower().str.contains(destination_query.lower(), na=False)
        ]
        
        if len(matches) == 0:
            return None
        
        return matches.iloc[0]['state'] if 'state' in matches.columns else destination_query
    
    def get_nearby_attractions(self, location, n_attractions=20):
        """Get attractions in the same state/region"""
        location_lower = location.lower()
        
        # Get all destinations in the same state
        nearby = self.df[
            (self.df['state'].str.lower().str.contains(location_lower, na=False)) |
            (self.df['city'].str.lower().str.contains(location_lower, na=False))
        ]
        
        # Sort by popularity if available
        if 'popularity_score' in nearby.columns:
            nearby = nearby.sort_values('popularity_score', ascending=False)
        
        return nearby.head(n_attractions)
    
    def group_attractions_by_city(self, attractions_df):
        """Group attractions by city for better planning"""
        if 'city' in attractions_df.columns:
            grouped = attractions_df.groupby('city')
            return grouped
        return None
    
    def generate_itinerary(self, destination, num_days, preferences=None):
        """Generate day-wise itinerary"""
        # Find the destination
        location = self.find_destination(destination)
        
        if location is None:
            return {
                'error': True,
                'message': f"Sorry, '{destination}' not found in our database. Please try another destination."
            }
        
        # Get nearby attractions
        attractions = self.get_nearby_attractions(location, n_attractions=num_days * 4)
        
        if len(attractions) == 0:
            return {
                'error': True,
                'message': f"No attractions found for {destination}"
            }
        
        # Group by city if possible
        grouped = self.group_attractions_by_city(attractions)
        
        # Generate day-wise plan
        itinerary = {
            'destination': destination,
            'num_days': num_days,
            'start_date': datetime.now().date(),
            'days': []
        }
        
        attractions_list = attractions.to_dict('records')
        attractions_per_day = 3
        
        for day in range(1, num_days + 1):
            start_idx = (day - 1) * attractions_per_day
            end_idx = min(start_idx + attractions_per_day, len(attractions_list))
            
            day_attractions = attractions_list[start_idx:end_idx]
            
            # Calculate day details
            day_info = {
                'day': day,
                'date': (datetime.now() + timedelta(days=day-1)).strftime('%Y-%m-%d'),
                'attractions': [],
                'estimated_budget': 0,
                'total_time': '8-10 hours'
            }
            
            for attraction in day_attractions:
                attraction_info = {
                    'name': attraction.get('name', 'Unknown'),
                    'type': attraction.get('type', 'Attraction'),
                    'city': attraction.get('city', location),
                    'description': attraction.get('description', '')[:150] + '...',
                    'best_time': attraction.get('best_time_to_visit', 'Anytime'),
                    'estimated_time': '2-3 hours',
                    'budget': attraction.get('budget', 'Medium')
                }
                day_info['attractions'].append(attraction_info)
                
                # Calculate budget
                budget_map = {'Low': 500, 'Medium': 1500, 'High': 3000}
                day_info['estimated_budget'] += budget_map.get(
                    attraction.get('budget', 'Medium'), 1500
                )
            
            itinerary['days'].append(day_info)
        
        # Add overall summary
        total_budget = sum(day['estimated_budget'] for day in itinerary['days'])
        itinerary['summary'] = {
            'total_budget': total_budget,
            'total_attractions': len([a for day in itinerary['days'] for a in day['attractions']]),
            'best_season': attractions.iloc[0].get('best_time_to_visit', 'Year Round') if len(attractions) > 0 else 'Year Round'
        }
        
        return itinerary
    
    def get_travel_tips(self, destination):
        """Get travel tips for destination"""
        tips = [
            f"🌟 Best time to visit {destination} is during the winter months (October-March)",
            "💰 Carry sufficient cash as some places may not accept cards",
            "📱 Download offline maps before traveling",
            "🚗 Book local transportation in advance during peak season",
            "🏨 Stay in centrally located hotels to minimize travel time",
            "📸 Start your day early to avoid crowds at popular attractions",
            "🍽️ Try local cuisine at recommended restaurants",
            "👕 Dress appropriately for religious sites"
        ]
        return random.sample(tips, min(5, len(tips)))

if __name__ == "__main__":
    # Test the generator
    generator = ItineraryGenerator()
    itinerary = generator.generate_itinerary("Agra", 3)
    
    if not itinerary.get('error'):
        print(f"\n✈️ {itinerary['num_days']}-Day Itinerary for {itinerary['destination']}")
        print("=" * 60)
        for day in itinerary['days']:
            print(f"\n📅 Day {day['day']} - {day['date']}")
            print(f"💵 Estimated Budget: ₹{day['estimated_budget']}")
            for attr in day['attractions']:
                print(f"  • {attr['name']} ({attr['type']})")
    else:
        print(itinerary['message'])