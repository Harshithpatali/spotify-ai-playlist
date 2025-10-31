import spotipy
from spotipy.oauth2 import SpotifyOAuth
from config import SPOTIPY_CLIENT_ID, SPOTIPY_CLIENT_SECRET, SPOTIPY_REDIRECT_URI
import pandas as pd
import streamlit as st

# Spotify scopes required
SCOPE = "playlist-modify-public playlist-modify-private user-read-private"

def get_spotify_client():
    """
    Authenticate user and return a Spotipy client.
    """
    try:
        auth_manager = SpotifyOAuth(
            client_id=SPOTIPY_CLIENT_ID,
            client_secret=SPOTIPY_CLIENT_SECRET,
            redirect_uri=SPOTIPY_REDIRECT_URI,
            scope=SCOPE,
            cache_path=".spotify_cache"
        )
        sp = spotipy.Spotify(auth_manager=auth_manager)
        return sp
    except Exception as e:
        st.error(f"Spotify authentication failed: {e}")
        return None


def search_tracks(sp, query, limit=20):
    """
    Search for tracks matching a query (keyword, genre, artist, etc.)
    """
    results = sp.search(q=query, type="track", limit=limit)
    tracks = [
        {
            "name": item["name"],
            "artist": item["artists"][0]["name"],
            "uri": item["uri"],
            "url": item["external_urls"]["spotify"]
        }
        for item in results["tracks"]["items"]
    ]
    return pd.DataFrame(tracks)


def create_playlist(sp, user_id, playlist_name, track_uris, public=True):
    """
    Create a new playlist and add given tracks.
    """
    playlist = sp.user_playlist_create(user=user_id, name=playlist_name, public=public)
    sp.playlist_add_items(playlist["id"], track_uris)
    playlist_url = playlist["external_urls"]["spotify"]

    # Display result on Streamlit
    st.success(f"✅ Playlist '{playlist_name}' created successfully!")
    st.markdown(f"[🎵 Open in Spotify]({playlist_url})", unsafe_allow_html=True)

    # Embed playable Spotify preview
    embed_url = playlist_url.replace("open.spotify.com", "open.spotify.com/embed")
    st.markdown(
        f"""
        <iframe src="{embed_url}" width="100%" height="380" frameborder="0" allowtransparency="true" allow="encrypted-media"></iframe>
        """,
        unsafe_allow_html=True
    )

    return playlist_url
