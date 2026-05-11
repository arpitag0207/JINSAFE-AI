import streamlit as st
from PIL import Image
from datetime import date

st.set_page_config(
    page_title="JINSAFE AI",
    layout="wide"
)

st.title("JINSAFE AI SAFETY OBSERVATION SYSTEM")

def analyze_observation(text):

    text = text.lower()

    if "dust" in text or "spill" in text or "walkway" in text:

        return {
            "risk": "High",
            "type": "Unsafe Condition",
            "category": "Housekeeping",
            "subcategory": "Dust Accumulation",
            "location": "Walkway Area",
            "action": "Clean area immediately and ensure safe access",
            "target": "3 Days",
            "department": "Mechanical"
        }

    elif "helmet" in text or "ppe" in text or "gloves" in text:

        return {
            "risk": "Moderate",
            "type": "Unsafe Act",
            "category": "PPE",
            "subcategory": "PPE Violation",
            "location": "Work Area",
            "action": "Provide PPE and safety briefing",
            "target": "1 Day",
            "department": "Safety"
        }

    elif "guard" in text or "pulley" in text:

        return {
            "risk": "High",
            "type": "Unsafe Condition",
            "category": "Machine Safety",
            "subcategory": "Guard Removed",
            "location": "Conveyor Area",
            "action": "Reinstall guard immediately",
            "target": "2 Days",
            "department": "Mechanical"
        }

    else:

        return {
            "risk": "Low",
            "type": "Unsafe Condition",
            "category": "General Safety",
            "subcategory": "Observation",
            "location": "Plant Area",
            "action": "Take corrective action",
            "target": "5 Days",
            "department": "Operation"
        }

st.header("Unit and SO Details")

col1, col2, col3 = st.columns(3)

with col1:
    st.selectbox(
        "Unit",
        ["Angul", "Raigarh"]
    )

with col2:
    st.selectbox(
        "Department",
        [
            "Mechanical",
            "Operation",
            "Electrical",
            "E & I"
        ]
    )

with col3:
    st.selectbox(
        "Section",
        [
            "Mechanical",
            "Operation",
            "Electrical"
        ]
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.text_input(
        "Observer Name",
        "Sushil Pandey"
    )

with col5:
    st.date_input(
        "SO Date",
        date.today()
    )

with col6:
    st.text_input(
        "Duration",
        "60 mins"
    )

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload Workplace Image",
    type=["jpg", "jpeg", "png"]
)

observation_text = st.text_area(
    "Observation Detail",
    placeholder="Example: Walkway blocked due to dust accumulation"
)

if uploaded_file and observation_text:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Workplace Image",
        use_container_width=True
    )

    result = analyze_observation(observation_text)

    st.markdown("---")

    st.header("AI Generated Observation")

    col7, col8, col9 = st.columns(3)

    with col7:
        st.text_input(
            "Risk Potential",
            result["risk"]
        )

    with col8:
        st.text_input(
            "Observation Type",
            result["type"]
        )

    with col9:
        st.text_input(
            "Category",
            result["category"]
        )

    col10, col11, col12 = st.columns(3)

    with col10:
        st.text_input(
            "Subcategory",
            result["subcategory"]
        )

    with col11:
        st.text_input(
            "Exact Location",
            result["location"]
        )

    with col12:
        st.text_input(
            "Assigned Department",
            result["department"]
        )

    st.text_area(
        "Corrective Action",
        result["action"]
    )

    st.text_input(
        "Target Days",
        result["target"]
    )

    st.success("AI Safety Observation Generated Successfully")
