import streamlit as st
import joblib
import pandas as pd
import re
import matplotlib.pyplot as plt
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# --- 1. SETUP & CLEANING MACHINE ---
stop_words = set(stopwords.words('english'))

def advanced_clean_text(text):
    if pd.isna(text): return ""
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    tokens = word_tokenize(text)
    cleaned_tokens = [word for word in tokens if word not in stop_words]
    return " ".join(cleaned_tokens)

model = joblib.load('support_signal_model.joblib')

# --- 2. DASHBOARD UI ---
st.set_page_config(page_title="SupportSignal", layout="wide")
st.title("🎯 SupportSignal Enterprise Dashboard")

# Create Two Tabs!
tab1, tab2 = st.tabs(["🚦 AI Dispatcher", "📊 Live Analytics"])

# --- TAB 1: The AI Dispatcher (Yesterday's work) ---
with tab1:
    st.subheader("Route a New Ticket")
    user_input = st.text_area("Customer Message:", height=150)
    if st.button("Analyze Ticket"):
        if user_input:
            cleaned_input = advanced_clean_text(user_input)
            prediction = model.predict([cleaned_input])
            st.success(f"**Route to Department:** {prediction[0]}")
        else:
            st.warning("Please enter a ticket first.")

# --- TAB 2: Live Analytics (Today's Upgrade) ---
with tab2:
    st.subheader("Today's Ticket Volume")
    
    # 1. Create some fake "live" data for the presentation
    data = {'Department': ['Login', 'Billing', 'Hardware', 'Refunds', 'General'],
            'Ticket_Count': [142, 85, 34, 12, 5]}
    df_chart = pd.DataFrame(data)
    
    # 2. Draw the Bar Chart using Matplotlib
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(df_chart['Department'], df_chart['Ticket_Count'], color='#1f77b4')
    ax.set_ylabel("Number of Tickets")
    ax.set_title("Current Queue by Department")
    
    # 3. Display the chart on the web page!
    st.pyplot(fig)