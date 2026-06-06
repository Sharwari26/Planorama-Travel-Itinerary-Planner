import pandas as pd
import random

class FlashcardGenerator:
    def __init__(self, data_path='data/processed/destinations_processed.csv'):
        self.df = pd.read_csv(data_path)
        self.popular_itineraries = self.create_popular_itineraries()
    
    def create_popular_itineraries(self):
        """Create pre-made popular itineraries"""
        itineraries = {
            "Golden Triangle Tour": {
                "destinations": ["Delhi", "Agra", "Jaipur"],
                "days": 5,
                "type": "Heritage",
                "description": "Experience India's most iconic monuments including Taj Mahal, Red Fort, and Amber Fort",
                "highlights": ["Taj Mahal", "Qutub Minar", "Hawa Mahal", "Amber Fort"],
                "best_season": "October - March",
                "budget": "Medium",
                "difficulty": "Easy",
                "ideal_for": "First-time visitors, History enthusiasts",
                "image_emoji": "🕌"
            },
            "Kerala Backwaters": {
                "destinations": ["Kochi", "Alleppey", "Munnar"],
                "days": 4,
                "type": "Nature",
                "description": "Cruise through serene backwaters, tea plantations, and beaches",
                "highlights": ["Houseboat Stay", "Tea Gardens", "Beach Sunset", "Ayurvedic Spa"],
                "best_season": "September - March",
                "budget": "Medium to High",
                "difficulty": "Easy",
                "ideal_for": "Couples, Nature lovers",
                "image_emoji": "🌴"
            },
            "Rajasthan Royal Experience": {
                "destinations": ["Jaipur", "Udaipur", "Jodhpur", "Jaisalmer"],
                "days": 7,
                "type": "Heritage & Culture",
                "description": "Explore majestic forts, palaces, and the Thar Desert",
                "highlights": ["City Palace", "Mehrangarh Fort", "Desert Safari", "Lake Pichola"],
                "best_season": "October - February",
                "budget": "Medium to High",
                "difficulty": "Moderate",
                "ideal_for": "Culture enthusiasts, Photographers",
                "image_emoji": "🏰"
            },
            "Himalayan Adventure": {
                "destinations": ["Manali", "Leh", "Ladakh"],
                "days": 8,
                "type": "Adventure",
                "description": "High-altitude adventure through mountain passes and monasteries",
                "highlights": ["Rohtang Pass", "Pangong Lake", "Magnetic Hill", "Buddhist Monasteries"],
                "best_season": "May - September",
                "budget": "High",
                "difficulty": "Challenging",
                "ideal_for": "Adventure seekers, Bikers",
                "image_emoji": "⛰️"
            },
            "Goa Beach Escape": {
                "destinations": ["North Goa", "South Goa"],
                "days": 3,
                "type": "Beach & Party",
                "description": "Relax on beautiful beaches, water sports, and vibrant nightlife",
                "highlights": ["Baga Beach", "Fort Aguada", "Beach Shacks", "Water Sports"],
                "best_season": "November - February",
                "budget": "Low to Medium",
                "difficulty": "Easy",
                "ideal_for": "Beach lovers, Party enthusiasts",
                "image_emoji": "🏖️"
            },
            "Spiritual Journey": {
                "destinations": ["Varanasi", "Rishikesh", "Haridwar"],
                "days": 5,
                "type": "Spiritual",
                "description": "Connect with India's spiritual heritage along the Ganges",
                "highlights": ["Ganga Aarti", "Yoga Ashrams", "Ancient Temples", "River Rafting"],
                "best_season": "October - March",
                "budget": "Low to Medium",
                "difficulty": "Easy",
                "ideal_for": "Spiritual seekers, Yoga enthusiasts",
                "image_emoji": "🕉️"
            },
            "Northeast Explorer": {
                "destinations": ["Shillong", "Cherrapunji", "Kaziranga", "Tawang"],
                "days": 7,
                "type": "Nature & Wildlife",
                "description": "Discover India's hidden gems with waterfalls, wildlife, and monasteries",
                "highlights": ["Living Root Bridges", "One-horned Rhinos", "Tawang Monastery", "Waterfalls"],
                "best_season": "March - May, September - November",
                "budget": "Medium",
                "difficulty": "Moderate",
                "ideal_for": "Nature lovers, Offbeat travelers",
                "image_emoji": "🦏"
            },
            "South India Temple Trail": {
                "destinations": ["Chennai", "Mahabalipuram", "Thanjavur", "Madurai"],
                "days": 6,
                "type": "Heritage & Religious",
                "description": "Explore ancient Dravidian temples and rich cultural heritage",
                "highlights": ["Shore Temple", "Brihadeeswarar Temple", "Meenakshi Temple", "Beach Town"],
                "best_season": "November - February",
                "budget": "Medium",
                "difficulty": "Easy",
                "ideal_for": "History buffs, Architecture lovers",
                "image_emoji": "🛕"
            },
            "Mumbai to Goa Road Trip": {
                "destinations": ["Mumbai", "Lonavala", "Goa"],
                "days": 5,
                "type": "Road Trip",
                "description": "Coastal highway adventure with hill stations and beaches",
                "highlights": ["Marine Drive", "Karla Caves", "Coastal Highway", "Beach Hopping"],
                "best_season": "October - February",
                "budget": "Medium",
                "difficulty": "Easy",
                "ideal_for": "Road trip enthusiasts, Couples",
                "image_emoji": "🚗"
            },
            "Wildlife Safari Circuit": {
                "destinations": ["Jim Corbett", "Ranthambore", "Kanha"],
                "days": 6,
                "type": "Wildlife",
                "description": "Spot tigers and diverse wildlife in premier national parks",
                "highlights": ["Tiger Safari", "Bird Watching", "Jungle Lodges", "Nature Walks"],
                "best_season": "October - April",
                "budget": "High",
                "difficulty": "Easy",
                "ideal_for": "Wildlife photographers, Nature enthusiasts",
                "image_emoji": "🐅"
            }
        }
        return itineraries
    
    def get_all_flashcards(self):
        """Get all popular itinerary flashcards"""
        return self.popular_itineraries
    
    def get_flashcard_by_name(self, name):
        """Get specific flashcard by name"""
        return self.popular_itineraries.get(name)
    
    def get_flashcards_by_type(self, trip_type):
        """Filter flashcards by type"""
        filtered = {}
        for name, details in self.popular_itineraries.items():
            if trip_type.lower() in details['type'].lower():
                filtered[name] = details
        return filtered
    
    def get_flashcards_by_budget(self, budget_level):
        """Filter flashcards by budget"""
        filtered = {}
        for name, details in self.popular_itineraries.items():
            if budget_level.lower() in details['budget'].lower():
                filtered[name] = details
        return filtered
    
    def get_random_flashcards(self, n=3):
        """Get random flashcards for suggestions"""
        all_names = list(self.popular_itineraries.keys())
        random_names = random.sample(all_names, min(n, len(all_names)))
        return {name: self.popular_itineraries[name] for name in random_names}
    
    def search_flashcards(self, query):
        """Search flashcards by keyword"""
        query_lower = query.lower()
        filtered = {}
        
        for name, details in self.popular_itineraries.items():
            # Search in name, description, and destinations
            if (query_lower in name.lower() or 
                query_lower in details['description'].lower() or
                any(query_lower in dest.lower() for dest in details['destinations'])):
                filtered[name] = details
        
        return filtered

if __name__ == "__main__":
    # Test flashcards
    flashcard_gen = FlashcardGenerator()
    
    print("🎴 Popular Itineraries:")
    print("=" * 60)
    for name, details in flashcard_gen.get_all_flashcards().items():
        print(f"\n{details['image_emoji']} {name}")
        print(f"   Days: {details['days']} | Budget: {details['budget']}")
        print(f"   {details['description']}")
        print(f"   Destinations: {', '.join(details['destinations'])}")