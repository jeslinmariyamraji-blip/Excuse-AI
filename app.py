import streamlit as st
from google import genai

MODELS = ["gemini-2.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]

st.title("Excuse.AI")
situation = st.text_input("What happened?", placeholder="I missed the lab")
tone = st.selectbox("Tone", ["Funny", "Dramatic", "Sci-fi"])

if st.button("Generate"):
    if not situation.strip():
        st.warning("Describe the situation first.")
    else:
        prompt = (f"Write a short, obviously fictional {tone.lower()} excuse "
                  f"a student could joke about. Situation: {situation}")
        client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
        errors = []
        with st.spinner("Thinking of an excuse..."):
            for name in MODELS:
                try:
                    reply = client.models.generate_content(model=name, contents=prompt)
                    st.success(reply.text)
                    break
                except Exception as e:
                    errors.append(f"{name}: {e}")
            else:
                st.error("All models failed. Try again in a few minutes.")
                st.write(errors)
