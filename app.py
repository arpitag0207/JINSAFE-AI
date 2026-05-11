import streamlit as st
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

st.set_page_config(
    page_title="JINSAFE AI",
    layout="wide"
)

st.title("JINSAFE AI SAFETY OBSERVATION SYSTEM")

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

def analyze_caption(caption):

    text = caption.lower()

    if (
        "helmet" in text
        or "worker" in text
        or "ppe" in text
        or "gloves" in text
    ):

        return {
            "Observation":
            "Worker not wearing proper PPE",

            "Risk":
            "Moderate",

            "Type":
            "Unsafe Act",

            "Category":
            "PPE Safety",

            "Subcategory":
            "PPE Violation",

            "Location":
            "Work Area",

            "Action":
            "Provide proper PPE immediately",

            "Department":
            "Safety"
        }

    elif (
        "dust" in text
        or "floor" in text
        or "spill" in text
        or "oil" in text
    ):

        return {
            "Observation":
            "Dust or spill accumulation detected",

            "Risk":
            "High",

            "Type":
            "Unsafe Condition",

            "Category":
            "Housekeeping",

            "Subcategory":
            "Dust/Spillage",

            "Location":
            "Walkway Area",

            "Action":
            "Clean area immediately and place warning sign",

            "Department":
            "Mechanical"
        }

    elif (
        "machine" in text
        or "conveyor" in text
        or "guard" in text
    ):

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
            "Install machine guard immediately",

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
            "Plant Area",

            "Action":
            "Take corrective action",

            "Department":
            "Operation"
        }

uploaded_file = st.file_uploader(
    "Upload Workplace Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Workplace Image",
        use_container_width=True
    )

    with st.spinner("AI analyzing image..."):

        inputs = processor(
            images=image,
            return_tensors="pt"
        )

        out = model.generate(**inputs)

        caption = processor.decode(
            out[0],
            skip_special_tokens=True
        )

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

    st.write("AI Caption:", caption)
