import customtkinter as ctk
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json
import requests
from PIL import Image, ImageTk
from io import BytesIO
import os

# Set theme
ctk.set_default_color_theme("themes/custom_theme.json")


class MyCheckboxFrame(ctk.CTkFrame):
    def __init__(self, master, values, title):
        super().__init__(master)
        self.values = values
        self.checkboxes = []
        self.grid_columnconfigure(0, weight=1)
        self.title_label = ctk.CTkLabel(self, text=title, fg_color='gray30', corner_radius=6)
        self.title_label.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            checkbox = ctk.CTkCheckBox(self, text=value)
            checkbox.grid(row=1 + i, column=0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    def get(self):
        return [cb.cget('text') for cb in self.checkboxes if cb.get() == 1]


class RadioButtons(ctk.CTkFrame):
    def __init__(self, master, values, title):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.variable = ctk.StringVar(value="")
        self.title_label = ctk.CTkLabel(self, text=title, fg_color='gray30', corner_radius=6)
        self.title_label.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(values):
            radiobutton = ctk.CTkRadioButton(self, text=value, value=value, variable=self.variable)
            radiobutton.grid(row=i + 1, column=0, padx=10, pady=(10, 0), sticky="w")

    def get(self):
        return self.variable.get()


class ScrollableFrames(ctk.CTkScrollableFrame):
    def __init__(self, master, values, title):
        super().__init__(master, label_text=title)
        self.checkboxes = []
        for i, value in enumerate(values):
            checkbox = ctk.CTkCheckBox(self, text=value)
            checkbox.grid(row=i, column=0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    def get(self):
        return [cb.cget("text") for cb in self.checkboxes if cb.get() == 1]


class SpotifyMiniPlayer(ctk.CTkFrame):
    def __init__(self, master, sp, **kwargs):
        super().__init__(master, **kwargs)
        self.sp = sp
        self.current_track_id = None
        self.grid_columnconfigure(1, weight=1)

        self.art_label = ctk.CTkLabel(self, text="No Art", width=80, height=80, corner_radius=8, fg_color="gray20")
        self.art_label.grid(row=0, column=0, rowspan=2, padx=10, pady=10)

        self.song_info = ctk.CTkLabel(self, text="Not Playing", font=("Arial", 12, "bold"), anchor="w")
        self.song_info.grid(row=0, column=1, sticky="sw", padx=(0, 10))

        self.artist_info = ctk.CTkLabel(self, text="Open Spotify", font=("Arial", 10), text_color="gray")
        self.artist_info.grid(row=1, column=1, sticky="nw", padx=(0, 10))

        self.progress_bar = ctk.CTkProgressBar(self, orientation="horizontal", height=6)
        self.progress_bar.grid(row=2, column=0, columnspan=2, padx=10, pady=(5, 0), sticky="ew")
        self.progress_bar.set(0)

        self.time_label = ctk.CTkLabel(self, text="0:00 / 0:00", font=("Arial", 10))
        self.time_label.grid(row=3, column=0, columnspan=2, pady=(0, 5))

        self.controls_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.controls_frame.grid(row=4, column=0, columnspan=2, pady=(0, 10))

        self.prev_btn = ctk.CTkButton(self.controls_frame, text="⏮", width=35, command=self.prev_track)
        self.prev_btn.pack(side="left", padx=2)

        self.play_btn = ctk.CTkButton(self.controls_frame, text="▶", width=35, command=self.toggle_play)
        self.play_btn.pack(side="left", padx=2)

        self.next_btn = ctk.CTkButton(self.controls_frame, text="⏭", width=35, command=self.next_track)
        self.next_btn.pack(side="left", padx=2)

        self.update_player()

    def update_player(self):
        try:
            track = self.sp.current_user_playing_track()
            if track and track['item']:
                item = track['item']
                if item['id'] != self.current_track_id:
                    self.current_track_id = item['id']
                    name = item['name']
                    self.song_info.configure(text=name[:18] + ".." if len(name) > 18 else name, text_color="white")
                    self.artist_info.configure(text=item['artists'][0]['name'])
                    img_url = item['album']['images'][0]['url']
                    res = requests.get(img_url)
                    img = Image.open(BytesIO(res.content))
                    ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(80, 80))
                    self.art_label.configure(image=ctk_img, text="")

                pos_ms = track['progress_ms']
                dur_ms = item['duration_ms']
                self.progress_bar.set(pos_ms / dur_ms)
                cur_m, cur_s = divmod(pos_ms // 1000, 60)
                dur_m, dur_s = divmod(dur_ms // 1000, 60)
                self.time_label.configure(text=f"{cur_m}:{cur_s:02d} / {dur_m}:{dur_s:02d}")
                self.play_btn.configure(text="⏸" if track['is_playing'] else "▶")
            else:
                devices = self.sp.devices()
                if not devices['devices']:
                    self.song_info.configure(text="Offline", text_color="#ff4d4d")
                    self.artist_info.configure(text="Click Play to Start Spotify")
                else:
                    self.song_info.configure(text="Spotify Ready", text_color="#1DB954")
                    self.artist_info.configure(text="Select a Playlist")
        except:
            pass
        self.after(125, self.update_player)

    def toggle_play(self):
        try:
            pb = self.sp.current_playback()
            if pb and pb['is_playing']:
                self.sp.pause_playback()
            else:
                # Check for devices. If none, launch Spotify!
                devices = self.sp.devices()
                if not devices['devices']:
                    print("Launching Spotify...")
                    os.system("start spotify:")
                    return  # Exit and let user try again once it's open

                active_id = next((d['id'] for d in devices['devices'] if d['is_active']), devices['devices'][0]['id'])
                self.sp.start_playback(device_id=active_id)
        except Exception as e:
            print(f"Playback error: {e}")

    def next_track(self):
        self.sp.next_track()

    def prev_track(self):
        self.sp.previous_track()


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Spotify Setup
        with open("secrets.json") as f:
            secrets = json.load(f)

        scope = "user-modify-playback-state user-read-playback-state playlist-read-private"
        self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=secrets['client_id'],
            client_secret=secrets['client_secret'],
            redirect_uri=secrets['redirect_uri'],
            scope=scope
        ))

        self.title("AI Workflow & Music")
        self.geometry("1100x700")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Tabview
        self.tabview = ctk.CTkTabview(self)
        self.tabview.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.tabview.add('Main Hub')
        self.tabview.add('Spotify')

        # Workflow Content
        wf_tab = self.tabview.tab('Main Hub')
        wf_tab.grid_columnconfigure((0, 1, 2), weight=1)

        self.checkbox_frame1 = MyCheckboxFrame(wf_tab, values=("t1", "t2", "t3", "t4"), title="t values")
        self.checkbox_frame1.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        self.radiobuttons_frame = RadioButtons(wf_tab, values=("o1", "o2", "o3"), title="o values")
        self.radiobuttons_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        self.scrollFrame = ScrollableFrames(wf_tab, values=[f"v{i}" for i in range(1, 11)], title="v values")
        self.scrollFrame.grid(row=0, column=2, padx=10, pady=10, sticky="nsew")

        self.button = ctk.CTkButton(wf_tab, text="Execute Workflow", command=self.button_callback)
        self.button.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

        self.quit = ctk.CTkButton(wf_tab, text="Quit App", command=self.quit, fg_color="red", hover_color="dark red")
        self.quit.grid(row=2, column=0, columnspan=3, pady=10)

        # Spotify Tab Content (Playlists)
        self.setup_spotify_tab()

        # FLOATING MINI PLAYER (Bottom Right)
        self.mini_player = SpotifyMiniPlayer(self, self.sp, corner_radius=15, border_width=2, border_color="gray30")
        self.mini_player.place(relx=0.98, rely=0.98, anchor="se")

    def setup_spotify_tab(self):
        tab = self.tabview.tab("Spotify")
        ctk.CTkLabel(tab, text="Quick Playlists", font=("Arial", 20, "bold")).pack(pady=10)

        self.scroll_frame = ctk.CTkScrollableFrame(tab, width=400, height=300)
        self.scroll_frame.pack(padx=20, pady=10, fill="both", expand=True)

        playlists = self.sp.current_user_playlists(limit=15)
        for playlist in playlists['items']:
            ctk.CTkButton(self.scroll_frame, text=playlist['name'],
                          command=lambda u=playlist['uri']: self.play_playlist(u)).pack(pady=5, fill="x")

    def play_playlist(self, uri):
        try:
            self.sp.start_playback(context_uri=uri)
        except Exception as e:
            print(f"Error: Open Spotify! \n{e}")

    def button_callback(self):
        print(f"Checkboxes: {self.checkbox_frame1.get()}")
        print(f"Radio: {self.radiobuttons_frame.get()}")


if __name__ == "__main__":
    app = App()
    app.mainloop()