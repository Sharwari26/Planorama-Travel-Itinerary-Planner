
# 🌍 AI Travel Itinerary Planner

An intelligent travel planning application that generates personalized itineraries for destinations across India using machine learning and AI.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

- 🤖 **AI-Powered Itinerary Generation**: Automatically create day-wise travel plans
- 🎴 **Popular Route Flashcards**: Pre-curated itineraries for trending destinations
- 📍 **Smart Grouping**: Places grouped by proximity for optimal travel
- 💰 **Budget Estimation**: Get cost estimates for your trips
- 🗺️ **Interactive Interface**: Beautiful, user-friendly Streamlit interface
- 📊 **Travel Analytics**: Insights and statistics about Indian destinations
- 🌤️ **Seasonal Recommendations**: Best time to visit suggestions

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for cloning)

## 🚀 Quick Start Guide

### Option 1: Training on Google Colab (Recommended for Beginners)

#### Step 1: Prepare Your Data

1. Go to the [Kaggle dataset](https://www.kaggle.com/code/anmolprakash121/travel-destinations-india-analysis/notebook)
2. Download the dataset CSV file
3. Note the exact filename (e.g., `travel_destinations.csv`)

#### Step 2: Setup Colab

1. Open Google Colab: https://colab.research.google.com/
2. Upload the training notebook (`notebooks/model_training.ipynb`)
3. Upload your dataset CSV to Colab

#### Step 3: Run Training

```python
# In Colab, run each cell sequentially
# The notebook will:
# 1. Install required packages
# 2. Preprocess the data
# 3. Train the recommendation model
# 4. Save all necessary files
```

#### Step 4: Download Trained Models

1. After training completes, find the `data` folder in Colab's file browser
2. Right-click on `data` folder → Download
3. Extract the downloaded zip to your project directory

#### Step 5: Run Streamlit App

```bash
# In your local terminal
cd your-project-directory
pip install -r requirements.txt
streamlit run app.py
```

### Option 2: Training on VS Code (For Advanced Users)

#### Step 1: Clone/Download Project

```bash
# Clone the repository or create project structure
mkdir travel-itinerary-planner
cd travel-itinerary-planner

# Create folder structure
mkdir -p data/raw data/processed data/models src components notebooks assets
```

#### Step 2: Setup Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Step 3: Prepare Data

```bash
# Download dataset from Kaggle
# Place CSV file in data/raw/ folder
# Rename it to: travel_data.csv
```

#### Step 4: Train Model

You have two options:

**Option A: Using Jupyter Notebook in VS Code**

1. Install Jupyter extension in VS Code
2. Open `notebooks/model_training.ipynb`
3. Select your Python environment (venv)
4. Run all cells

**Option B: Using Python Scripts**

```bash
# Run preprocessing
python -c "from src.data_preprocessing import DataPreprocessor; p = DataPreprocessor('data/raw/travel_data.csv'); p.preprocess_pipeline()"

# Run model training
python -c "from src.model_training import ItineraryRecommendationModel; m = ItineraryRecommendationModel(); m.train_pipeline()"
```

Or create a simple training script:

```bash
# Create train.py in project root
cat > train.py << 'EOF'
from src.data_preprocessing import DataPreprocessor
from src.model_training import ItineraryRecommendationModel

print("Starting preprocessing...")
preprocessor = DataPreprocessor('data/raw/travel_data.csv')
preprocessor.preprocess_pipeline()

print("Starting model training...")
model = ItineraryRecommendationModel()
model.train_pipeline()

print("Training complete!")
EOF

# Run it
python train.py
```

#### Step 5: Run Streamlit App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
travel-itinerary-planner/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── train.py                        # Quick training script (create this)
│
├── data/
│   ├── raw/
│   │   └── travel_data.csv        # Your dataset from Kaggle
│   ├── processed/
│   │   ├── destinations_processed.csv
│   │   └── label_encoders.pkl
│   └── models/
│       ├── knn_model.pkl
│       ├── tfidf_vectorizer.pkl
│       ├── tfidf_matrix.pkl
│       └── feature_matrix.pkl
│
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py      # Data cleaning & preparation
│   ├── model_training.py          # ML model training
│   ├── itinerary_generator.py    # Itinerary generation logic
│   ├── flashcards.py              # Popular itineraries
│   └── utils.py                   # Helper functions
│
├── components/
│   ├── __init__.py
│   ├── sidebar.py                 # Sidebar components
│   ├── map_view.py                # Map visualization
│   └── export.py                  # Export functionality
│
├── notebooks/
│   └── model_training.ipynb       # Training notebook
│
└── assets/
    ├── styles.css                 # Custom CSS
    └── images/                    # Images
```

## 🔧 Configuration

### Dataset Preparation

Your CSV should have these columns (at minimum):
- `name`: Destination name
- `location`: City/State
- `type`: Type of attraction
- `description`: Description
- `best_time_to_visit`: Best season
- `budget`: Budget category (Low/Medium/High)

### Model Configuration

Edit `src/model_training.py` to adjust:
- Number of neighbors for KNN: `n_neighbors` parameter
- TF-IDF features: `max_features` parameter
- Text processing options

## 🎯 Usage Guide

### Creating Custom Itineraries

1. Navigate to "Custom Planner" in the sidebar
2. Enter your destination (e.g., "Rajasthan", "Kerala", "Goa")
3. Select number of days
4. Click "Generate Itinerary"
5. Review your personalized day-wise plan

### Browsing Popular Routes

1. Navigate to "Popular Itineraries"
2. Use filters to find routes matching your preferences:
   - Type (Heritage, Nature, Adventure, etc.)
   - Budget (Low, Medium, High)
   - Duration (number of days)
3. Click on any route to see details

### Viewing Analytics

1. Navigate to "Travel Insights"
2. Explore various visualizations:
   - Destinations by state
   - Attraction types distribution
   - Budget categories

## 🐛 Troubleshooting

### Issue: "Models not found" error

**Solution:**
```bash
# Make sure you've run the training pipeline
# Check if these files exist:
ls data/models/
# Should see: knn_model.pkl, tfidf_vectorizer.pkl, etc.

# If missing, run training again
python train.py
```

### Issue: "ModuleNotFoundError"

**Solution:**
```bash
# Reinstall requirements
pip install -r requirements.txt

# Or install specific missing package
pip install <package-name>
```

### Issue: CSV file not found

**Solution:**
```bash
# Check file exists
ls data/raw/

# Verify filename matches in code
# Edit data_preprocessing.py if needed to match your CSV filename
```

### Issue: Streamlit doesn't start

**Solution:**
```bash
# Check if streamlit is installed
streamlit --version

# Reinstall if needed
pip install --upgrade streamlit

# Try running with full path
python -m streamlit run app.py
```

## 📊 Dataset Information

This project uses the **Travel Destinations India** dataset from Kaggle.

- **Source**: [Kaggle Dataset](https://www.kaggle.com/code/anmolprakash121/travel-destinations-india-analysis/notebook)
- **Contains**: Information about tourist destinations across India
- **Fields**: Name, Location, Type, Description, Best Time to Visit, Budget, etc.

## 🚀 Advanced Features (Coming Soon)

- [ ] PDF export of itineraries
- [ ] Interactive map with routes
- [ ] Real-time weather integration
- [ ] Hotel and flight booking integration
- [ ] User accounts and saved itineraries
- [ ] Social sharing features
- [ ] Mobile app version

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Created with ❤️ for travelers

## 🙏 Acknowledgments

- Dataset: Anmol Prakash (Kaggle)
- Framework: Streamlit
- ML Libraries: scikit-learn, pandas, numpy

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the code comments
3. Open an issue on GitHub

---

**Happy Traveling! ✈️🌍**