import pandas as pd
import streamlit as st
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="Loan Predictor", layout="wide", initial_sidebar_state="collapsed")

# Load dataset
df = pd.read_csv("loan_approval.csv")

# Handle missing values
df["Income"] = df["Income"].fillna(df["Income"].median()) # type: ignore
df["Employment_Type"] = df["Employment_Type"].fillna(df["Employment_Type"].mode()[0]) # type: ignore

# Encode
le = LabelEncoder()
df["Employment_Type"] = le.fit_transform(df["Employment_Type"])

# Split
X = df.drop("Loan_Approved", axis=1)
y = df["Loan_Approved"]

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# ---------------- UI ----------------
st.markdown("""
<style>
    /* Import modern font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif !important;
    }

    /* Overall page background */
    .stApp {
        background: linear-gradient(135deg, #064e3b 0%, #0f766e 100%) !important;
        overflow: hidden !important; /* Force no scrolling */
    }

    /* Hide Streamlit header & top padding */
    header {
        display: none !important;
    }

    /* Main block container centering */
    .block-container, [data-testid="block-container"] {
        padding: 0 !important;
        max-width: 100% !important;
        height: 100vh !important;
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
    }

    /* Container holding the columns */
    div[data-testid="stHorizontalBlock"] {
        width: 100% !important;
        height: 100vh !important;
        align-items: center !important;
        gap: 0 !important;
        margin: 0 !important;
    }

    /* Left Panel Styling */
    [data-testid="column"]:nth-of-type(1) {
        background: transparent !important;
        color: white !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: center !important;
        height: 100vh !important;
        padding: 0 !important;
    }

    /* Right Panel Styling */
    [data-testid="column"]:nth-of-type(2) {
        background-color: #ecfdf5 !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: center !important;
        height: 100vh !important;
        padding: 0 !important;
    }

    /* Fix Streamlit's inner vertical block for perfect centering */
    [data-testid="column"] > div[data-testid="stVerticalBlock"] {
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: center !important;
        height: 100% !important;
        width: 100% !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    /* Compact Form Container */
    [data-testid="stForm"] {
        background-color: #ffffff !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08) !important;
        border: none !important;
        max-width: 400px !important;
        width: 100% !important;
        margin: 0 auto !important; /* Perfect horizontal center */
        box-sizing: border-box !important;
    }
    
    /* Internal form blocks fixing */
    [data-testid="stForm"] [data-testid="stVerticalBlock"] {
        gap: 0.5rem !important;
        align-items: stretch !important; /* Keep inputs full width of container */
        justify-content: flex-start !important;
    }

    /* Tightly pack inputs safely without overlapping labels */
    div.row-widget.stNumberInput, div.row-widget.stSelectbox {
        margin-bottom: 0 !important;
    }

    /* Enforce Label Visibility and clean typography */
    label, .stLabel {
        display: inline-block !important;
        visibility: visible !important;
        font-weight: 600 !important;
        color: #334155 !important;
        margin-bottom: 0.2rem !important;
        font-size: 0.95rem !important;
        opacity: 1 !important;
    }

    /* Title size reduction for compactness */
    .form-title {
        text-align: center;
        color: #1e293b;
        margin-bottom: 0.5rem;
        font-weight: 600;
        font-size: 1.25rem;
    }

    /* Predict Button Container */
    [data-testid="stFormSubmitButton"] {
        display: flex !important;
        justify-content: center !important;
        width: 100% !important;
        margin-top: 0.5rem !important;
        margin-bottom: 0 !important;
    }

    /* Predict Button Styling Override */
    div.stButton > button, [data-testid="stFormSubmitButton"] button {
        width: 100% !important;
        max-width: 250px !important; 
        background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important; 
        padding: 0.5rem 1rem !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 6px rgba(16, 185, 129, 0.25) !important;
        display: block !important;
        margin: 0 auto !important;
    }
    
    /* Fix text wrapping issue */
    div.stButton > button p, [data-testid="stFormSubmitButton"] button p {
        white-space: nowrap !important;
        font-size: 1.1rem !important;
        margin: 0 !important;
    }
    
    div.stButton > button:hover, [data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 12px rgba(16, 185, 129, 0.4) !important;
        background: linear-gradient(135deg, #047857 0%, #059669 100%) !important;
        color: white !important;
    }

    /* Compact Results Card inside Form */
    .compact-result {
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
        margin-top: 1rem !important;
        margin-bottom: 1.5rem !important;
        font-size: 1.15rem;
        font-weight: 600;
    }
    .result-approved {
        background-color: #ecfdf5;
        border-left: 4px solid #10b981;
        color: #047857;
    }
    .result-rejected {
        background-color: #fef2f2;
        border-left: 4px solid #ef4444;
        color: #b91c1c;
    }

    /* Small screens fallback */
    @media (max-width: 768px) {
        .stApp { overflow: auto !important; }
        .block-container, [data-testid="block-container"] {
            height: auto !important;
            display: block !important;
            overflow-x: hidden !important;
            padding-top: 1rem !important;
        }
        div[data-testid="stHorizontalBlock"] {
            flex-direction: column !important;
            flex-wrap: wrap !important;
            display: flex !important;
            height: auto !important;
            margin-top: 0 !important;
        }
        div[data-testid="column"] {
            flex: 1 1 100% !important;
            width: 100% !important;
            min-width: 100% !important;
            max-width: 100% !important;
            height: auto !important;
            padding: 0.5rem 1rem !important;
            display: block !important;
        }
        [data-testid="column"] > div[data-testid="stVerticalBlock"] {
            height: auto !important;
            display: block !important;
        }
        .hero-container {
            height: auto !important !important;
            padding: 0.5rem 1rem 1rem 1rem !important;
        }
        .hero-title {
            font-size: 2.2rem !important;
            word-wrap: break-word !important;
            overflow-wrap: break-word !important;
        }
        .hero-subtitle {
            word-wrap: break-word !important;
            overflow-wrap: break-word !important;
            white-space: normal !important;
        }
    }
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
        <div class="hero-container" style="display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; height: 100%; width: 100%;">
            <div style="font-size: 3.5rem; margin-bottom: 0.5rem;"></div>
            <h1 class="hero-title" style="font-size: 2.5rem; font-weight: 700; margin-bottom: 0.5rem; line-height: 1.2; color: #f8fafc;">
                Loan Approval <br> Prediction System
            </h1>
            <p class="hero-subtitle" style="font-size: 1.1rem; color: #cbd5e1; font-weight: 400; margin: 0;">
                Check your loan eligibility instantly.
            </p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    with st.form("prediction_form"):
        st.markdown("<div class='form-title'>Applicant Details</div>", unsafe_allow_html=True)
        
        age = st.number_input("Age", min_value=18, max_value=100, step=1, value=None, placeholder="18")
        income = st.number_input("Income (Rs)", min_value=0.0, step=1000.0, value=None, format="%.2f", placeholder="0.00")
        loan_amount = st.number_input("Loan Amount (Rs)", min_value=0.0, step=1000.0, value=None, format="%.2f", placeholder="0.00")
        credit_score = st.number_input("Credit Score", min_value=300, max_value=900, step=1, value=None, placeholder="300")
        employment_type_str = st.selectbox(
            "Employment Type",
            ["Salaried", "Self-Employed", "Unemployed"]
        )
        
        # Placeholder for compact result placement inside the form
        result_placeholder = st.empty()
        
        # We wrap the form_submit_button to ensure the wrapper is centered.
        submitted = st.form_submit_button("Predict")

    if submitted:
        if age is None or income is None or loan_amount is None or credit_score is None:
            result_placeholder.error("Please fill in all input fields.")
        elif age < 18:
            result_placeholder.error("Age must be at least 18")
        elif credit_score < 300 or credit_score > 900:
            result_placeholder.error("Credit Score must be between 300 and 900")
        else:
            # Encode input
            employment_type_encoded = le.transform([employment_type_str])[0]
            
            new_data = pd.DataFrame({
                'Age': [age],
                'Income': [income],
                'Loan_Amount': [loan_amount],
                'Credit_Score': [credit_score],
                'Employment_Type': [employment_type_encoded]
            })

            prediction = model.predict(new_data)[0]
            probability = model.predict_proba(new_data)[0]
            
            if prediction == 1:
                result_placeholder.markdown("""
                <div class="compact-result result-approved">
                    Loan Approved
                </div>
                """, unsafe_allow_html=True)
            else:
                result_placeholder.markdown("""
                <div class="compact-result result-rejected">
                    Loan Not Approved
                </div>
                """, unsafe_allow_html=True)