import streamlit as st
import pandas as pd
from pathlib import Path
from PIL import Image

st.set_page_config(
    page_title="DR Clinical Decision Support Dashboard",
    layout="wide"
)

CSV_PATH = "dr_clinical_notes.csv"
IMAGE_DIR = Path("archive") / "OCTID" / "DR"

# ---------- Load Data ----------
@st.cache_data
def load_data():
    return pd.read_csv(CSV_PATH)

df = load_data()

# ---------- Score Logic ----------
def score_0_to_10(risk_score):
    return round(float(risk_score) / 10, 1)

def score_category(score):
    if score <= 2:
        return "No DR / Low Risk"
    elif score <= 5:
        return "Suspected DR"
    elif score <= 8:
        return "Further Investigation Needed"
    else:
        return "Confirmed / Urgent Retina Referral"

def explanation(row, score, category):
    return f"""
Patient {row['Patient_ID']} is a {row['Age']}-year-old {row['Gender']}.

Diagnosis: {row['Diagnosis']}
DR Risk Score: {score}/10
Clinical Category: {category}

Main OCT findings:
{row['OCT_Findings']}

Clinical recommendation:
{row['Plan']}

This is a clinical decision-support prototype, not a final diagnosis.
"""

# ---------- Sidebar ----------
st.sidebar.title("Patient Selection")

patient_id = st.sidebar.selectbox(
    "Select Patient",
    df["Patient_ID"].tolist()
)

row = df[df["Patient_ID"] == patient_id].iloc[0]

score = score_0_to_10(row["Risk_Score"])
category = score_category(score)

# ---------- Main Title ----------
st.title("Diabetic Retinopathy Clinical Decision Support Dashboard")

st.markdown("Real OCT Images + Clinical Notes + Risk Scoring + Automated Clinical Explanation")

# ---------- Metrics ----------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Patient ID", row["Patient_ID"])
    st.metric("Age", row["Age"])

with col2:
    st.metric("Doctor", row["Doctor_Name"])
    st.metric("Gender", row["Gender"])

with col3:
    st.metric("Diagnosis", row["Diagnosis"])
    st.metric("HbA1c", row["HbA1c"])

with col4:
    st.metric("DR Score", f"{score}/10")
    st.metric("Category", category)

st.divider()

# ---------- Image and Clinical Note ----------
left, right = st.columns([1, 1])

with left:
    st.subheader("OCT Image")

    image_files = sorted([
        f for f in IMAGE_DIR.iterdir()
        if f.is_file() and f.suffix.lower() in [".jpg", ".jpeg", ".png"]
    ])

    patient_index = df.index[df["Patient_ID"] == patient_id][0]

    if len(image_files) > 0:
        image_path = image_files[patient_index % len(image_files)]
        image = Image.open(image_path)
        st.image(image, caption=image_path.name, use_container_width=True)
    else:
        st.warning(f"No DR image found in: {IMAGE_DIR}")

with right:
    st.subheader("Clinical Note")

    st.text_area(
        "Full clinical note",
        row["Clinical_Note"],
        height=400
    )

st.divider()

# ---------- Findings ----------
st.subheader("Clinical Findings")

st.write("**Fundus Findings:**")
st.write(row["Fundus_Findings"])

st.write("**OCT Findings:**")
st.write(row["OCT_Findings"])

st.write("**Plan:**")
st.write(row["Plan"])

st.divider()

# ---------- AI Explanation ----------
st.subheader("AI Clinical Explanation")

st.info(explanation(row, score, category))

# ---------- Doctor Query ----------
st.subheader("Doctor Query")

query = st.text_input("Ask a question about this patient")

if query:
    st.write("**AI Response:**")
    st.write(
        f"""
Based on the available clinical note, OCT findings, and structured patient data, 
this patient is classified as **{row['Diagnosis']}**.

The DR risk score is **{score}/10**, which falls under:

**{category}**

The key supporting OCT finding is:

{row['OCT_Findings']}

Recommended next step:

{row['Plan']}
"""
    )
    
 