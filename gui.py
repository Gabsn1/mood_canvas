import io
import webbrowser
import requests
from PIL import Image, ImageTk
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


def show_tracks(track_names, track_images, track_links, track_artists):
    app = ctk.CTk()
    app.title("🎵 Recently Played Tracks")
    app.geometry("900x700")
    app.minsize(700, 500)

    # Titel
    title = ctk.CTkLabel(
        app,
        text="Recently Played Tracks",
        font=ctk.CTkFont(size=26, weight="bold")
    )
    title.pack(pady=(20, 10))

    # Scrollbarer Frame
    scroll_frame = ctk.CTkScrollableFrame(app, label_text="", corner_radius=12)
    scroll_frame.pack(fill="both", expand=True, padx=20, pady=10)

    image_cache = []

    def load_image(url, size=(180, 180)):
        try:
            if url:
                resp = requests.get(url, timeout=5)
                resp.raise_for_status()
                img = Image.open(io.BytesIO(resp.content))
            else:
                raise ValueError
        except:
            img = Image.new("RGB", size, color=(45, 45, 45))
        img = img.resize(size, Image.LANCZOS)
        return ImageTk.PhotoImage(img)

    columns = 3
    for i, (name, artist, url, link) in enumerate(zip(track_names, track_artists, track_images, track_links)):
        row = i // columns
        col = i % columns

        card = ctk.CTkFrame(scroll_frame, corner_radius=15, fg_color="#1e1e1e")
        card.grid(row=row, column=col, padx=15, pady=15, sticky="nsew")

        # Hover-Effekt
        def on_enter(e, f=card):
            f.configure(fg_color="#2e2e2e")

        def on_leave(e, f=card):
            f.configure(fg_color="#1e1e1e")

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

        img = load_image(url)
        image_cache.append(img)
        img_label = ctk.CTkLabel(card, image=img, text="")
        img_label.pack(padx=10, pady=(10, 5))

        text_label = ctk.CTkLabel(
            card,
            text=name,
            font=ctk.CTkFont(size=16, weight="bold"),
            wraplength=180
        )
        text_label.pack(padx=5, pady=(0, 2))

        artist_label = ctk.CTkLabel(
            card,
            text=artist,
            font=ctk.CTkFont(size=12),
            text_color="#a0a0a0",
            wraplength=180
        )
        artist_label.pack(padx=5, pady=(0, 10))

        # Minimalistischer Play-Pfeil Button
        def open_spotify(l=link):
            webbrowser.open(l)

        play_btn = ctk.CTkButton(
            card,
            text="▶",
            width=50,
            height=50,
            fg_color="#1DB954",
            hover_color="#1ed760",
            corner_radius=25,
            font=ctk.CTkFont(size=20, weight="bold"),
            command=open_spotify
        )
        play_btn.pack(pady=(0, 10))

    # Grid-Spalten gleichmäßig anpassen
    for c in range(columns):
        scroll_frame.grid_columnconfigure(c, weight=1)

    app.mainloop()


# Beispielaufruf
if __name__ == "__main__":
    track_names = ["Time", "Mombasa", "Dream Is Collapsing",
                   "Waiting for a Train", "Paradox", "528Hz Love"]
    track_artists = ["Hans Zimmer", "Hans Zimmer", "Hans Zimmer",
                     "Hans Zimmer", "Hans Zimmer", "Hans Zimmer"]
    track_images = [
        "https://i.scdn.co/image/ab67616d00001e0291f1a5c3c7d8e5b95b2a45a5",
        "https://i.scdn.co/image/ab67616d00001e02d2ee58e9da5b5d69b69c8b02",
        None,
        "https://i.scdn.co/image/ab67616d00001e0258a42e4a2e5f2b01b77d6cf0",
        "https://i.scdn.co/image/ab67616d00001e029f80cfc0e91d1a91ef6c6489",
        None
    ]
    track_links = [
        "https://open.spotify.com/track/xyz1",
        "https://open.spotify.com/track/xyz2",
        "https://open.spotify.com/track/xyz3",
        "https://open.spotify.com/track/xyz4",
        "https://open.spotify.com/track/xyz5",
        "https://open.spotify.com/track/xyz6",
    ]

    show_tracks(track_names, track_images, track_links, track_artists)
