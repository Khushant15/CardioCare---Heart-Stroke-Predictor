import streamlit as st
import pandas as pd
import joblib
import numpy as np
import base64

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="CardioCare | Heart Health Check",
    page_icon="H",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS ---
def local_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        
        .main {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #f8fafc;
        }
        
        .stButton>button {
            background: linear-gradient(90deg, #ef4444 0%, #dc2626 100%);
            color: white;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 0.75rem;
            font-weight: 600;
            transition: all 0.3s ease;
            width: 100%;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(239, 68, 68, 0.4);
        }
        
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 1rem;
            padding: 2rem;
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 2rem;
        }
        
        h1, h2, h3 {
            color: #ffffff !important;
        }
        
        .sidebar .sidebar-content {
            background: rgba(15, 23, 42, 0.95);
        }
        
        .stMetric {
            background: rgba(255, 255, 255, 0.03);
            padding: 1rem;
            border-radius: 0.5rem;
        }
        </style>
    """, unsafe_allow_html=True)

local_css()

# --- LOAD ASSETS ---
@st.cache_resource
def load_models():
    model = joblib.load("rf_heart_model.pkl")
    scaler = joblib.load("heart_scaler.pkl")
    expected_columns = joblib.load("heart_columns.pkl")
    return model, scaler, expected_columns

try:
    model, scaler, expected_columns = load_models()
except Exception as e:
    st.error(f"Error loading models: {e}. Please ensure model files exist.")
    st.stop()

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/822/822143.png", width=80)
    st.title("CardioCare")
    st.markdown("---")
    st.markdown("### Why this matters?")
    st.write("Your heart works hard for you every second. Taking a few minutes to check in on it is a great act of self-care.")
    
    st.markdown("---")
    st.markdown("### Quick Tips for You")
    st.success("- Eat more greens\n- Take a short walk\n- Get 7-8 hours of sleep")
    
    st.markdown("---")
    st.markdown("### Source Code")
    st.markdown("[![GitHub](https://img.shields.io/badge/GitHub-View%20Source-181717?style=for-the-badge&logo=github)](https://github.com/Khushant15/heart-stroke-predictor)")
    st.caption("Made with love by Khushant")

# --- MAIN UI ---
st.title("Hello! Let's check your heart health.")
st.markdown("Fill in a few details below, and our AI will help you understand your heart's current profile. It's quick, easy, and private.")

# Create input container
with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.slider("How old are you?", 18, 100, 45)
        sex = st.selectbox("Gender", ["M", "F"], format_func=lambda x: "Male" if x == "M" else "Female")
        chest_pain = st.selectbox(
            "Have you felt any chest pain lately?", 
            ["ASY", "ATA", "NAP", "TA"], 
            format_func=lambda x: {
                "ASY": "No pain (Asymptomatic)",
                "ATA": "Mild/Occasional (Atypical)",
                "NAP": "Sharp/Non-heart related (Non-Anginal)",
                "TA": "Classic pressure (Typical Angina)"
            }[x]
        )
        resting_bp = st.number_input("What's your usual Blood Pressure? (Resting)", 80, 200, 120)

    with col2:
        cholesterol = st.number_input("What's your Cholesterol level?", 100, 600, 200)
        fasting_bs = st.selectbox(
            "Is your blood sugar usually high?", 
            [0, 1], 
            format_func=lambda x: "Yes, it's above 120" if x == 1 else "No, it's normal"
        )
        resting_ecg = st.selectbox(
            "Recent ECG result (if known)", 
            ["Normal", "ST", "LVH"], 
            format_func=lambda x: {
                "Normal": "Everything was Normal",
                "ST": "Showed some minor changes (ST)",
                "LVH": "Showed heart thickening (LVH)"
            }[x]
        )
        max_hr = st.slider("What's your highest heart rate during exercise?", 60, 220, 150)

    with col3:
        exercise_angina = st.selectbox(
            "Do you feel pain during exercise?", 
            ["N", "Y"], 
            format_func=lambda x: "Yes, I do" if x == "Y" else "No, I'm fine"
        )
        oldpeak = st.slider("Stress test score (Oldpeak)", 0.0, 6.0, 1.0, help="This is usually from a treadmill test.")
        st_slope = st.selectbox(
            "ST Slope result (if known)", 
            ["Up", "Flat", "Down"], 
            format_func=lambda x: {
                "Up": "Healthy/Rising (Up)",
                "Flat": "Steady/Flat",
                "Down": "Dropping (Down)"
            }[x]
        )
        
    st.markdown('</div>', unsafe_allow_html=True)

# --- PREDICTION LOGIC ---
if st.button("Check My Heart Health"):
    # Create a raw input dictionary
    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        f'Sex_{sex}': 1,
        f'ChestPainType_{chest_pain}': 1,
        f'RestingECG_{resting_ecg}': 1,
        f'ExerciseAngina_{exercise_angina}': 1,
        f'ST_Slope_{st_slope}': 1
    }

    # Create input dataframe
    input_df = pd.DataFrame([raw_input])

    # Fill in missing columns with 0s
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    # Reorder columns
    input_df = input_df[expected_columns]

    # Scale the input
    scaled_input = scaler.transform(input_df)

    # Make prediction
    prediction = model.predict(scaled_input)[0]
    probability = model.predict_proba(scaled_input)[0][1]

    # --- RESULTS DISPLAY ---
    st.markdown("### Here's what we found...")
    res_col1, res_col2 = st.columns([2, 1])
    
    with res_col1:
        if prediction == 1:
            st.error("Your heart needs some attention.")
            st.markdown(f"Our analysis shows a {probability:.1%} probability of heart-related concerns. Please don't worry, but do schedule a chat with your doctor soon just to be safe.")
        else:
            st.success("Looking good!")
            st.markdown(f"Your heart profile looks quite healthy ({100-probability*100:.1%} safe score). Keep up the great work with your diet and exercise!")
    
    with res_col2:
        st.metric(label="Health Score", value=f"{100-probability*100:.0f}/100", delta="Healthy" if prediction == 0 else "Needs Care")

    # --- RECOMMENDATIONS ---
    st.markdown("### Some friendly advice for you:")
    rec_col1, rec_col2 = st.columns(2)
    
    with rec_col1:
        if resting_bp > 140:
            st.markdown("- Easy on the salt: Your blood pressure is a bit high. Try seasoning with herbs instead!")
        if cholesterol > 240:
            st.markdown("- Fiber is your friend: Your cholesterol is up. More oats, beans, and veggies can help.")
        if age > 60:
            st.markdown("- Regular check-ins: At your age, a quick yearly heart scan is a great idea.")
            
    with rec_col2:
        if fasting_bs == 1:
            st.markdown("- Watch the sweets: Your blood sugar is a bit high. Try swapping sugary snacks for nuts or fruit.")
        if exercise_angina == 'Y':
            st.markdown("- Listen to your body: If you feel pain during exercise, slow down and take it easy.")

    # --- DOWNLOAD REPORT ---
    report_text = f"""
    --- My Heart Health Report ---
    Age: {age}
    Gender: {sex}
    Status: {'Needs Care' if prediction == 1 else 'Looking Good'}
    Health Score: {100-probability*100:.1f}/100
    
    My Data:
    - Blood Pressure: {resting_bp}
    - Cholesterol: {cholesterol}
    -------------------------------
    Note: This is a friendly AI check, not a medical diagnosis. Always trust your doctor!
    """
    
    b64 = base64.b64encode(report_text.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="my_heart_report.txt" style="text-decoration:none;"><button style="background-color:#4CAF50; color:white; padding:10px 20px; border:none; border-radius:5px; cursor:pointer;">Save My Report</button></a>'
    st.markdown(href, unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("---")
st.caption("Made with love by Khushant | Powered by Random Forest AI")
