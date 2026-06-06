import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors
import pickle
import os

class ItineraryRecommendationModel:
    def __init__(self, data_path='data/processed/destinations_processed.csv'):
        self.data_path = data_path
        self.df = None
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.knn_model = None
        self.feature_matrix = None
        
    def load_data(self):
        """Load preprocessed data"""
        print("Loading preprocessed data...")
        self.df = pd.read_csv(self.data_path)
        return self.df
    
    def create_text_features(self):
        """Create TF-IDF features from text descriptions"""
        print("Creating text features...")
        
        # Combine relevant text columns
        text_columns = []
        if 'type' in self.df.columns:
            text_columns.append('type')
        if 'best_time_to_visit' in self.df.columns:
            text_columns.append('best_time_to_visit')
        if 'description' in self.df.columns:
            text_columns.append('description')
        
        # Create combined text
        self.df['combined_features'] = self.df[text_columns].fillna('').agg(' '.join, axis=1)
        
        # TF-IDF Vectorization
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=100,
            stop_words='english',
            ngram_range=(1, 2)
        )
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(self.df['combined_features'])
        
        return self.tfidf_matrix
    
    def create_numerical_features(self):
        """Create numerical feature matrix"""
        print("Creating numerical features...")
        
        feature_cols = []
        
        # Add encoded categorical features
        encoded_cols = [col for col in self.df.columns if col.endswith('_encoded')]
        feature_cols.extend(encoded_cols)
        
        # Add numerical scores
        if 'popularity_score' in self.df.columns:
            feature_cols.append('popularity_score')
        if 'budget_score' in self.df.columns:
            feature_cols.append('budget_score')
        
        # Create feature matrix
        if feature_cols:
            self.feature_matrix = self.df[feature_cols].fillna(0).values
        else:
            self.feature_matrix = np.zeros((len(self.df), 1))
        
        return self.feature_matrix
    
    def train_knn_model(self, n_neighbors=10):
        """Train K-Nearest Neighbors model"""
        print(f"Training KNN model with {n_neighbors} neighbors...")
        
        # Combine TF-IDF and numerical features
        tfidf_dense = self.tfidf_matrix.toarray()
        combined_features = np.hstack([tfidf_dense, self.feature_matrix])
        
        # Train KNN
        self.knn_model = NearestNeighbors(
            n_neighbors=min(n_neighbors, len(self.df)),
            metric='cosine',
            algorithm='brute'
        )
        self.knn_model.fit(combined_features)
        
        return self.knn_model
    
    def get_similar_destinations(self, destination_name, n_recommendations=5):
        """Get similar destinations based on trained model"""
        # Find the destination
        destination_idx = self.df[self.df['name'].str.lower() == destination_name.lower()].index
        
        if len(destination_idx) == 0:
            return []
        
        destination_idx = destination_idx[0]
        
        # Combine features for this destination
        tfidf_dense = self.tfidf_matrix.toarray()
        combined_features = np.hstack([tfidf_dense, self.feature_matrix])
        
        # Get similar destinations
        distances, indices = self.knn_model.kneighbors(
            combined_features[destination_idx].reshape(1, -1),
            n_neighbors=n_recommendations + 1
        )
        
        # Exclude the destination itself
        similar_indices = indices[0][1:]
        similar_destinations = self.df.iloc[similar_indices]
        
        return similar_destinations
    
    def get_destinations_by_state(self, state_name, n_destinations=10):
        """Get top destinations in a specific state"""
        state_destinations = self.df[
            self.df['state'].str.lower().str.contains(state_name.lower(), na=False)
        ]
        
        # Sort by popularity if available
        if 'popularity_score' in state_destinations.columns:
            state_destinations = state_destinations.sort_values(
                'popularity_score', ascending=False
            )
        
        return state_destinations.head(n_destinations)
    
    def save_model(self, model_dir='data/models'):
        """Save trained model and components"""
        print(f"Saving model to {model_dir}...")
        os.makedirs(model_dir, exist_ok=True)
        
        # Save KNN model
        with open(f'{model_dir}/knn_model.pkl', 'wb') as f:
            pickle.dump(self.knn_model, f)
        
        # Save TF-IDF vectorizer
        with open(f'{model_dir}/tfidf_vectorizer.pkl', 'wb') as f:
            pickle.dump(self.tfidf_vectorizer, f)
        
        # Save TF-IDF matrix
        with open(f'{model_dir}/tfidf_matrix.pkl', 'wb') as f:
            pickle.dump(self.tfidf_matrix, f)
        
        # Save feature matrix
        with open(f'{model_dir}/feature_matrix.pkl', 'wb') as f:
            pickle.dump(self.feature_matrix, f)
        
        print("Model saved successfully!")
    
    def train_pipeline(self):
        """Complete training pipeline"""
        self.load_data()
        self.create_text_features()
        self.create_numerical_features()
        self.train_knn_model()
        self.save_model()
        print("Training complete!")

if __name__ == "__main__":
    # Train the model
    model = ItineraryRecommendationModel()
    model.train_pipeline()
    
    # Test recommendations
    print("\nTesting recommendations for 'Taj Mahal'...")
    similar = model.get_similar_destinations('Taj Mahal', n_recommendations=5)
    print(similar[['name', 'location', 'type']])
    