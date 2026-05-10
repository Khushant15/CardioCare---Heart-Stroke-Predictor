# CardioCare | Heart Health Predictor 🫀

CardioCare is a modern, AI-powered web application designed to help individuals assess their heart health profile. Using a **Random Forest Machine Learning model**, the app analyzes clinical features to provide a health score, personalized recommendations, and a downloadable assessment report.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

## ✨ Features

- **AI-Powered Analysis**: Uses a trained Random Forest model to predict heart health risks.
- **Premium UI**: A sleek, dark-mode "Glassmorphism" interface built with Streamlit.
- **Interactive Inputs**: Easy-to-use sliders and dropdowns for entering health data.
- **Smart Recommendations**: Personalized health tips based on input values.
- **Downloadable Reports**: Save a text-based summary of your heart health check.

## 📂 Project Structure

- `app.py`: Main Streamlit application file.
- `HeartdiseaseFinal.ipynb`: Notebook containing model training and EDA.
- `heart.csv`: The dataset used for training.
- `*.pkl`: Serialized model, scaler, and column metadata.
- `requirements.txt`: List of dependencies.
- `.gitignore`: Excludes unnecessary files from GitHub.

## 🚀 Installation & Usage

1. **Clone & Install**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run**:
   ```bash
   streamlit run app.py
   ```

## ⚠️ Disclaimer

*This application is for educational purposes only. Always consult a doctor for medical advice.*

---
Made with ❤️ by Khushant
