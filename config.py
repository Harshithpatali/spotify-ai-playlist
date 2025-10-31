import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Spotify credentials
SPOTIPY_CLIENT_ID = os.getenv("SPOTIPY_CLIENT_ID")
SPOTIPY_CLIENT_SECRET = os.getenv("SPOTIPY_CLIENT_SECRET")
SPOTIPY_REDIRECT_URI = os.getenv("SPOTIPY_REDIRECT_URI", "http://127.0.0.1:8888/callback")

# App settings
APP_NAME = "Spotify AI Playlist Generator"
APP_VERSION = "1.0.0"
