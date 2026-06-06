import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
import pickle
import os

class DataPreprocessor:
    def __init__(self, raw_data_path):
        self.raw_data_path = raw_data_path
        self.label_encoders = {}
        self.scaler = StandardScaler()
        
    def load_data(self):
        """Load raw data from CSV"""
        print("Loading data...")
        df = pd.read_csv(self.raw_data_path)
        return df
    
    def clean_data(self, df):
        """Clean and preprocess the data"""
        print("Cleaning data...")
        
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Get column names (case-insensitive)
        columns_lower = {col.lower(): col for col in df.columns}
        
        # Handle missing values - adapt to whatever columns exist
        fill_values = {}
        
        if 'best_time_to_visit' in columns_lower:
            fill_values[columns_lower['best_time_to_visit']] = 'Year Round'
        elif 'best time to visit' in columns_lower:
            fill_values[columns_lower['best time to visit']] = 'Year Round'
        elif 'season' in columns_lower:
            fill_values[columns_lower['season']] = 'Year Round'
            
        if 'budget' in columns_lower:
            fill_values[columns_lower['budget']] = 'Medium'
        elif 'cost' in columns_lower:
            fill_values[columns_lower['cost']] = 'Medium'
            
        if 'description' in columns_lower:
            fill_values[columns_lower['description']] = 'A wonderful place to visit'
        elif 'details' in columns_lower:
            fill_values[columns_lower['details']] = 'A wonderful place to visit'
        
        df = df.fillna(fill_values)
        
        # Standardize column names
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
        
        return df
    
    def feature_engineering(self, df):
        """Create additional features - handles various column name formats"""
        print("Engineering features...")
        
        # Get available columns
        cols = df.columns.tolist()
        cols_lower = [c.lower() for c in cols]
        
        # === HANDLE LOCATION/CITY/STATE ===
        # Find location-related column
        location_col = None
        for possible_name in ['location', 'place', 'city', 'destination', 'area']:
            if possible_name in cols_lower:
                location_col = cols[cols_lower.index(possible_name)]
                break
        
        if location_col and location_col in df.columns:
            # Try to extract state and city
            df['state'] = df[location_col].apply(
                lambda x: x.split(',')[-1].strip() if isinstance(x, str) and ',' in x else str(x)
            )
            df['city'] = df[location_col].apply(
                lambda x: x.split(',')[0].strip() if isinstance(x, str) and ',' in x else str(x)
            )
        else:
            # Check if state and city columns exist separately
            state_col = None
            city_col = None
            
            for possible in ['state', 'region', 'province']:
                if possible in cols_lower:
                    state_col = cols[cols_lower.index(possible)]
                    break
            
            for possible in ['city', 'town', 'district']:
                if possible in cols_lower:
                    city_col = cols[cols_lower.index(possible)]
                    break
            
            df['state'] = df[state_col] if state_col else 'India'
            df['city'] = df[city_col] if city_col else 'Unknown'
        
        # === HANDLE POPULARITY/RATING ===
        popularity_col = None
        for possible in ['significance', 'importance', 'rating', 'popularity', 'rank']:
            if possible in cols_lower:
                popularity_col = cols[cols_lower.index(possible)]
                break
        
        if popularity_col:
            # Try to map text values
            significance_scores = {
                'major': 3, 'high': 3, 'top': 3,
                'medium': 2, 'moderate': 2, 'average': 2,
                'minor': 1, 'low': 1, 'small': 1
            }
            
            # Try numeric conversion first
            df['popularity_score'] = pd.to_numeric(df[popularity_col], errors='coerce')
            
            # If that didn't work, try text mapping
            if df['popularity_score'].isna().all():
                df['popularity_score'] = df[popularity_col].astype(str).str.lower().map(significance_scores)
            
            # Fill any remaining NaN with 2
            df['popularity_score'] = df['popularity_score'].fillna(2)
        else:
            df['popularity_score'] = 2
        
        # === HANDLE BUDGET/COST ===
        budget_col = None
        for possible in ['budget', 'cost', 'price', 'expense']:
            if possible in cols_lower:
                budget_col = cols[cols_lower.index(possible)]
                break
        
        if budget_col:
            budget_scores = {
                'low': 1, 'cheap': 1, 'budget': 1, 'affordable': 1,
                'medium': 2, 'moderate': 2, 'average': 2,
                'high': 3, 'expensive': 3, 'luxury': 3, 'premium': 3
            }
            
            # Try numeric conversion
            df['budget_score'] = pd.to_numeric(df[budget_col], errors='coerce')
            
            # If that didn't work, try text mapping
            if df['budget_score'].isna().all():
                df['budget_score'] = df[budget_col].astype(str).str.lower().map(budget_scores)
            
            # Fill NaN
            df['budget_score'] = df['budget_score'].fillna(2)
        else:
            df['budget_score'] = 2
        
        return df
    
    def encode_categorical(self, df):
        """Encode categorical variables"""
        print("Encoding categorical variables...")
        
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        # Exclude certain columns from encoding
        exclude_patterns = ['name', 'description', 'location', 'city', 'detail', 'info', 'url', 'link']
        categorical_cols = [
            col for col in categorical_cols 
            if not any(pattern in col.lower() for pattern in exclude_patterns)
        ]
        
        for col in categorical_cols:
            if col in df.columns:
                try:
                    le = LabelEncoder()
                    df[f'{col}_encoded'] = le.fit_transform(df[col].astype(str))
                    self.label_encoders[col] = le
                except Exception as e:
                    print(f"   Warning: Could not encode column '{col}': {e}")
        
        return df
    
    def create_destination_clusters(self, df):
        """Group destinations by proximity"""
        print("Creating destination clusters...")
        
        # Simple clustering based on state/region
        if 'state' in df.columns:
            df['region_cluster'] = pd.factorize(df['state'])[0]
        else:
            df['region_cluster'] = 0
        
        return df
    
    def save_processed_data(self, df, output_path):
        """Save processed data"""
        print(f"Saving processed data to {output_path}...")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        
        # Save encoders
        encoder_path = 'data/processed/label_encoders.pkl'
        os.makedirs(os.path.dirname(encoder_path), exist_ok=True)
        with open(encoder_path, 'wb') as f:
            pickle.dump(self.label_encoders, f)
        
        print("Data preprocessing complete!")
        return df
    
    def preprocess_pipeline(self, output_path='data/processed/destinations_processed.csv'):
        """Complete preprocessing pipeline"""
        try:
            df = self.load_data()
            print(f"   Loaded {len(df)} rows with {len(df.columns)} columns")
            print(f"   Columns: {df.columns.tolist()[:5]}...")
            
            df = self.clean_data(df)
            df = self.feature_engineering(df)
            df = self.encode_categorical(df)
            df = self.create_destination_clusters(df)
            df = self.save_processed_data(df, output_path)
            return df
        except Exception as e:
            print(f"   Error during preprocessing: {str(e)}")
            raise

if __name__ == "__main__":
    # Run preprocessing
    preprocessor = DataPreprocessor('data/raw/travel_data.csv')
    df = preprocessor.preprocess_pipeline()
    print(f"Processed {len(df)} destinations")
    print(df.head())