
import streamlit as st

st.set_page_config(
    page_title="AI Music Detective",
    page_icon="🎵"
)

st.title("🎵 AI Music Detective")
st.subheader("Find the Original Music Source")

st.write(
    "Upload an audio or video clip "
    "to investigate its possible source."
)

file = st.file_uploader(
    "Upload Music or Video",
    type=["mp3", "wav", "m4a", "mp4"]
)

if file:
    st.success("File uploaded successfully!")
    st.audio(file)
    st.info(
        "Your clip is ready for source analysis. "
        "Music recognition will be added next."
    )
