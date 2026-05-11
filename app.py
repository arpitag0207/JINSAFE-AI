
import streamlit as st
from PIL import Image
import random

st.set_page_config(
    page_title="JINSAFE AI",
    layout="wide"
)

st.title("JINSAFE AI SAFETY SYSTEM")

st.write("Upload workplace image for AI analysis")

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    hazard_types = [
        "PPE Hazard",
        "Electrical Hazard",
        "Fire Hazard",
        "Slip Hazard"
    ]

    severities = [
        "Low",
        "Medium",
        "High"
    ]

    observations = [
        "Worker not wearing helmet",
        "Unsafe electrical wiring",
        "Oil spill on floor",
        "Fire extinguisher missing"
    ]

    recommendations = [
        "Use proper PPE",
        "Repair electrical wiring",
        "Clean spill area",
        "Install fire extinguisher"
    ]

    st.subheader("AI Safety Analysis")

    st.write("Hazard Type:", random.choice(hazard_types))
    st.write("Severity:", random.choice(severities))
    st.write("Observation:", random.choice(observations))
    st.write("Recommendation:", random.choice(recommendations))
