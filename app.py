from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Set Streamlit page configuration
st.set_page_config(page_title="GeminiDecode: Multilanguage Document Extraction By Gemini Pro")

# Title and description
st.title("🧠 GeminiDecode")
text = (
    "Utilizing **Gemini Pro AI**, this project effortlessly extracts vital information "
    "from diverse multilingual documents — transcending language barriers with precision "
    "and efficiency for enhanced productivity and decision-making."
)
st.markdown(text)

# Image uploader
uploaded_file = st.file_uploader("📄 Upload a document image:", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)
else:
    image = None

# Button
submit = st.button("🔍 Analyze Document")

# Input prompt for Gemini
input_prompt = """
You are an expert in analyzing and understanding invoice documents.
An image of an invoice will be provided. Extract and describe key details
such as vendor name, total amount, date, and any other useful information.
"""

# Gemini response function
def get_gemini_response(prompt, image_data):
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = model.generate_content([prompt, image_data[0]])
    return response.text

# Handle submission
if submit:
    if image is None:
        st.warning("Please upload an image before submitting.")
    else:
        # Prepare image data for Gemini
        image_data = [{
            "mime_type": uploaded_file.type,
            "data": uploaded_file.getvalue()
        }]
        
        # Get AI response
        response = get_gemini_response(input_prompt, image_data)
        
        # Display result
        st.subheader("🧾 Extracted Information:")
        st.write(response)
