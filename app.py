import streamlit as st
from voice_model import compare_voices

# Title
st.title("AI Call Impersonation Detector")

# Upload inputs
trusted_voice = st.file_uploader("Upload Trusted Contact Voice", type=["wav"])
incoming_voice = st.file_uploader("Upload Incoming Caller Voice", type=["wav"])

# Button
if st.button("Analyze Call"):
    if trusted_voice is not None and incoming_voice is not None:

        # ✅ Step 1: get similarity score
        score = compare_voices(trusted_voice, incoming_voice)

        # ✅ Step 2: calculate risk correctly
        risk = (1 - score) * 100

        # Display
        st.write(f"Voice Match Score: {score:.2f}")
        st.write(f"Risk Score: {risk:.0f}%")

        # Decision logic
        if score > 0.80:
            st.success("SAFE CALL")
        elif score > 0.60:
            st.warning("SUSPICIOUS CALL")
        else:
            st.error("HIGH RISK - Possible Impersonation")

    else:
        st.warning("Please upload both audio files")