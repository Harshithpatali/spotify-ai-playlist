import streamlit as st
from spotify_utils import get_spotify_client, search_tracks, create_playlist
from mood_detector import detect_mood
import pandas as pd

st.set_page_config(page_title="Spotify AI Playlist Generator", page_icon="🎧", layout="wide")

st.title("🎵 Spotify AI Playlist Generator")
st.markdown("Create **AI-powered playlists** based on your mood, genre, or keywords.")

# --- Sidebar ---
st.sidebar.header("User Settings")
playlist_name = st.sidebar.text_input("Playlist Name", "My AI Playlist")
track_limit = st.sidebar.slider("Number of Songs", 5, 50, 15)
is_public = st.sidebar.checkbox("Public Playlist", value=True)

# --- Step 1: Spotify Authentication ---
sp = get_spotify_client()
if not sp:
    st.stop()

user_profile = sp.current_user()
st.sidebar.markdown(f"👤 Logged in as: **{user_profile['display_name']}**")

# --- Step 2: User Input ---
user_input = st.text_input("🎯 Describe what kind of music you want:", placeholder="e.g., I feel happy and energetic")

if st.button("✨ Generate Playlist"):
    if not user_input:
        st.warning("Please enter a mood or description.")
        st.stop()

    # --- Step 3: Mood Detection ---
    with st.spinner("Analyzing your mood..."):
        mood, confidence = detect_mood(user_input)
    if mood:
        st.success(f"Detected mood: **{mood}** (confidence: {confidence})")
    else:
        st.error("Could not detect mood. Try a longer input.")
        st.stop()

    # --- Step 4: Search Tracks ---
    query = f"{mood} music"
    st.info(f"Fetching {track_limit} tracks for mood: {mood} 🎶")
    df = search_tracks(sp, query, limit=track_limit)

    if df.empty:
        st.error("No tracks found. Try a different mood or keyword.")
        st.stop()

    # Show table
    st.dataframe(df[["name", "artist", "url"]], use_container_width=True)

    # --- Step 5: Create Playlist ---
    with st.spinner("Creating playlist in your Spotify account..."):
        create_playlist(sp, user_profile["id"], playlist_name, df["uri"].tolist(), public=is_public)
