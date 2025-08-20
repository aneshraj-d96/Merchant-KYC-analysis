# app.py
import streamlit as st
import joblib
import pandas as pd

model = joblib.load('C:\\Users\\Dhusyath\\Downloads\\PROJECTS_DA\\PROJECTS_DA\\merchant kyc\\kyc_review_model.pkl')

st.title("Merchant KYC Intelligence Suite")
st.subheader("Predict Review Status")

# Inputs
compliance_score = st.slider("Compliance Score", 0, 100, 50)
address_valid = st.selectbox("Address Proof Valid", [True, False])
onboarding_month = st.slider("Onboarding Month", 1, 12, 6)
address_type = st.selectbox("Address Proof Type", ["Aadhaar", "Passport", "Voter ID"])
kyc_status = st.selectbox("KYC Status", ["Verified", "Flagged", "Pending"])
risk_level = st.selectbox("Risk Level", ["Low", "Medium", "High"])

# Prepare input
input_dict = {
    "compliance_score": compliance_score,
    "address_proof_valid": address_valid,
    "onboarding_month": onboarding_month,
    f"address_proof_type_{address_type}": 1,
    f"kyc_status_{kyc_status}": 1,
    f"risk_level_{risk_level}": 1
}

# Fill missing columns
model_features = model.feature_names_in_
input_df = pd.DataFrame([{col: input_dict.get(col, 0) for col in model_features}])

# Predict
if st.button("Predict Review Status"):
    prediction = model.predict(input_df)[0]
    st.success(f"📌 Predicted Review Status: {prediction}")
