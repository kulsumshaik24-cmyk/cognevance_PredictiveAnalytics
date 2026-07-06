import streamlit as st
import requests
import pandas as pd
import numpy as np
import plotly.express as px

# Setup page layout
st.set_page_config(page_title="AI Predictive Analytics Dashboard", layout="wide")

st.title("📊 Customer Churn Predictive Analytics Dashboard")
st.markdown("---")

# FastAPI endpoint URL
API_URL = "http://127.0.0.1:8000/predict"

# Create a 2-column layout for the dashboard
col1, col2 = st.columns([1, 2])

with col1:
    st.header("👤 Input Customer Metrics")
    
    # Form fields mapped to the backend schema
    credit_score = st.slider("Credit Score", 300, 850, 600)
    age = st.slider("Age", 18, 100, 40)
    tenure = st.slider("Tenure (Years)", 0, 10, 5)
    balance = st.number_input("Account Balance ($)", min_value=0.0, value=50000.0, step=1000.0)
    num_of_products = st.selectbox("Number of Products Ordered", [1, 2, 3, 4], index=1)
    has_cr_card = st.radio("Has Credit Card?", ["Yes", "No"], horizontal=True)
    is_active_member = st.radio("Is Active Member?", ["Yes", "No"], horizontal=True)
    estimated_salary = st.number_input("Estimated Annual Salary ($)", min_value=0.0, value=75000.0, step=5000.0)

    # Prepare payload data format
    payload = {
        "credit_score": credit_score,
        "age": age,
        "tenure": tenure,
        "balance": balance,
        "num_of_products": num_of_products,
        "has_cr_card": 1 if has_cr_card == "Yes" else 0,
        "is_active_member": 1 if is_active_member == "Yes" else 0,
        "estimated_salary": estimated_salary
    }

    # Prediction Button Trigger
    if st.button("Run AI Prediction", type="primary"):
        try:
            with st.spinner("Analyzing data via FastAPI backend..."):
                response = requests.post(API_URL, json=payload)
                
                if response.status_code == 200:
                    result = response.json()
                    st.session_state['result'] = result
                    st.success("Analysis Complete!")
                else:
                    st.error(f"Error: API returned status code {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to backend. Is FastAPI running on port 8000?")

with col2:
    st.header("📈 Prediction Results & Analytics")
    
    # Render prediction results if they exist in state
    if 'result' in st.session_state:
        res = st.session_state['result']
        
        # Display KPIs
        kpi1, kpi2 = st.columns(2)
        with kpi1:
            if res['risk_status'] == "High Risk":
                st.metric(label="Risk Status", value=res['risk_status'], delta="- Churn Likely", delta_color="inverse")
            else:
                st.metric(label="Risk Status", value=res['risk_status'], delta="+ Safe", delta_color="normal")
                
        with kpi2:
            st.metric(label="Churn Probability", value=f"{res['churn_probability']}%")
            
        # Display simulated cohort/feature importance chart for analytics
        st.subheader("Feature Impact Analytics")
        metrics = ['Credit Score', 'Age', 'Tenure', 'Balance', 'Salary']
        importance = [0.12, 0.45, 0.08, 0.22, 0.13] # Mock feature importances from ML model
        
        fig_df = pd.DataFrame({'Features': metrics, 'Importance': importance})
        fig = px.bar(fig_df, x='Importance', y='Features', orientation='h', 
                     title="Model Feature Weight Distribution (Why Age & Balance matter)",
                     color='Importance', color_continuous_scale='Bluered')
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.info("Adjust customer metrics on the left panel and click 'Run AI Prediction' to render the dashboard visualizations.")