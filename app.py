import streamlit as st
from PIL import Image
from transformers import pipeline

st.set_page_config(layout="wide")

st.title("JINSAFE AI SAFETY OBSERVATION SYSTEM")

captioner = pipeline(
    "image-to-text",
    model="Salesforce/blip-image-captioning-base"
)

def analyze_caption(caption):

    text = caption.lower()

    if "helmet" in text or "worker" in text:

        return {
            "Observation":
            "Worker without proper PPE",

            "Risk":
            "Moderate",

            "Type":
            "Unsafe Act",

            "Category":
            "PPE",

            "Subcategory":
            "Helmet/PPE Violation",

            "Location":
            "Work Area",

            "Action":
            "Provide proper PPE immediately",

            "Department":
            "Safety"
        }

    elif "dust" in text or "floor" in text:

        return {
            "Observation":
            "Dust accumulation on floor",

            "Risk":
            "High",

            "Type":
            "Unsafe Condition",

            "Category":
            "Housekeeping",

            "Subcategory":
            "Dust Accumulation",

            "Location":
            "Walkway",

            "Action":
            "Clean area immediately",

            "Department":
            "Mechanical"
        }

    elif "machine" in text or "conveyor" in text:

        return {
            "Observation":
            "Machine safety issue detected",

            "Risk":
            "High",

            "Type":
            "Unsafe Condition",

            "Category":
            "Machine Safety",

            "Subcategory":
            "Guard Removed",

            "Location":
            "Conveyor Area",

            "Action":
            "Install safety guard",

            "Department":
            "Mechanical"
        }

    else:

        return {
            "Observation":
            caption,

            "Risk":
            "Low",

            "Type":
            "Unsafe Condition",

            "Category":
            "General Safety",

            "Subcategory":
            "General Observation",

            "Location":
            "Plant",

            "Action":
            "Take corrective action",

            "Department":
            "Operation"
        }

uploaded_file = st.file_uploader(
    "Upload Workplace Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(
        image,
        use_container_width=True
    )

    with st.spinner("AI analyzing image..."):

        result = captioner(image)

        caption = result[0]["generated_text"]

        data = analyze_caption(caption)

    st.success("AI Analysis Complete")

    st.subheader("AI Generated Safety Observation")

    st.text_input(
        "Observation Detail",
        data["Observation"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.text_input(
            "Risk Potential",
            data["Risk"]
        )

    with col2:
        st.text_input(
            "Observation Type",
            data["Type"]
        )

    with col3:
        st.text_input(
            "Category",
            data["Category"]
        )

    col4, col5 = st.columns(2)

    with col4:
        st.text_input(
            "Subcategory",
            data["Subcategory"]
        )

    with col5:
        st.text_input(
            "Exact Location",
            data["Location"]
        )

    st.text_area(
        "Corrective Action",
        data["Action"]
    )

    st.text_input(
        "Assigned Department",
        data["Department"]
    )
