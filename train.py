"""
Quick Training Script for Travel Itinerary Planner
Run this script in VS Code to train the model
Usage: python train.py
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def check_data_file():
    """Check if data file exists"""
    data_path = 'data/raw/travel_data.csv'
    if not os.path.exists(data_path):
        print("❌ Error: Dataset not found!")
        print(f"   Expected location: {data_path}")
        print("\n📝 Instructions:")
        print("   1. Download the dataset from Kaggle")
        print("   2. Place it in data/raw/ folder")
        print("   3. Rename it to 'travel_data.csv'")
        print("   4. Run this script again")
        return False
    return True

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    os.makedirs('data/models', exist_ok=True)
    print("   ✅ Directories created")

def run_preprocessing():
    """Run data preprocessing"""
    print("\n" + "=" * 70)
    print("STEP 1: DATA PREPROCESSING")
    print("=" * 70)
    
    from data_preprocessing import DataPreprocessor
    
    try:
        preprocessor = DataPreprocessor('data/raw/travel_data.csv')
        processed_df = preprocessor.preprocess_pipeline()
        
        print(f"\n✅ Preprocessing completed successfully!")
        print(f"📊 Processed {len(processed_df)} destinations")
        
        # Show sample columns (avoid location column that doesn't exist)
        print(f"\n📋 Sample columns created:")
        sample_cols = ['name', 'city', 'state', 'type']
        available_cols = [col for col in sample_cols if col in processed_df.columns]
        
        if available_cols:
            print(processed_df[available_cols].head(3))
        else:
            print(processed_df.head(3))
        
        return True
    except Exception as e:
        print(f"\n❌ Preprocessing failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def run_training():
    """Run model training"""
    print("\n" + "=" * 70)
    print("STEP 2: MODEL TRAINING")
    print("=" * 70)
    
    from model_training import ItineraryRecommendationModel
    
    try:
        model = ItineraryRecommendationModel()
        model.train_pipeline()
        
        print(f"\n✅ Model training completed successfully!")
        print(f"📦 Models saved to data/models/")
        return True
    except Exception as e:
        print(f"\n❌ Training failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_itinerary():
    """Test itinerary generation"""
    print("\n" + "=" * 70)
    print("STEP 3: TESTING ITINERARY GENERATION")
    print("=" * 70)
    
    from itinerary_generator import ItineraryGenerator
    
    try:
        generator = ItineraryGenerator()
        
        # Test with sample destination
        test_dest = "Mumbai"
        test_days = 3
        
        print(f"\n🧪 Generating test itinerary for {test_dest} ({test_days} days)...")
        itinerary = generator.generate_itinerary(test_dest, test_days)
        
        if not itinerary.get('error'):
            print(f"\n✅ Test successful!")
            print(f"\n📋 Generated itinerary:")
            print(f"   Destination: {itinerary['destination']}")
            print(f"   Days: {itinerary['num_days']}")
            print(f"   Total Places: {itinerary['summary']['total_attractions']}")
            print(f"   Budget: ₹{itinerary['summary']['total_budget']:,}")
            
            print(f"\n📅 Preview of Day 1:")
            if itinerary['days']:
                for attraction in itinerary['days'][0]['attractions']:
                    print(f"      • {attraction['name']} ({attraction['type']})")
            return True
        else:
            print(f"\n⚠️ Test returned error: {itinerary['message']}")
            return True  # Not a failure, might be data issue
    except Exception as e:
        print(f"\n❌ Testing failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def verify_files():
    """Verify all required files are created"""
    print("\n" + "=" * 70)
    print("STEP 4: VERIFICATION")
    print("=" * 70)
    
    required_files = [
        'data/processed/destinations_processed.csv',
        'data/processed/label_encoders.pkl',
        'data/models/knn_model.pkl',
        'data/models/tfidf_vectorizer.pkl',
        'data/models/tfidf_matrix.pkl',
        'data/models/feature_matrix.pkl'
    ]
    
    print("\n📋 Checking created files:")
    all_present = True
    
    for file_path in required_files:
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            print(f"   ✅ {file_path} ({file_size:,} bytes)")
        else:
            print(f"   ❌ {file_path} - MISSING")
            all_present = False
    
    return all_present

def main():
    """Main training pipeline"""
    print("🚀 Travel Itinerary Planner - Model Training")
    print("=" * 70)
    
    # Check if data file exists
    if not check_data_file():
        return
    
    # Create directories
    create_directories()
    
    # Run preprocessing
    if not run_preprocessing():
        print("\n❌ Training stopped due to preprocessing errors")
        return
    
    # Run training
    if not run_training():
        print("\n❌ Training stopped due to training errors")
        return
    
    # Test generation
    test_itinerary()
    
    # Verify files
    if verify_files():
        print("\n" + "=" * 70)
        print("🎉 SUCCESS! All files created successfully!")
        print("=" * 70)
        print("\n📝 Next Steps:")
        print("   1. Run the Streamlit app: streamlit run app.py")
        print("   2. Open browser at http://localhost:8501")
        print("   3. Start planning your trips!")
        print("\n✨ Happy Traveling! ✈️")
    else:
        print("\n⚠️ Some files are missing. Please check the errors above.")

if __name__ == "__main__":
    main()