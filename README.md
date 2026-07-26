
# 🌾 Crop Yield Predictor

An intelligent Machine Learning web application that predicts crop yield based on environmental and agricultural factors. Built using **Python**, **Scikit-Learn**, and **Streamlit**, the application provides accurate crop yield predictions with an interactive user interface and several advanced features.

---

## 📌 Project Overview

Crop Yield Predictor helps farmers, researchers, and agriculture enthusiasts estimate crop yield by analyzing various environmental conditions.

The application uses a trained **Random Forest Regression** model to predict crop yield based on:

- 🌍 Country
- 🌱 Crop
- 📅 Year
- 🌧️ Average Rainfall
- 🧪 Pesticide Usage
- 🌡️ Average Temperature

---

## ✨ Features

### 🤖 Machine Learning
- Random Forest Regression model
- Data preprocessing and label encoding
- Fast and accurate predictions
- Compressed model loading (`.pkl.gz`)

### 🌐 Multi-Language Support
Supports:
- 🇺🇸 English
- 🇮🇳 Hindi
- 🇮🇳 Marathi

### 🔐 User Authentication
- Secure login system
- Individual user accounts
- Protected application access

### 📈 Scenario Comparison
Compare crop yield under different environmental conditions:

- Current Scenario
- Higher Rainfall
- Warmer Climate

### 📊 Feature Importance Analysis
Visualizes which features contribute the most to crop yield prediction.

### 📂 Prediction History
Each user's prediction history is stored separately and includes:
- Timestamp
- Country
- Crop
- Environmental parameters
- Predicted yield

### 📥 CSV Export
Download your complete prediction history as a CSV file.

### 📊 User Statistics
Displays:
- Total predictions
- Number of crops analyzed
- Countries analyzed

### 🎨 Modern UI
- Dark theme
- Responsive layout
- Interactive charts
- Easy-to-use interface

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- Python

### Machine Learning
- Scikit-Learn
- Random Forest Regressor

### Data Processing
- Pandas
- NumPy

### Visualization
- Matplotlib

### Authentication
- bcrypt

---

## 📂 Project Structure

```
Crop-Yield-Predictor/
│
├── app.py
├── ml model.ipynb
├── requirements.txt
├── crop_yield_model.pkl.gz
├── dropdown_data.json
├── database_auth.py
├── user_<username>_history.json
└── README.md
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Crop-Yield-Predictor.git
cd Crop-Yield-Predictor
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 📊 Input Parameters

| Parameter | Description |
|------------|-------------|
| Country | Country where crop is grown |
| Crop | Crop name |
| Year | Production year |
| Average Rainfall | Annual rainfall (mm/year) |
| Pesticides | Pesticide usage (tonnes) |
| Average Temperature | Average yearly temperature (°C) |

---

## 📈 Output

The model predicts:

**Crop Yield (hg/ha)**

along with graphical analysis and scenario comparison.

---

## 📸 Screenshots

> Add screenshots here after deployment.

Example:

```
screenshots/
    home.png
    prediction.png
    comparison.png
    feature_importance.png
```

---

## 🔮 Future Improvements

- Weather API Integration
- Fertilizer Recommendation System
- Soil Analysis Module
- Crop Recommendation
- Disease Prediction
- Live Climate Data
- Mobile Responsive Design
- Cloud Deployment

---

## 👨‍💻 Author

**Pravin Ajinath Garje**

- GitHub: https://github.com/pravin0415
- LinkedIn: https://www.linkedin.com/in/garjepravin

---

## ⭐ If you found this project useful

Please consider giving it a **Star ⭐** on GitHub.

It helps support the project and motivates future improvements.
