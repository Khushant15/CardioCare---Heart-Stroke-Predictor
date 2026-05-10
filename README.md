# CardioCare | Heart Health Predictor 🫀

CardioCare is a modern, AI-powered web application designed to help individuals assess their heart health profile. Using a **Random Forest Machine Learning model**, the app analyzes clinical features to provide a health score, personalized recommendations, and a downloadable assessment report.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

## ✨ Features

- **AI-Powered Analysis**: Uses a trained Random Forest model to predict heart health risks with high accuracy.
- **Premium UI**: A sleek, dark-mode "Glassmorphism" interface built with Streamlit.
- **Interactive Inputs**: Easy-to-use sliders and dropdowns for entering health data (Age, BP, Cholesterol, etc.).
- **Smart Recommendations**: Personalized health tips based on your specific input values.
- **Downloadable Reports**: Generate and save a text-based summary of your heart health check.
- **Clinical Labeling**: Clear explanations for medical terms like "Oldpeak" and "ST Slope".

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/heart-stroke-predictor.git
   cd heart-stroke-predictor
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## 📊 Model Information

The underlying model is a **Random Forest Classifier** trained on heart disease datasets. It considers 11 key clinical features including:
- Age & Gender
- Chest Pain Type (ASY, ATA, NAP, TA)
- Resting Blood Pressure & Cholesterol
- Fasting Blood Sugar
- Resting ECG & Max Heart Rate
- Exercise-Induced Angina
- Oldpeak & ST Slope

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Machine Learning**: Scikit-learn, Pandas, Numpy
- **Styling**: Custom CSS (Inter font, Glassmorphism)
- **Deployment**: Joblib (for model serialization)

## ⚠️ Disclaimer

*This application is intended for educational and awareness purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.*

---
Made with ❤️ by Khushant
