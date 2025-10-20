import spotipy
from spotipy.oauth2 import SpotifyOAuth
import gui

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="a47955b7fb054d958d7ff6d99d109c52",
    client_secret="dc8777031a4f40c89cc5e35816a0299c",
    redirect_uri="http://127.0.0.1:8888/callback",
    scope="user-read-recently-played"
))

results = sp.current_user_recently_played(limit=30)
# print(results)
track_names = [item["track"]["name"] for item in results["items"]]
# print(track_names)

track_images = [item["track"]["album"]["images"][0]["url"] for item in results["items"]]

track_url = [item["track"]["external_urls"]["spotify"] for item in results["items"]]

track_artist = [item["track"]["artists"][0]["name"] for item in results["items"]]

gui.show_tracks(track_names,track_images, track_url, track_artist)