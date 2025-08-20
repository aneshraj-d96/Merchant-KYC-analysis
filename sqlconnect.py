import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root_",
    database="projects"
)

cursor = conn.cursor()

# Load CSV
df = pd.read_csv("merchant_compliance.csv")

# Convert onboarding_date to datetime
df['onboarding_date'] = pd.to_datetime(df['onboarding_date'], errors='coerce')

# Create table if not exists
cursor.execute("""
    CREATE TABLE IF NOT EXISTS merchant_compliance (
        merchant_id VARCHAR(50),
        pan_number VARCHAR(20),
        gst_number VARCHAR(20),
        address_proof_type VARCHAR(50),
        address_proof_valid BOOLEAN,
        kyc_status VARCHAR(20),
        compliance_score INT,
        risk_level VARCHAR(20),
        onboarding_date DATE,
        review_status VARCHAR(20)
    )
""")

# Insert data row by row
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO merchant_compliance (
            merchant_id, pan_number, gst_number, address_proof_type,
            address_proof_valid, kyc_status, compliance_score,
            risk_level, onboarding_date, review_status
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        row['merchant_id'],
        row['pan_number'],
        row['gst_number'],
        row['address_proof_type'],
        bool(row['address_proof_valid']),
        row['kyc_status'],
        int(row['compliance_score']),
        row['risk_level'],
        row['onboarding_date'].date() if pd.notnull(row['onboarding_date']) else None,
        row['review_status']
    ))

conn.commit()
print("Merchant compliance data imported successfully!")
