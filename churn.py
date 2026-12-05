
import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("churn_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# Custom CSS Styling
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0F172A, #312E81, #4C1D95);
    color: white;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

/* Headings */
h1, h2, h3 {
    color: #C4B5FD !important;
    font-weight: 800 !important;
}

/* Section cards */
.section-card {
    background: linear-gradient(135deg, #312E81, #5B21B6);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #8B5CF6;
    margin: 15px 0;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

.section-heading {
    color: white;
    font-size: 22px;
    font-weight: bold;
}

.section-description {
    color: #DDD6FE;
    font-size: 14px;
}


/* Glossy Input Fields */
.stTextInput input,
.stNumberInput input {
    background: linear-gradient(135deg, #FFFFFF, #EDE9FE) !important;
    color: #312E81 !important;
    border: 2px solid #A78BFA !important;
    border-radius: 12px !important;
    box-shadow: 0 3px 10px rgba(167, 139, 250, 0.25);
    font-weight: 600 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background: linear-gradient(135deg, #FFFFFF, #EDE9FE) !important;
    border: 2px solid #A78BFA !important;
    border-radius: 12px !important;
    box-shadow: 0 3px 10px rgba(167, 139, 250, 0.25);
}

/* Input focus glow */
.stTextInput input:focus,
.stNumberInput input:focus,
.stSelectbox div[data-baseweb="select"]:focus-within {
    border-color: #C084FC !important;
    box-shadow: 0 0 0 3px rgba(192, 132, 252, 0.35);
}

/* Dropdown text */
.stSelectbox div[data-baseweb="select"] * {
    color: #312E81 !important;
}


/* Buttons */
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #6366F1, #A855F7);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
    min-height: 50px;
}

.stFormSubmitButton > button:hover {
    background: linear-gradient(90deg, #818CF8, #C084FC);
    transform: translateY(-2px);
}

/* Prediction cards */
div[data-testid="stMetric"] {
    background: #312E81;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #8B5CF6;
}

div[data-testid="stMetricValue"] {
    color: #C4B5FD !important;
}

/* Progress bar */
div[data-testid="stProgress"] > div > div {
    background-color: #A855F7;
}

/* Dividers */
hr {
    border-color: #8B5CF6;
}

.footer {
    text-align: center;
    color: #DDD6FE;
    margin-top: 30px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)





# Application header
st.title("📊 Customer Churn Prediction")

st.markdown("""
Predict customer behaviour using machine learning.

Enter the customer's information below to estimate
the likelihood of them leaving the telecommunications company.
""")

st.divider()


# Customer information form
with st.form("customer_form"):


    # 1. PERSONAL INFORMATION


    st.markdown("""
    <div class="section-card">
        <div class="section-heading">
            👤 Personal Information
        </div>
        <div class="section-description">
            Provide the customer's demographic and personal details.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        gender = st.selectbox(
            "Gender",
            ["Female", "Male"]
        )

        senior_citizen = st.selectbox(
            "Senior Citizen",
            [0, 1],
            format_func=lambda x: "Yes" if x == 1 else "No"
        )

        partner = st.selectbox(
            "Has Partner?",
            ["Yes", "No"]
        )

    with col2:
        dependents = st.selectbox(
            "Has Dependents?",
            ["Yes", "No"]
        )

        tenure = st.number_input(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12
        )


    st.divider()


   
    # 2. SUBSCRIPTION INFORMATION

    st.markdown("""
    <div class="section-card">
        <div class="section-heading">
            📡 Subscription Information
        </div>
        <div class="section-description">
            Provide details about the customer's subscribed services.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        phone_service = st.selectbox(
            "Phone Service",
            ["Yes", "No"]
        )

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["Yes", "No", "No phone service"]
        )

        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

    with col4:
        device_protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )


    st.divider()


   
    # 3. BILLING INFORMATION

    st.markdown("""
    <div class="section-card">
        <div class="section-heading">
            💳 Billing Information
        </div>
        <div class="section-description">
            Provide the customer's payment and billing details.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col5, col6 = st.columns(2)

    with col5:
        contract = st.selectbox(
            "Contract Type",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    with col6:
        monthly_charges = st.number_input(
            "Monthly Charges ($)",
            min_value=0.0,
            max_value=200.0,
            value=70.0,
            step=0.5
        )

        total_charges = st.number_input(
            "Total Charges ($)",
            min_value=0.0,
            value=840.0,
            step=1.0
        )


    st.divider()

    # Submit button
    submitted = st.form_submit_button(
        "🔍 Predict Customer Churn"
    )


# 4. PREDICTION RESULTS

if submitted:

    # Create DataFrame with training feature names
    input_data = pd.DataFrame({
        "gender": [gender],
        "SeniorCitizen": [senior_citizen],
        "Partner": [partner],
        "Dependents": [dependents],
        "tenure": [tenure],
        "PhoneService": [phone_service],
        "MultipleLines": [multiple_lines],
        "InternetService": [internet_service],
        "OnlineSecurity": [online_security],
        "OnlineBackup": [online_backup],
        "DeviceProtection": [device_protection],
        "TechSupport": [tech_support],
        "StreamingTV": [streaming_tv],
        "StreamingMovies": [streaming_movies],
        "Contract": [contract],
        "PaperlessBilling": [paperless_billing],
        "PaymentMethod": [payment_method],
        "MonthlyCharges": [monthly_charges],
        "TotalCharges": [total_charges]
    })

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Calculate churn probability
    probability = model.predict_proba(input_data)[0][1]

    st.divider()

    st.header("📈 Prediction Results")

    if prediction == 1:

        st.error(
            "⚠️ High Risk: This customer is likely to churn."
        )

    else:

        st.success(
            "✅ Low Risk: This customer is likely to stay."
        )

    # Display results
    col7, col8 = st.columns(2)

    with col7:
        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with col8:
        st.metric(
            "Retention Probability",
            f"{(1 - probability) * 100:.2f}%"
        )

    st.write("### Churn Risk Indicator")

    st.progress(float(probability))

    st.caption(
        f"The model estimates a {probability * 100:.2f}% "
        "probability that this customer will leave the company."
    )


# Footer
st.markdown("""
<div class="footer">
    Customer Churn Prediction System |
    Powered by Melitus Okogu
</div>
""", unsafe_allow_html=True)
