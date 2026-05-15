import streamlit as st
import requests

st.set_page_config(page_title="Think Again Photographer")

st.title("📸 Think Again, Photographer")

mode = st.selectbox(
    "Choose Roast Mode",
    [
        "Savage",
        "Friendly",
        "Professional Critic",
        "Film Photographer"
    ]
)

uploaded_file = st.file_uploader(
    "Upload your masterpiece",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    st.image(uploaded_file, caption="Uploaded Image")

    if st.button("Roast My Photo"):

        with st.spinner("AI is judging your photography skills..."):

            files = {
                "file": uploaded_file.getvalue()
            }

            data = {
                "mode": mode
            }

            response = requests.post(
                "https://think-again-photographer.onrender.com/analyze",
                files=files,
                data=data
            )

            data = response.json()

            st.subheader("🔥 Roast")
            st.write(data["roast"])

            st.subheader("📷 Technical Feedback")

            for item in data["technical_feedback"]:
                st.write(f"• {item}")

            st.subheader("🛠 Improvements")

            for item in data["improvements"]:
                st.write(f"• {item}")

            st.subheader("🎨 Photographer Comparison")
            st.write(data["photographer_comparison"])
            st.subheader("🎬 Final Verdict")
            st.write(data["final_verdict"])
            st.subheader("📊 Scores")

            scores = data["scores"]

            for key, value in scores.items():
                st.progress(value / 10)
                st.write(f"{key}: {value}/10")