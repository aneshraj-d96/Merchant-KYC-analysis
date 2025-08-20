# 🧾 Merchant KYC Analysis

A compliance analytics solution designed to evaluate merchant onboarding, KYC verification, and risk profiling. This system empowers financial institutions and compliance teams with predictive insights and dashboards for fraud prevention and regulatory adherence.

---

## 🧠 Project Overview

Ensuring KYC compliance is critical for fraud mitigation and regulatory integrity. This project analyzes **100,000+ merchant records** to assess verification status, document validity, and risk levels across onboarding workflows.

**Key Objectives:**
- Clean and preprocess merchant KYC data  
- Engineer features for compliance modeling and dashboarding  
- Build classification models to predict review status and risk  
- Deploy interactive dashboards for compliance monitoring  

---

## 📁 Project Structure

| File Name                        | Description                                                                 |
|----------------------------------|-----------------------------------------------------------------------------|
| `merchant_kyc_100000.csv`        | Raw dataset with merchant KYC records                                      |
| `cleaned_merchant_kyc.csv`       | Preprocessed dataset with feature engineering                              |
| `kyc_review_model.pkl`           | Trained model for predicting review status                                 |
| `merchant_kyc.sql`               | SQL queries for data extraction and filtering                              |
| `sqlconnect.py`                  | Python script for SQL database connection                                  |
| `app.py`                         | Streamlit app for dashboard deployment                                     |
| `merchant_kyc.ipynb`             | Jupyter notebook with EDA, modeling, and insights                          |
| `merchant_kyc_dashboard`         | Interactive dashboard file (Streamlit or Power BI)                         |

---

## 🧹 Data Preprocessing

- Verified PAN and GST formats  
- Encoded categorical features (`address_proof_type`, `kyc_status`, `risk_level`)  
- Converted `onboarding_date` to datetime format  
- Normalized `compliance_score`  
- Removed duplicates and ensured type consistency  

---

## 📈 Exploratory Data Analysis

- Distribution of KYC status across address proof types  
- Compliance score trends by risk level  
- Review status breakdown by document validity  
- Onboarding timeline analysis  
- Correlation matrix of compliance features  

---

## 🤖 Modeling Approach

- **Target Variable**: `review_status`  
- **Algorithms Used**: Logistic Regression, Random Forest, XGBoost  
- **Evaluation Metrics**: Accuracy, Precision, Recall, F1 Score  
- **Feature Importance**: `compliance_score`, `kyc_status`, `address_proof_valid`, `risk_level`  

---

## 📊 Dashboard Overview

Built using **Streamlit**, the dashboard includes:

- 🧾 KYC verification summary  
- 📊 Compliance score distribution  
- 🛡️ Risk level segmentation  
- 📅 Onboarding trends and review status  
- 🔍 Document validity and fraud flags  

> _Add your hosted dashboard screenshot or link here once available._

---

## 🚀 Deployment

- Model serialized with `joblib` as `kyc_review_model.pkl`  
- Dashboard deployed via **Streamlit Cloud**  
- SQL integration for dynamic merchant querying  
- Git LFS used for large file management  

---

## 🧠 Business Impact

- Flags high-risk merchants during onboarding  
- Improves compliance tracking and audit readiness  
- Reduces manual review workload with predictive insights  
- Enhances fraud detection and regulatory reporting  

---

## 🛠️ Tech Stack

- **Python**: Pandas, NumPy, Scikit-learn, Streamlit  
- **SQL**: Data extraction and filtering  
- **Visualization**: Matplotlib, Seaborn, Plotly  
- **Deployment**: Streamlit Cloud, GitHub, Git LFS  

---

## 📌 Future Enhancements

- Integrate real-time document verification APIs  
- Add explainability via SHAP for compliance decisions  
- Enable user-uploaded KYC records for review simulation  
- Expand dashboard to include fraud scoring and alerts  

---

## 👤 Author

**Anesh Raj**  
Data Analyst | Data Scientist | Business Analyst  
Focused on multi-industry impact through predictive modeling and dashboarding.  
📍 Chennai, India
