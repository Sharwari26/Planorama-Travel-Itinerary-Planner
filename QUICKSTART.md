# 🚀 Quick Start Guide - Travel Itinerary Planner

## For Complete Beginners (5 Minutes Setup)

### Prerequisites
- Computer with Windows/Mac/Linux
- Internet connection
- No coding experience needed!

--- 

## 🎯 Option 1: Google Colab (Easiest - No Installation Required)

### Step 1: Get the Dataset (2 minutes)
1. Visit: https://www.kaggle.com/code/anmolprakash121/travel-destinations-india-analysis/notebook
2. Click the "Data" tab on the right side
3. Download the CSV file (usually named something like `travel_destinations.csv`)
4. Remember where you saved it!

### Step 2: Open Google Colab (1 minute)
1. Go to: https://colab.research.google.com/
2. Sign in with your Google account (if not already signed in)
3. Click "File" → "Upload notebook"
4. Upload the `model_training.ipynb` file from the `notebooks` folder

### Step 3: Upload Your Dataset (1 minute)
1. In Colab, look for the folder icon (📁) on the left sidebar
2. Click the upload button
3. Upload the CSV you downloaded from Kaggle
4. Wait for it to finish uploading

### Step 4: Update the Filename (30 seconds)
1. In the notebook, find this line:
   ```python
   preprocessor = DataPreprocessor('data/raw/travel_data.csv')
   ```
2. Change `travel_data.csv` to match your uploaded filename

### Step 5: Run the Training (5 minutes)
1. Click "Runtime" → "Run all"
2. Wait for all cells to execute (grab a coffee! ☕)
3. You'll see progress messages as it trains

### Step 6: Download the Trained Model (1 minute)
1. After training completes, find the `data` folder in the file browser
2. Right-click on `data` folder
3. Click "Download"
4. Save the ZIP file

### Step 7: Setup Locally
1. Extract the downloaded ZIP file
2. Open your terminal/command prompt
3. Navigate to your project folder:
   ```bash
   cd path/to/travel-itinerary-planner
   ```
4. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
5. Place the extracted `data` folder in your project directory
6. Run the app:
   ```bash
   streamlit run app.py
   ```

✨ **That's it!** Your app will open in a browser at http://localhost:8501

---

## 🖥️ Option 2: VS Code (For Developers)

### Step 1: Install Python
- Download from: https://www.python.org/downloads/
- During installation, CHECK "Add Python to PATH"

### Step 2: Install VS Code
- Download from: https://code.visualstudio.com/
- Install the Python extension in VS Code

### Step 3: Setup Project
```bash
# Open terminal in VS Code (Ctrl+`)

# Create project folder
mkdir travel-itinerary-planner
cd travel-itinerary-planner

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Step 4: Get Dataset
1. Download from Kaggle (see Option 1, Step 1)
2. Create folder: `data/raw/`
3. Place CSV there and rename to: `travel_data.csv`

### Step 5: Train Model
```bash
# Simply run:
python train.py
```

Wait 5-10 minutes for training to complete.

### Step 6: Run App
```bash
streamlit run app.py
```

Browser opens automatically at http://localhost:8501

---

## 📝 File Checklist

Before running the app, ensure you have:

```
travel-itinerary-planner/
├── ✅ app.py
├── ✅ train.py
├── ✅ requirements.txt
├── ✅ data/
│   ├── ✅ raw/
│   │   └── ✅ travel_data.csv  (your dataset)
│   ├── ✅ processed/  (created by training)
│   └── ✅ models/     (created by training)
└── ✅ src/
    ├── ✅ __init__.py
    ├── ✅ data_preprocessing.py
    ├── ✅ model_training.py
    ├── ✅ itinerary_generator.py
    └── ✅ flashcards.py
```

---

## 🐛 Common Issues & Fixes

### Issue 1: "Python not found"
**Fix:**
- Reinstall Python and check "Add to PATH"
- Restart terminal/VS Code after installation

### Issue 2: "pip: command not found"
**Fix:**
```bash
# Use python -m pip instead:
python -m pip install -r requirements.txt
```

### Issue 3: "No module named 'streamlit'"
**Fix:**
```bash
pip install streamlit
# or
python -m pip install streamlit
```

### Issue 4: "Dataset not found"
**Fix:**
- Check file is in `data/raw/` folder
- Verify filename matches in code
- Use absolute path if needed

### Issue 5: Training fails
**Fix:**
- Check dataset CSV format
- Ensure all columns are present
- Try with smaller dataset first

---

## 💡 Pro Tips

1. **First time?** Use Google Colab - it's easiest!

2. **Want to experiment?** Change parameters in `src/model_training.py`:
   ```python
   n_neighbors=10  # Try different values: 5, 15, 20
   max_features=100  # Try: 50, 150, 200
   ```

3. **Slow training?** Use fewer data points:
   ```python
   df = df.head(100)  # Use only first 100 rows
   ```

4. **Custom destinations?** Edit `src/flashcards.py` to add your own!

5. **Want more days?** Adjust in itinerary generation:
   ```python
   attractions_per_day = 3  # Change to 4 or 5
   ```

---

## 🎓 Learning Resources

- **Streamlit Tutorial**: https://docs.streamlit.io/
- **Pandas Basics**: https://pandas.pydata.org/docs/
- **Scikit-learn**: https://scikit-learn.org/stable/

---

## 🆘 Still Stuck?

1. Re-read this guide carefully
2. Check the README.md for detailed instructions
3. Make sure all files are in correct locations
4. Try the Colab method if VS Code isn't working

---

## ✅ Success Checklist

Before asking for help, verify:
- [ ] Python installed and in PATH
- [ ] All files downloaded/created
- [ ] Dataset in correct location
- [ ] Requirements installed
- [ ] Training completed successfully
- [ ] No error messages during training

---

**🎉 Enjoy planning your travels!** ✈️🌍

*Having fun? Consider starring the project and sharing with friends!*