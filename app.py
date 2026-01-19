import streamlit as st
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
import re

st.set_page_config(page_title="Travel Planner", page_icon="✈️")

# Sidebar for API Key
with st.sidebar:
    st.title("Settings")
    gemini_key = st.text_input("Gemini API Key", type="password")

def get_itinerary(transcript, api_key):
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    prompt = f"Based on this vlog transcript, create a day-by-day travel itinerary. Include locations and food tips: {transcript[:10000]}"
    return model.generate_content(prompt).text

st.title("🎥 Vlog to Itinerary")
url = st.text_input("YouTube URL")

if st.button("Generate"):
    if not gemini_key:
        st.error("Please enter your API Key!")
    else:
        video_id = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})", url).group(1)
        transcript_data = YouTubeTranscriptApi().fetch(video_id)
        transcript_text = " ".join([t.text for t in transcript_data])
        
        with st.spinner("AI is planning your trip..."):
            plan = get_itinerary(transcript_text, gemini_key)
            st.markdown(plan)
