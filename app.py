import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
from streamlit_option_menu import option_menu
import os
import uuid

# --- Enhanced Page Config ---
st.set_page_config(
    page_title="Churn Prediction Pro",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Enhanced Custom CSS with Modern Glassmorphism & Animations ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');
    
    /* Base Styles */
    body, .main, .block-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        font-family: 'Poppins', sans-serif !important;
        color: #1a1a2e !important;
        background-image: 
            radial-gradient(circle at 20% 50%, rgba(120, 119, 198, 0.3), transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(255, 111, 145, 0.3), transparent 50%),
            radial-gradient(circle at 40% 20%, rgba(120, 255, 214, 0.2), transparent 50%),
            linear-gradient(to right, rgba(255, 255, 255, 0.03) 1px, transparent 1px),
            linear-gradient(to bottom, rgba(255, 255, 255, 0.03) 1px, transparent 1px);
        background-size: 100% 100%, 100% 100%, 100% 100%, 30px 30px, 30px 30px;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%, 100% 100%, 50% 0%, 0 0, 0 0; }
        50% { background-position: 100% 50%, 0% 0%, 100% 100%, 0 0, 0 0; }
    }
    
    .block-container {
        background: rgba(255, 255, 255, 0.95) !important;
        border-radius: 32px !important;
        box-shadow: 
            0 8px 32px 0 rgba(31, 38, 135, 0.15),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.8) !important;
        padding: 3rem 4rem !important;
        margin: 2rem auto;
        backdrop-filter: blur(20px) saturate(180%);
        border: 1px solid rgba(255, 255, 255, 0.18);
        max-width: 1400px;
    }
    
    /* Typography */
    h1 {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        background-size: 200% 200%;
        color: transparent;
        -webkit-background-clip: text;
        background-clip: text;
        animation: gradientFlow 6s ease infinite;
        text-align: center;
        font-size: 3.5rem !important;
        font-weight: 800 !important;
        letter-spacing: -1px;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 30px rgba(102, 126, 234, 0.3);
    }
    
    @keyframes gradientFlow {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    h2, h3, h4, h5, h6, p, label {
        color: #1a1a2e !important;
    }
    
    /* Risk Cards with 3D Effect */
    .risk-card {
        border-radius: 24px;
        box-shadow: 
            0 10px 40px rgba(0, 0, 0, 0.1),
            0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 2.5rem 2rem;
        text-align: center;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
        transform-style: preserve-3d;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .risk-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(255,255,255,0.1), transparent);
        transform: rotate(45deg);
        transition: all 0.6s;
    }
    
    .risk-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 
            0 20px 60px rgba(0, 0, 0, 0.15),
            0 4px 12px rgba(0, 0, 0, 0.08);
    }
    
    .risk-card:hover::before {
        top: 150%;
    }
    
    .risk-card.high-risk {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        border-left: 8px solid #c92a2a;
        color: #fff;
        animation: pulseRisk 2s infinite;
    }
    
    .risk-card.medium-risk {
        background: linear-gradient(135deg, #ffa726 0%, #fb8c00 100%);
        border-left: 8px solid #e65100;
        color: #fff;
    }
    
    .risk-card.low-risk {
        background: linear-gradient(135deg, #51cf66 0%, #37b24d 100%);
        border-left: 8px solid #2b8a3e;
        color: #fff;
    }
    
    @keyframes pulseRisk {
        0%, 100% { box-shadow: 0 10px 40px rgba(255, 107, 107, 0.4); }
        50% { box-shadow: 0 10px 60px rgba(255, 107, 107, 0.6), 0 0 0 10px rgba(255, 107, 107, 0); }
    }
    
    /* Metric Cards with Gradient Backgrounds */
    .metric-card {
        border-radius: 24px;
        box-shadow: 
            0 8px 32px rgba(31, 38, 135, 0.15),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.5);
        padding: 2rem 1.5rem;
        text-align: center;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }
    
    .metric-card:hover::after {
        left: 100%;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 
            0 12px 48px rgba(31, 38, 135, 0.2),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.6);
    }
    
    .metric-card.primary {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #fff;
    }
    
    .metric-card.danger {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        color: #fff;
    }
    
    .metric-card.success {
        background: linear-gradient(135deg, #51cf66 0%, #37b24d 100%);
        color: #fff;
    }
    
    .metric-card.info {
        background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
        color: #fff;
    }
    
    .metric-value {
        font-size: 3.2rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        letter-spacing: -1px;
        line-height: 1;
    }
    
    .metric-label {
        font-size: 1rem;
        text-transform: uppercase;
        font-weight: 600;
        opacity: 0.95;
        letter-spacing: 1.5px;
    }
    
    /* Enhanced Buttons */
    .stButton > button {
        border-radius: 16px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #fff !important;
        font-weight: 700;
        font-size: 1.1rem !important;
        border: none;
        padding: 0.85rem 2.5rem;
        box-shadow: 
            0 4px 15px rgba(102, 126, 234, 0.4),
            inset 0 -2px 8px rgba(0, 0, 0, 0.1);
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.03);
        box-shadow: 
            0 8px 25px rgba(102, 126, 234, 0.5),
            inset 0 -2px 8px rgba(0, 0, 0, 0.1);
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(1.01);
    }
    
    /* Enhanced Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(102, 126, 234, 0.08);
        padding: 8px;
        border-radius: 16px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.6);
        border-radius: 12px;
        padding: 16px 32px;
        font-weight: 700;
        color: #667eea !important;
        transition: all 0.3s;
        border: 1px solid rgba(102, 126, 234, 0.2);
        backdrop-filter: blur(10px);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #fff !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Enhanced Form */
    [data-testid="stForm"] {
        background: rgba(26, 26, 46, 0.92) !important;
        border-radius: 28px !important;
        box-shadow: 
            0 12px 40px rgba(0, 0, 0, 0.3),
            inset 0 1px 0 0 rgba(255, 255, 255, 0.1) !important;
        padding: 2.5rem 2.5rem !important;
        margin: 2rem 0.5rem !important;
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    [data-testid="stForm"] h2, 
    [data-testid="stForm"] h3, 
    [data-testid="stForm"] p, 
    [data-testid="stForm"] label {
        color: #fff !important;
    }
    
    [data-testid="stForm"] h3 {
        color: #c4b5fd !important;
        font-weight: 700 !important;
        font-size: 1.3rem !important;
        margin-top: 1.5rem !important;
        margin-bottom: 1rem !important;
        padding-bottom: 0.5rem !important;
        border-bottom: 2px solid rgba(196, 181, 253, 0.3) !important;
    }
    
    /* Enhanced Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        padding-top: 2rem !important;
        box-shadow: 4px 0 20px rgba(0, 0, 0, 0.1);
    }
    
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3 {
        color: #fff !important;
    }
    
    /* Enhanced Scrollbar */
    ::-webkit-scrollbar {
        width: 12px;
        height: 12px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(102, 126, 234, 0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        border: 2px solid rgba(255, 255, 255, 0.2);
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Enhanced DataFrames */
    .dataframe {
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.1) !important;
    }
    
    .dataframe tbody tr {
        transition: all 0.3s ease !important;
        border-bottom: 1px solid rgba(102, 126, 234, 0.08) !important;
    }
    
    .dataframe tbody tr:hover {
        background: linear-gradient(90deg, rgba(102, 126, 234, 0.08) 0%, rgba(240, 147, 251, 0.08) 100%) !important;
        transform: translateX(3px) !important;
        box-shadow: -3px 0 0 0 #667eea !important;
    }
    
    .dataframe thead th {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #fff !important;
        font-weight: 700 !important;
        padding: 1.2rem 1rem !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
        font-size: 0.85rem !important;
        border: none !important;
    }
    
    .dataframe tbody td {
        padding: 0.9rem 1rem !important;
        color: #1a1a2e !important;
        font-weight: 500 !important;
        border: none !important;
    }
    
    /* Enhanced Alerts */
    .stAlert {
        border-left: 6px solid #667eea;
        border-radius: 16px;
        background: rgba(102, 126, 234, 0.08) !important;
        backdrop-filter: blur(10px);
        padding: 1.2rem;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.1);
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        border-radius: 10px;
        height: 12px;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .block-container > div {
        animation: fadeIn 0.6s ease-out;
    }
    
    /* Input Fields Enhancement */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        border-radius: 12px !important;
        border: 2px solid rgba(102, 126, 234, 0.2) !important;
        transition: all 0.3s !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus {
        border-color: #667eea !important;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
    }
    
    /* Hover Effects for Cards */
    .element-container:has(.metric-card) {
        transition: all 0.3s;
    }
</style>
""", unsafe_allow_html=True)

# --- Constants ---
CSV_FILE = 'customers.csv'
MODEL_FILE = 'Code\\optimized_rf_churn_model.pkl'
MODEL_FEATURES = ['Age', 'Gender', 'Tenure', 'Usage Frequency', 'Support Calls', 'Payment Delay', 'Subscription Type', 'Contract Length', 'Total Spend', 'Last Interaction']
ALL_COLUMNS = ['CustomerID', 'Name', 'Age', 'Gender', 'Tenure', 'Usage Frequency', 'Support Calls', 'Payment Delay', 'Subscription Type', 'Contract Length', 'Total Spend', 'Last Interaction', 'Churn_Probability']
GENDER_OPTIONS = ['Male', 'Female']
SUBSCRIPTION_OPTIONS = ['Basic', 'Standard', 'Premium']
CONTRACT_OPTIONS = ['Monthly', 'Annual', 'Quarterly']
RISK_CATEGORIES = ["Low Risk", "Medium Risk", "High Risk", "Unknown"]

# --- Model Loading ---
@st.cache_resource
def load_model(model_path):
    if not os.path.exists(model_path):
        st.error(f"⚠️ Model file '{model_path}' not found. Please ensure the path is correct.")
        st.stop()
    try:
        model = joblib.load(model_path)
        return model
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None

model = load_model(MODEL_FILE)

# --- Data Handling Functions ---
def load_data(filepath):
    if os.path.exists(filepath):
        try:
            df = pd.read_csv(filepath)
            if df.empty:
                return pd.DataFrame(columns=ALL_COLUMNS)
            
            if 'Churn_Probability' in df.columns:
                df['Churn_Probability'] = pd.to_numeric(df['Churn_Probability'], errors='coerce').fillna(0.0)
            else:
                df['Churn_Probability'] = 0.0

            for col in ALL_COLUMNS:
                if col not in df.columns:
                    if col == 'Churn_Probability':
                        df[col] = 0.0
                    elif col in ['Age', 'Tenure', 'Usage Frequency', 'Support Calls', 'Payment Delay', 'Last Interaction']:
                        df[col] = 0
                    elif col == 'Total Spend':
                        df[col] = 0.0
                    else:
                        df[col] = ""
            
            num_cols_to_convert = ['Age', 'Tenure', 'Usage Frequency', 'Support Calls', 'Payment Delay', 'Last Interaction']
            for col in num_cols_to_convert:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)
            
            if 'Total Spend' in df.columns:
                df['Total Spend'] = pd.to_numeric(df['Total Spend'], errors='coerce').fillna(0.0).astype(float)
            
            return df[ALL_COLUMNS]

        except pd.errors.EmptyDataError:
            return pd.DataFrame(columns=ALL_COLUMNS)
        except Exception as e:
            st.error(f"Error loading data: {e}")
            return pd.DataFrame(columns=ALL_COLUMNS)
    else:
        try:
            pd.DataFrame(columns=ALL_COLUMNS).to_csv(filepath, index=False)
            st.info(f"📁 Created empty data file: {filepath}")
        except Exception as e:
            st.error(f"Could not create data file: {e}")
        return pd.DataFrame(columns=ALL_COLUMNS)

def save_data(df, filepath):
    try:
        df[ALL_COLUMNS].to_csv(filepath, index=False)
    except Exception as e:
        st.error(f"Error saving data: {e}")

# --- Helper Functions ---
def get_prediction(data_df):
    if model is None:
        st.error("Model not loaded, cannot predict.")
        return 0.0
    try:
        data_for_model = data_df[MODEL_FEATURES].copy()
        categorical_features = ['Gender', 'Subscription Type', 'Contract Length']
        numerical_features = [col for col in MODEL_FEATURES if col not in categorical_features]
        
        for col in numerical_features:
            data_for_model[col] = pd.to_numeric(data_for_model[col], errors='coerce').fillna(0)
        
        for col in categorical_features:
            data_for_model[col] = data_for_model[col].astype(str).replace(['None', 'nan', '', 'NaN'], np.nan)
            if col == 'Gender':
                data_for_model[col] = data_for_model[col].fillna(GENDER_OPTIONS[0])
            if col == 'Subscription Type':
                data_for_model[col] = data_for_model[col].fillna(SUBSCRIPTION_OPTIONS[0])
            if col == 'Contract Length':
                data_for_model[col] = data_for_model[col].fillna(CONTRACT_OPTIONS[0])
        
        prob = model.predict_proba(data_for_model)
        return prob[0][1]
    except Exception as e:
        st.error(f"Prediction Error: {e}")
        return 0.0

def display_churn_prediction(prob):
    try:
        prob_float = float(prob)
        prob_float = np.clip(prob_float, 0.0, 1.0)
    except (ValueError, TypeError):
        prob_float = 0.0

    if prob_float > 0.7:
        risk_level = "High Risk"
        risk_class = "high-risk"
        icon = "🔴"
    elif prob_float >= 0.4:
        risk_level = "Medium Risk"
        risk_class = "medium-risk"
        icon = "🟡"
    else:
        risk_level = "Low Risk"
        risk_class = "low-risk"
        icon = "🟢"

    st.markdown(f"""
    <div class="risk-card {risk_class}">
        <h3 style="color: white; margin: 0 0 1rem 0; text-align: center; border-bottom: none; font-size: 1.8rem;">
            {icon} {risk_level}
        </h3>
        <div style="font-size: 4rem; font-weight: 800; margin: 1.5rem 0; text-align: center; line-height: 1;">
            {prob_float*100:.1f}%
        </div>
        <p style="margin: 0; opacity: 0.95; text-align: center; font-size: 1.1rem; text-transform: uppercase; letter-spacing: 2px;">
            Churn Probability
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.progress(prob_float)

def set_plotly_theme(fig):
    fig.update_layout(
        font=dict(family='Poppins', color='#1a1a2e', size=13),
        title_font=dict(size=20, family='Poppins', color='#1a1a2e'),
        paper_bgcolor='rgba(255,255,255,0.8)',
        plot_bgcolor='rgba(255,255,255,0.5)',
        xaxis=dict(
            showgrid=True,
            gridcolor='rgba(102, 126, 234, 0.1)',
            title_font=dict(color='#1a1a2e')
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor='rgba(102, 126, 234, 0.1)',
            title_font=dict(color='#1a1a2e')
        ),
        legend=dict(
            bgcolor='rgba(255,255,255,0.8)',
            bordercolor='rgba(102, 126, 234, 0.2)',
            borderwidth=1
        )
    )
    return fig

def get_risk_category(prob):
    try:
        p = float(prob)
        if p > 0.7:
            return "High Risk"
        if p >= 0.4:
            return "Medium Risk"
        return "Low Risk"
    except (ValueError, TypeError):
        return "Unknown"

# --- Sidebar Navigation ---
with st.sidebar:
    st.markdown("""
    <div style="background: rgba(26, 26, 46, 0.9); border-radius: 24px; padding: 2rem 1rem; margin: 1rem 1rem 2rem 1rem; box-shadow: 0 8px 32px rgba(0,0,0,0.2);">
        <div style="text-align:center; font-size: 2.6rem; font-weight: 800; background: linear-gradient(135deg, #fff 0%, #f093fb 100%); -webkit-background-clip: text; background-clip: text; color: transparent; letter-spacing: 1px;">
            Churn Prediction
        </div>
        <div style="text-align:center; font-size: 0.9rem; color: rgba(255,255,255,0.7); margin-top: 0.5rem; letter-spacing: 3px;">
            RANDOM FOREST
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    selected = option_menu(
        menu_title="Navigation",
        options=["Home", "New Customer", "Dashboard", "Update Customer"],
        icons=["house-heart-fill", "person-plus-fill", "graph-up-arrow", "pencil-square"],
        menu_icon="grid-3x3-gap-fill",
        default_index=0,
        styles={
            "container": {
                "padding": "8px 0px",
                "background": "rgba(26, 26, 46, 0.6)",
                "border-radius": "20px",
                "backdrop-filter": "blur(10px)"
            },
            "icon": {
                "color": "#f093fb",
                "font-size": "20px"
            },
            "nav-link": {
                "font-size": "16px",
                "font-weight": "600",
                "margin": "4px 8px",
                "color": "#fff",
                "background-color": "transparent",
                "border-radius": "12px",
                "transition": "all 0.3s"
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, rgba(255,255,255,0.2) 0%, rgba(240,147,251,0.3) 100%)",
                "color": "#fff",
                "font-weight": "700",
                "border-left": "4px solid #f093fb",
                "box-shadow": "0 4px 12px rgba(240,147,251,0.3)"
            }
        }
    )
    
    st.markdown("<hr style='margin: 2rem 0; border: none; height: 1px; background: rgba(255,255,255,0.2);'>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: rgba(255,255,255,0.8); font-size: 0.95rem; font-weight: 600;'>IIT Jodhpur</p>", unsafe_allow_html=True)

# Load data
df_customers = load_data(CSV_FILE)

# --- Home Page ---
if selected == "Home":
    st.markdown("<h1>Customer Churn Prediction</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.4rem; color: #667eea; font-weight: 600; margin-bottom: 2rem;'>ML-Powered Intelligence for Customer Retention</p>", unsafe_allow_html=True)
    
    st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    total_customers = len(df_customers)
    high_risk_count = 0
    medium_risk_count = 0
    low_risk_count = 0
    
    if 'Churn_Probability' in df_customers.columns and not df_customers.empty:
        high_risk_count = (df_customers['Churn_Probability'] > 0.7).sum()
        medium_risk_count = ((df_customers['Churn_Probability'] >= 0.4) & (df_customers['Churn_Probability'] <= 0.7)).sum()
        low_risk_count = (df_customers['Churn_Probability'] < 0.4).sum()
    
    with col1:
        st.markdown(f"""
        <div class="metric-card primary">
            <div class="metric-value">{total_customers}</div>
            <div class="metric-label">Total Customers</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card danger">
            <div class="metric-value">{high_risk_count}</div>
            <div class="metric-label">High Risk</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card info">
            <div class="metric-value">{medium_risk_count}</div>
            <div class="metric-label">Medium Risk</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card success">
            <div class="metric-value">{low_risk_count}</div>
            <div class="metric-label">Low Risk</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
    
    # Features Section
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("""
        ### Core Features
        
        - **Smart AI Predictions** - Advanced machine learning for accurate churn detection
        - **Interactive Dashboard** - Real-time analytics with stunning visualizations
        - **Instant Updates** - Live data editing and re-prediction capabilities
        - **Premium Design** - Modern glassmorphism UI with smooth animations
        """)
    
    with col_b:
        st.markdown("""
        ### Key Benefits
        
        - **Reduce Churn** - Identify at-risk customers before they leave
        - **Increase Revenue** - Target retention efforts effectively
        - **Deep Insights** - Understand customer behavior patterns
        - **Easy to Use** - Intuitive interface for all team members
        """)
    
    st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
    
    # Model Status
    if model:
        st.success("✅ **AI Model Status:** Active and Ready")
    else:
        st.error("❌ **AI Model Status:** Offline - Please check model file")
    
    # Quick Stats
    if not df_customers.empty and 'Churn_Probability' in df_customers.columns:
        avg_churn = df_customers['Churn_Probability'].mean() * 100
        st.info(f"📊 **Average Churn Probability:** {avg_churn:.1f}%")

# --- New Customer Prediction Page ---
elif selected == "New Customer":
    st.markdown("<h1>Add New Customer</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2rem; color: #667eea; margin-bottom: 2rem;'>Enter customer details to predict churn risk</p>", unsafe_allow_html=True)
    
    with st.form("new_customer_form"):
        st.markdown("### 👤 Personal Information")
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Full Name*", placeholder="e.g., John Doe")
        with col2:
            age = st.number_input("Age*", min_value=18, max_value=120, value=30, step=1)
        
        gender = st.selectbox("Gender*", GENDER_OPTIONS)
        
        st.markdown("### 📋 Subscription Details")
        col3, col4 = st.columns(2)
        with col3:
            subscription_type = st.selectbox("Subscription Type*", SUBSCRIPTION_OPTIONS, index=1)
        with col4:
            contract_length = st.selectbox("Contract Length*", CONTRACT_OPTIONS, index=1)
        
        tenure = st.number_input("Tenure (months)*", min_value=0, value=12, step=1, help="How long the customer has been with us")
        
        st.markdown("### 📈 Usage & Engagement")
        col5, col6 = st.columns(2)
        with col5:
            usage_frequency = st.number_input("Usage Frequency (days/month)*", min_value=0, max_value=31, value=15, step=1)
        with col6:
            support_calls = st.number_input("Support Calls*", min_value=0, value=1, step=1)
        
        last_interaction = st.number_input("Last Interaction (days ago)*", min_value=0, value=10, step=1)
        
        st.markdown("### 💳 Financial Information")
        col7, col8 = st.columns(2)
        with col7:
            payment_delay = st.number_input("Payment Delay (days)*", min_value=0, value=3, step=1)
        with col8:
            total_spend = st.number_input("Total Spend ($)*", min_value=0.0, value=100.0, step=10.0, format="%.2f")
        
        st.markdown("<hr style='margin: 1.5rem 0;'>", unsafe_allow_html=True)
        submitted = st.form_submit_button("🔮 Predict Churn & Save Customer", use_container_width=True)
    
    if submitted:
        if not name:
            st.error("⚠️ Please enter the customer's name.")
        elif model is None:
            st.error("❌ Model not loaded. Cannot predict.")
        else:
            new_data_model = {
                'Age': age,
                'Gender': gender,
                'Tenure': tenure,
                'Usage Frequency': usage_frequency,
                'Support Calls': support_calls,
                'Payment Delay': payment_delay,
                'Subscription Type': subscription_type,
                'Contract Length': contract_length,
                'Total Spend': total_spend,
                'Last Interaction': last_interaction
            }
            
            new_df_single_row = pd.DataFrame([new_data_model], columns=MODEL_FEATURES)
            prob = get_prediction(new_df_single_row)
            
            st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
            st.markdown("### 🎯 Prediction Result")
            display_churn_prediction(prob)
            
            try:
                customer_id = str(uuid.uuid4())[:8].upper()
                new_record = {
                    'CustomerID': customer_id,
                    'Name': name,
                    **new_data_model,
                    'Churn_Probability': prob
                }
                new_record_df = pd.DataFrame([new_record], columns=ALL_COLUMNS)
                df_customers = pd.concat([df_customers, new_record_df], ignore_index=True)
                save_data(df_customers, CSV_FILE)
                st.success(f"✅ Customer **{name}** (ID: `{customer_id}`) added successfully!")
            except Exception as e:
                st.error(f"❌ Failed to save customer data: {e}")

# --- Dashboard Page ---
elif selected == "Dashboard":
    st.markdown("<h1>Interactive Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2rem; color: #667eea; margin-bottom: 2rem;'>Comprehensive analytics and customer insights</p>", unsafe_allow_html=True)
    
    if df_customers.empty:
        st.warning("📭 No customer data found. Add customers first to see analytics.")
        st.stop()
    
    df_customers['Churn Risk'] = df_customers['Churn_Probability'].apply(get_risk_category)
    
    # Filters
    st.sidebar.header("🔍 Filters")
    with st.sidebar.expander("Apply Filters", expanded=True):
        min_age, max_age = int(df_customers['Age'].min()), int(df_customers['Age'].max())
        min_tenure, max_tenure = int(df_customers['Tenure'].min()), int(df_customers['Tenure'].max())
        min_spend, max_spend = float(df_customers['Total Spend'].min()), float(df_customers['Total Spend'].max())
        
        f_risk = st.multiselect("Risk Level", options=RISK_CATEGORIES, default=RISK_CATEGORIES)
        f_gender = st.multiselect("Gender", options=GENDER_OPTIONS, default=GENDER_OPTIONS)
        f_subs = st.multiselect("Subscription", options=SUBSCRIPTION_OPTIONS, default=SUBSCRIPTION_OPTIONS)
        f_contract = st.multiselect("Contract", options=CONTRACT_OPTIONS, default=CONTRACT_OPTIONS)
        f_age = st.slider("Age Range", min_age, max_age, (min_age, max_age))
        f_tenure = st.slider("Tenure Range", min_tenure, max_tenure, (min_tenure, max_tenure))
        f_spend = st.slider("Spend Range", min_spend, max_spend, (min_spend, max_spend))
        
        if st.button("🔄 Reset All Filters", use_container_width=True):
            st.rerun()
    
    # Apply filters
    filtered_df = df_customers[
        (df_customers['Churn Risk'].isin(f_risk)) &
        (df_customers['Gender'].isin(f_gender)) &
        (df_customers['Subscription Type'].isin(f_subs)) &
        (df_customers['Contract Length'].isin(f_contract)) &
        (df_customers['Age'] >= f_age[0]) &
        (df_customers['Age'] <= f_age[1]) &
        (df_customers['Tenure'] >= f_tenure[0]) &
        (df_customers['Tenure'] <= f_tenure[1]) &
        (df_customers['Total Spend'] >= f_spend[0]) &
        (df_customers['Total Spend'] <= f_spend[1])
    ]
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["📊 Overview", "📋 Customer Data", "📈 Analytics"])
    
    with tab1:
        st.subheader("Filtered Overview")
        
        filtered_customers = len(filtered_df)
        risk_counts = filtered_df['Churn Risk'].value_counts()
        high = risk_counts.get("High Risk", 0)
        medium = risk_counts.get("Medium Risk", 0)
        low = risk_counts.get("Low Risk", 0)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card primary">
                <div class="metric-value">{filtered_customers}</div>
                <div class="metric-label">Filtered</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card danger">
                <div class="metric-value">{high}</div>
                <div class="metric-label">High Risk</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card info">
                <div class="metric-value">{medium}</div>
                <div class="metric-label">Medium Risk</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card success">
                <div class="metric-value">{low}</div>
                <div class="metric-label">Low Risk</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<hr style='margin: 2rem 0;'>", unsafe_allow_html=True)
        
        if not filtered_df.empty:
            col_chart1, col_chart2 = st.columns(2)
            
            with col_chart1:
                fig_pie = go.Figure(data=[go.Pie(
                    labels=['Low Risk', 'Medium Risk', 'High Risk'],
                    values=[low, medium, high],
                    marker=dict(colors=['#51cf66', '#ffa726', '#ff6b6b']),
                    hole=0.4,
                    textinfo='percent+label',
                    textfont=dict(size=14, family='Poppins', color='white')
                )])
                fig_pie.update_layout(
                    title="Risk Distribution",
                    showlegend=False,
                    height=400
                )
                fig_pie = set_plotly_theme(fig_pie)
                st.plotly_chart(fig_pie, use_container_width=True)
            
            with col_chart2:
                risk_data = pd.DataFrame({
                    'Risk Level': ['Low Risk', 'Medium Risk', 'High Risk'],
                    'Count': [low, medium, high]
                })
                fig_bar = px.bar(
                    risk_data,
                    x='Risk Level',
                    y='Count',
                    color='Risk Level',
                    color_discrete_map={
                        'Low Risk': '#51cf66',
                        'Medium Risk': '#ffa726',
                        'High Risk': '#ff6b6b'
                    },
                    title="Risk Count Comparison"
                )
                fig_bar = set_plotly_theme(fig_bar)
                fig_bar.update_layout(
                    showlegend=False, 
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
                st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.info("📭 No data matches current filters.")
    
    with tab2:
            st.markdown("### 📋 Customer Records")
            
            col_search, col_sort = st.columns([3, 1])
            with col_search:
                search_query = st.text_input("🔍 Search by Name or ID", placeholder="Type to search...")
            with col_sort:
                sort_option = st.selectbox("Sort by", ["Name", "Churn Risk", "Total Spend", "Tenure"])
            originial_count = len(filtered_df)
            display_df = filtered_df.copy()
            if search_query:
                mask = (
                    display_df['CustomerID'].astype(str).str.contains(search_query, case=False, na=False) |
                    display_df['Name'].astype(str).str.contains(search_query, case=False, na=False)
                )
                display_df = display_df[mask]
            
            # Apply sorting
            if sort_option == "Name":
                display_df = display_df.sort_values('Name')
            elif sort_option == "Churn Risk":
                risk_order = {'High Risk': 3, 'Medium Risk': 2, 'Low Risk': 1, 'Unknown': 0}
                display_df['risk_sort'] = display_df['Churn Risk'].map(risk_order)
                display_df = display_df.sort_values('risk_sort', ascending=False).drop('risk_sort', axis=1)
            elif sort_option == "Total Spend":
                display_df = display_df.sort_values('Total Spend', ascending=False)
            elif sort_option == "Tenure":
                display_df = display_df.sort_values('Tenure', ascending=False)

            filtered_customers = len(filtered_df)
            risk_counts = filtered_df['Churn Risk'].value_counts()
            high = risk_counts.get("High Risk", 0)
            medium = risk_counts.get("Medium Risk", 0)
            low = risk_counts.get("Low Risk", 0)

            # ---- SINGLE STAT CARD: Showing X out of Y ----
            # 1. Add the metric card CSS block for consistent style
            st.markdown("""
                <style>
                .metric-card {{padding: 1.05rem 0.88rem; border-radius: 16px; text-align: center; margin-bottom: 0.6rem; box-shadow:0 8px 24px rgba(99,102,241,0.09);}}
                .primary {{background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);}}
                .metric-value {{font-size:1.9rem;font-weight:800;color:white;margin-bottom:0.36rem;}}
                .metric-label {{font-size:0.92rem; color:rgba(255,255,255,0.95); font-weight:700; letter-spacing:2px; text-transform:uppercase;}}
                </style>
                <div class="metric-card primary">
                    <div class="metric-value">Showing {shown} out of {total}</div>
                    <div class="metric-label">Customers Displayed</div>
                </div>
            """.format(shown=filtered_customers, total=len(df_customers)), unsafe_allow_html=True)        

            if not filtered_df.empty:
                # --------- VIEW MODE TOGGLE ---------
                st.markdown("<hr style='margin: 1.1rem 0;'>", unsafe_allow_html=True)
                view_mode = st.selectbox("Choose View", ["📊 Table View", "🎴 Card View"], label_visibility="collapsed")

                # ----------- CARD VIEW -----------
                if view_mode == "📊 Table View":
                    # Gradient row styling for Churn
                    def style_risk_rows(row):
                        risk = row.get('Churn Risk', '')
                        if risk == 'High Risk':
                            return [
                                'background: linear-gradient(90deg,#fff0f5 0%,#ffdce7 50%,#ffb6c1 100%);'
                                'font-weight: 800;'
                                'color: #c92a2a;'
                                'border-left: 5px solid #fa92a9;'
                            ] * len(row)
                        elif risk == 'Medium Risk':
                            return [
                                'background: linear-gradient(90deg,#fffbe7 0%,#fff7ce 50%,#ffd580 100%);'
                                'font-weight: 800;'
                                'color: #eab308;'
                                'border-left: 5px solid #ffe174;'
                            ] * len(row)
                        elif risk == 'Low Risk':
                            return [
                                'background: linear-gradient(90deg,#f6fff9 0%,#defff3 50%,#cbffe4 100%);'
                                'font-weight: 800;'
                                'color: #10b981;'
                                'border-left: 5px solid #71efc4;'
                            ] * len(row)
                        else:
                            return [
                                'background: linear-gradient(90deg,#f8fafc 0%,#e8eaf6 100%);'
                                'color: #334155;'
                            ] * len(row)

                    # Core styling for the whole dataframe
                    styled_df = display_df.style.apply(style_risk_rows, axis=1) \
                        .set_properties(**{
                            'border-radius': '16px',
                            'font-family': 'Poppins, sans-serif',
                            'font-size': '1.08rem',
                            'box-shadow': '0 10px 38px rgba(102,126,234,0.08)'
                        })

                    styled_df = styled_df.set_table_styles([
                        {'selector': 'th', 'props': [
                            ('background', 'linear-gradient(90deg, #667eea 0%, #f093fb 100%)'),
                            ('color', 'white'),
                            ('font-size', '1.09rem'),
                            ('font-family', 'Poppins, sans-serif'),
                            ('border', 'none'),
                            ('padding', '1rem'),
                            ('letter-spacing', '1.5px'),
                            ('text-transform', 'uppercase')
                        ]},
                        {'selector': 'tr:hover', 'props': [
                            ('background', 'linear-gradient(90deg,#e0e7ff 0%,#fdf2ff 100%)'),
                            ('transform', 'scale(1.01)'),
                            ('box-shadow', '0 2px 10px rgba(102,126,234,0.12)'),
                        ]},
                        {'selector': 'tbody td', 'props': [
                            ('border', 'none'),
                            ('padding', '0.94rem'),
                            ('font-weight', '700')
                        ]},
                        {'selector': 'td', 'props': [('border','none')]}
                    ])

                    # Add global table and corner styling for "card" feel
                    st.markdown("""
                        <style>
                        table {
                            border-radius: 20px !important;
                            overflow: hidden !important;
                            box-shadow: 0 10px 44px rgba(102,126,234,0.11);
                            margin-bottom: 1.8rem !important;
                        }
                        tbody, thead {border-radius: 20px !important;}
                        </style>
                    """, unsafe_allow_html=True)

                    # Write as static (styled) table for maximum style effect
                    st.write(styled_df)

                else:
                    st.markdown("""
                    <style>
                    .premium-card {background: white; border-radius: 15px; padding: 1.1rem; margin-bottom: 1rem; box-shadow: 0 4px 14px rgba(74, 101, 241, 0.07); border-left: 6px solid;}
                    .card-high { border-left-color: #ef4444; }
                    .card-medium { border-left-color: #f59e0b; }
                    .card-low { border-left-color: #10b981; }
                    .card-header {display: flex; justify-content: space-between; align-items: center; margin-bottom:1rem;}
                    .card-title {font-size:1.25rem; font-weight:700; color:#161e2e;}
                    .risk-badge {padding:0.45rem 1.1rem; border-radius:100px; font-size:0.70rem;font-weight:800;letter-spacing:1px;text-transform:uppercase;box-shadow:0 2px 7px rgba(0,0,0,0.07);}
                    .badge-high { background:linear-gradient(135deg, #ef4444 0%, #f43f5e 100%);color:white;}
                    .badge-medium { background:linear-gradient(135deg, #f59e0b 0%, #ffa726 100%);color:white;}
                    .badge-low { background:linear-gradient(135deg, #10b981 0%, #51cf66 100%);color:white;}
                    .card-details {display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:0.7rem;}
                    .detail-item {padding:0.8rem; background:#f8fafc; border-radius:10px;border:1.5px solid #e2e8f0;}
                    .detail-label {font-size:0.7rem;color:#64748b;font-weight:700;text-transform:uppercase;margin-bottom:0.22rem;letter-spacing:1px;}
                    .detail-value {font-size:0.97rem;color:#181f38;font-weight:700;}
                    </style>
                    """, unsafe_allow_html=True)
                    display_limit = min(15, len(display_df))
                    for idx, row in display_df.head(display_limit).iterrows():
                        risk = row.get('Churn Risk', 'Unknown')
                        card_class = 'card-high' if risk == 'High Risk' else 'card-medium' if risk == 'Medium Risk' else 'card-low'
                        badge_class = 'badge-high' if risk == 'High Risk' else 'badge-medium' if risk == 'Medium Risk' else 'badge-low'
                        # Details
                        details_html = ""
                        for col in display_df.columns:
                            value = row[col]
                            if col == 'Churn Risk': continue
                            if col == 'Churn_Probability':
                                value = f"{value:.1%}" if isinstance(value, (int, float)) else value
                            elif col == 'Total Spend':
                                value = f"${value:,.2f}" if isinstance(value, (int, float)) else value
                            elif pd.isna(value): value = "N/A"
                            details_html += f"""<div class='detail-item'><div class='detail-label'>{col}</div><div class='detail-value'>{value}</div></div>"""
                        customer_id = row.get('Customer ID', row.get('CustomerID', f'Customer {idx}'))
                        st.markdown(f"""
                        <div class='premium-card {card_class}'>
                            <div class='card-header'>
                                <div class='card-title'>{customer_id}</div>
                                <div class='risk-badge {badge_class}'>{risk.replace(' ', ' ')}</div>
                            </div>
                            <div class='card-details'>{details_html}</div>
                        </div>
                        """, unsafe_allow_html=True)
                    if len(display_df) > 15:
                        st.info(f"📌 Showing first 15 cards of {len(display_df)} customers. Use filters to narrow down or switch to Table View.")

            else:
                st.markdown("""
                    <div style='text-align: center; padding: 5rem 2rem;
                                background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
                                border-radius: 32px; margin: 2rem 0;
                                border: 3px dashed #cbd5e1;'>
                        <div style='font-size: 6rem; margin-bottom: 1.5rem; opacity: 0.54;'>🔍</div>
                        <div style='font-size: 2rem; color: #334155; font-weight: 800; margin-bottom: 0.75rem;'>
                            No Customers Found
                        </div>
                        <div style='font-size: 1.1rem; color: #64748b; max-width: 500px; margin: 0 auto; line-height: 1.6;'>
                            Try adjusting your filters or search criteria to discover matching customers
                        </div>
                    </div>
                """, unsafe_allow_html=True)



    with tab3:
        st.subheader("📈 Visual Analytics")

        if not filtered_df.empty:
            color_map = {
                'Low Risk': '#51cf66',
                'Medium Risk': '#ffa726',
                'High Risk': '#ff6b6b',
                'Unknown': '#AAAAAA'
            }
            
            # First row of charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("##### Churn Risk by Subscription Type")
                fig1 = px.histogram(
                    filtered_df,
                    title=" ",
                    x='Subscription Type',
                    color='Churn Risk',
                    barmode='group',
                    color_discrete_map=color_map,
                    category_orders={"Churn Risk": RISK_CATEGORIES}
                )
                fig1 = set_plotly_theme(fig1)
                fig1.update_layout(
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                st.markdown("##### Churn Risk by Contract Length")
                fig2 = px.histogram(
                    filtered_df,
                    title=" ",
                    x='Contract Length',
                    color='Churn Risk',
                    barmode='group',
                    color_discrete_map=color_map,
                    category_orders={"Churn Risk": RISK_CATEGORIES}
                )
                fig2 = set_plotly_theme(fig2)
                fig2.update_layout(
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
                st.plotly_chart(fig2, use_container_width=True)
            
            # Second row of charts
            col3, col4 = st.columns(2)
            
            with col3:
                st.markdown("##### Churn vs Tenure (Size ~ Total Spend)")
                fig3 = px.scatter(
                    filtered_df,
                    title=" ",
                    x='Tenure',
                    y='Churn_Probability',
                    color='Churn Risk',
                    size='Total Spend',
                    color_discrete_map=color_map,
                    category_orders={"Churn Risk": RISK_CATEGORIES},
                    hover_data=['Name', 'Total Spend']
                )
                fig3 = set_plotly_theme(fig3)
                fig3.update_layout( 
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
                st.plotly_chart(fig3, use_container_width=True)
            
            with col4:
                st.markdown("##### Churn vs Spend (Size ~ Support Calls)")
                fig4 = px.scatter(
                    filtered_df,
                    title=" ",
                    x='Total Spend',
                    y='Churn_Probability',
                    color='Churn Risk',
                    size='Support Calls',
                    color_discrete_map=color_map,
                    category_orders={"Churn Risk": RISK_CATEGORIES},
                    hover_data=['Name', 'Support Calls']
                )
                fig4 = set_plotly_theme(fig4)
                fig4.update_layout(
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
                st.plotly_chart(fig4, use_container_width=True)
            
            st.markdown("<hr style='margin: 2rem 0;'>", unsafe_allow_html=True)
            
            # Full width charts
            st.markdown("##### Age Distribution by Churn Risk")
            fig5 = px.histogram(
                filtered_df,
                title=" ",
                x='Age',
                color='Churn Risk',
                barmode='overlay',
                nbins=20,
                color_discrete_map=color_map,
                category_orders={"Churn Risk": RISK_CATEGORIES},
                opacity=0.7
            )
            fig5 = set_plotly_theme(fig5)
            fig5.update_layout(
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
            st.plotly_chart(fig5, use_container_width=True)
            
            st.markdown("##### Usage Frequency Distribution")
            fig6 = px.box(
                filtered_df,
                title=" ",
                x='Churn Risk',
                y='Usage Frequency',
                color='Churn Risk',
                color_discrete_map=color_map,
                category_orders={"Churn Risk": RISK_CATEGORIES}
            )
            fig6 = set_plotly_theme(fig6)
            fig6.update_layout(
                    showlegend=False, 
                    height=400,
                    xaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    yaxis=dict(
                        title_font=dict(color='black', size=14),
                        tickfont=dict(color='black', size=12)
                    ),
                    title_font=dict(color='black', size=16)
                )
            st.plotly_chart(fig6, use_container_width=True)
        else:
            st.info("📭 No data matching filters for visualization.")

# --- Update Customer Page ---
elif selected == "Update Customer":
    st.markdown("<h1>Update Customer Profile</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 1.2rem; color: #667eea; margin-bottom: 2rem;'>Modify customer details and recalculate churn risk</p>", unsafe_allow_html=True)
    
    if df_customers.empty:
        st.warning("📭 No customer data available to update. Add customers first.")
        st.stop()
    
    if model is None:
        st.error("❌ Model not loaded. Cannot perform updates.")
        st.stop()
    
    customer_list = ["Select a customer..."]
    customer_dict = {}
    
    for index, row in df_customers.sort_values(by="Name").iterrows():
        cust_id = str(row.get('CustomerID', 'N/A'))
        cust_name = str(row.get('Name', 'Unknown'))
        display_str = f"{cust_name} ({cust_id})"
        customer_list.append(display_str)
        customer_dict[display_str] = cust_id
    
    selected_customer_display = st.selectbox(
        "🔍 Select Customer to Update",
        customer_list,
        key="update_select"
    )
    
    if selected_customer_display != "Select a customer...":
        customer_id = customer_dict.get(selected_customer_display)
        
        if not customer_id or customer_id == 'N/A':
            st.error("❌ Invalid selection.")
            st.stop()
        
        try:
            customer_index = df_customers[df_customers['CustomerID'] == customer_id].index[0]
        except Exception as e:
            st.error(f"❌ Error finding customer: {e}")
            st.stop()
        
        customer_data = df_customers.loc[customer_index].to_dict()
        
        st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
        st.markdown("### 📊 Current Prediction")
        display_churn_prediction(customer_data.get('Churn_Probability', 0.0))
        
        st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
        
        with st.form("update_form"):
            st.markdown("### 📝 Update Information")
            
            col1, col2 = st.columns(2)
            
            def get_idx(opts, val, default=0):
                return opts.index(val) if val in opts else default
            
            with col1:
                st.text_input("Name", value=customer_data.get('Name', ''), disabled=True)
                st.text_input("Gender", value=customer_data.get('Gender', ''), disabled=True)
                st.text_input("Age", value=customer_data.get('Age', 0), disabled=True)
                
                sub_idx = get_idx(SUBSCRIPTION_OPTIONS, customer_data.get('Subscription Type'))
                subscription_type = st.selectbox("Subscription Type", SUBSCRIPTION_OPTIONS, index=sub_idx)
                
                contract_idx = get_idx(CONTRACT_OPTIONS, customer_data.get('Contract Length'))
                contract_length = st.selectbox("Contract Length", CONTRACT_OPTIONS, index=contract_idx)
            
            with col2:
                tenure = st.number_input(
                    "Tenure (months)",
                    min_value=0,
                    value=int(customer_data.get('Tenure', 0)),
                    step=1
                )
                usage_frequency = st.number_input(
                    "Usage Frequency (days/month)",
                    min_value=0,
                    value=int(customer_data.get('Usage Frequency', 0)),
                    step=1
                )
                support_calls = st.number_input(
                    "Support Calls",
                    min_value=0,
                    value=int(customer_data.get('Support Calls', 0)),
                    step=1
                )
                payment_delay = st.number_input(
                    "Payment Delay (days)",
                    min_value=0,
                    value=int(customer_data.get('Payment Delay', 0)),
                    step=1
                )
                total_spend = st.number_input(
                    "Total Spend ($)",
                    min_value=0.0,
                    value=float(customer_data.get('Total Spend', 0.0)),
                    format="%.2f",
                    step=10.0
                )
                last_interaction = st.number_input(
                    "Last Interaction (days ago)",
                    min_value=0,
                    value=int(customer_data.get('Last Interaction', 0)),
                    step=1
                )
            
            update_submitted = st.form_submit_button("🔄 Update & Re-predict", use_container_width=True)
        
        if update_submitted:
            updated_model_data = {
                'Age': customer_data.get('Age', 0),
                'Gender': customer_data.get('Gender', GENDER_OPTIONS[0]),
                'Tenure': tenure,
                'Usage Frequency': usage_frequency,
                'Support Calls': support_calls,
                'Payment Delay': payment_delay,
                'Subscription Type': subscription_type,
                'Contract Length': contract_length,
                'Total Spend': total_spend,
                'Last Interaction': last_interaction
            }
            
            updated_df_row = pd.DataFrame([updated_model_data], columns=MODEL_FEATURES)
            new_prob = get_prediction(updated_df_row)
            old_prob = customer_data.get('Churn_Probability', 0.0)
            prob_change = new_prob - old_prob
            
            st.markdown("<hr style='margin: 2rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
            st.markdown("### 🔄 Updated Prediction")
            
            col_before, col_after = st.columns(2)
            
            with col_before:
                st.markdown("**Before Update**")
                display_churn_prediction(old_prob)
            
            with col_after:
                st.markdown("**After Update**")
                display_churn_prediction(new_prob)
            
            if abs(prob_change) > 0.001:
                change_color = "#ff6b6b" if prob_change > 0 else "#51cf66"
                change_symbol = "↑" if prob_change > 0 else "↓"
                change_text = "Increased" if prob_change > 0 else "Decreased"
                
                st.markdown(f"""
                <div style='text-align: center; padding: 1.5rem; background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(240, 147, 251, 0.1) 100%); border-radius: 16px; margin-top: 1.5rem; border: 2px solid {change_color}40;'>
                    <p style='margin: 0; font-size: 1.1rem; color: #1a1a2e; font-weight: 600;'>
                        Churn Probability {change_text}
                    </p>
                    <p style='margin: 0.5rem 0 0 0; font-size: 2rem; color: {change_color}; font-weight: 800;'>
                        {change_symbol} {abs(prob_change)*100:.1f}%
                    </p>
                </div>
                """, unsafe_allow_html=True)
            
            try:
                update_fields = [
                    'Tenure', 'Usage Frequency', 'Support Calls', 'Payment Delay',
                    'Subscription Type', 'Contract Length', 'Total Spend',
                    'Last Interaction', 'Churn_Probability'
                ]
                update_values = [
                    tenure, usage_frequency, support_calls, payment_delay,
                    subscription_type, contract_length, total_spend,
                    last_interaction, new_prob
                ]
                
                for field, value in zip(update_fields, update_values):
                    df_customers.loc[customer_index, field] = value
                
                save_data(df_customers, CSV_FILE)
                st.success(f"✅ Customer **{customer_data.get('Name', 'N/A')}** updated successfully!")
            except Exception as e:
                st.error(f"❌ Failed to update data: {e}")
    else:
        st.info("👆 Select a customer from the dropdown to begin editing.")

# --- Footer ---
st.markdown("<hr style='margin: 3rem 0; border: none; height: 2px; background: linear-gradient(90deg, transparent, #667eea, transparent);'>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align: center; padding: 2rem 1rem; background: linear-gradient(135deg, rgba(102, 126, 234, 0.08) 0%, rgba(240, 147, 251, 0.08) 100%); border-radius: 20px; margin-top: 2rem; backdrop-filter: blur(10px);'>
    <p style='margin: 0; font-size: 1.2rem; color: #667eea; font-weight: 700;'>
        Churn Prediction  | Random Forest 
    </p>
    <p style='margin: 0.5rem 0 0 0; font-size: 0.95rem; color: #999; font-weight: 500;'>
        © 2025 
    </p>
</div>
""", unsafe_allow_html=True)