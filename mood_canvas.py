import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="a47955b7fb054d958d7ff6d99d109c52",
    client_secret="dc8777031a4f40c89cc5e35816a0299c",
    redirect_uri="http://127.0.0.1:8888/callback",
    scope="user-read-recently-played"
))

results = sp.current_user_recently_played(limit=5)
for track in results['items']:
    print(track['track']['name'], "-", track['track']['artists'][0]['name'])
