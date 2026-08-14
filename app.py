import os
import streamlit as st
from PIL import Image
import google.generativeai as genai

# Page configuration
st.set_page_config(
    page_title="Medical Treatment Recommender - Academic Project",
    page_icon="🏥",
    layout="centered"
)

# Mandatory Safety Disclaimer Banner
st.error(
    "**ACADEMIC DEMO ONLY:** This application is built strictly for college project demonstration purposes. "
    "It does not provide professional medical diagnoses, treatment plans, or prescriptions. "
    "Always consult a qualified physician for real medical concerns."
)

st.title("🏥 Disease & Injury Treatment Recommender")
st.write("Upload an injury image or type your symptoms below (or both) to generate a simple reference guide.")

# --- HARDCODED API KEY FOR PRESENTATION ---
# Replace the text inside the quotes with your actual Gemini API key from Google AI Studio
API_KEY = "AQ.Ab8RN6KbWqsq9jLM27_CMEbWvrO1METBA7aJDLA_za_jtFUYMw" 

try:
    genai.configure(api_key=API_KEY)
    api_configured = True
except Exception:
    api_configured = False

# Input Section
st.subheader("1. Provide Details")
condition_input = st.text_area(
    "Describe symptoms, injury, or disease name (Optional if image is uploaded):",
    placeholder="e.g., Mild skin rash on forearm with itching, or leave blank if uploading an image."
)

uploaded_file = st.file_uploader("Upload an image of the injury/condition (PNG, JPG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image Preview", use_container_width=True)

# Analysis Trigger
if st.button("Generate Treatment Guide", type="primary"):
    if not API_KEY or API_KEY == "AIzaSyYourActualKeyHere...":
        st.error("Please insert your actual Gemini API key into the API_KEY variable inside app.py.")
    elif not condition_input and not uploaded_file:
        st.warning("Please provide a text description or upload an image to proceed.")
    else:
        with st.spinner("Analyzing input and compiling a simple guide..."):
            try:
                # Use current stable production model
                model = genai.GenerativeModel('gemini-3.6-flash')
                
                # Dynamic prompt handling text, image, or both
                desc_text = condition_input if condition_input else "None provided (Analyze the uploaded image directly)."
                
                prompt = f"""
                You are explaining a health condition to school students. Keep your language extremely simple, clear, and easy to understand. Avoid complex scientific jargon and heavy medical terms.
                
                Analyze the provided information:
                - Text Description: {desc_text}
                - Image Attached: {"Yes" if uploaded_file else "No"}
                
                If an image is provided without text, visually analyze the condition shown to identify what it is in simple terms.
                
                You MUST provide the response in EXACTLY these 5 points using everyday words:
                1. **Disease/Injury & Cause:** What is this issue called and what caused it? Explain like talking to a student.
                2. **Effect:** How does it affect the body or make a person feel?
                3. **Reason for Injury/Condition:** Why or how did this happen in daily life?
                4. **Treatment to be Followed:** What simple steps should be done to heal or fix it (e.g., cleaning, resting, applying ice)? Keep it very basic and non-scientific.
                5. **Diet to be Followed:** What simple foods or drinks should be eaten or avoided to help recovery?
                
                Keep the tone friendly, educational, and safe. Add a short note at the end reminding everyone that this is a school project demo and a real doctor must always be consulted.
                """
                
                # Content payload list
                content_payload = [prompt]
                if uploaded_file is not None:
                    content_payload.append(image)
                
                response = model.generate_content(content_payload)
                
                # Display Results
                st.markdown("---")
                st.subheader("📋 Generated Reference Guide")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")

# Footer
st.markdown("---")
st.caption("College Project Demo | Powered by Streamlit & Google Gemini API")