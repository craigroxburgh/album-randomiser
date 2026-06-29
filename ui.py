import tkinter as tk
from tkinter import ttk
from PIL import ImageTk
from picker import pick_album
from art_fetcher import fetch_album_art
from history_manager import load_history, reset_history
import webbrowser

BG = "#111111"
LABEL_BG = "#1a1a00"
ACCENT = "#f5c518"
DIM = "#888866"
WHITE = "#f0ead6"
FONT_TITLE = ("Georgia", 18, "bold")
FONT_ALBUM = ("Georgia", 15, "bold")
FONT_ARTIST = ("Courier New", 12)
FONT_META = ("Courier New", 10)
FONT_BUTTON = ("Courier New", 11, "bold")
FONT_COUNTER = ("Courier New", 10)

ART_SIZE = 280

def create_window(albums):
    window = tk.Tk()
    window.title("/// ESSENTIAL ALBUMS ///")
    window.geometry("520x700")
    window.resizable(False, False)
    window.configure(bg=BG)

    total = len(albums)
    current_image = {"photo": None}

    # --- Header ---
    tk.Label(
        window,
        text="/// ESSENTIAL ALBUMS ///",
        font=FONT_TITLE,
        bg=BG,
        fg=ACCENT
    ).pack(pady=(25, 2))

    tk.Label(
        window,
        text="― according to the people in my phone ―",
        font=FONT_META,
        bg=BG,
        fg=DIM
    ).pack(pady=(0, 10))

    # --- Progress bar ---
    progress_frame = tk.Frame(window, bg=BG)
    progress_frame.pack(padx=40, fill="x", pady=(0, 5))

    style = ttk.Style()
    style.theme_use("default")
    style.configure(
        "Cassette.Horizontal.TProgressbar",
        troughcolor="#222200",
        background=ACCENT,
        bordercolor=BG,
        lightcolor=ACCENT,
        darkcolor=ACCENT,
        thickness=8
    )

    progress_bar = ttk.Progressbar(
        progress_frame,
        style="Cassette.Horizontal.TProgressbar",
        orient="horizontal",
        length=440,
        mode="determinate",
        maximum=total
    )
    progress_bar.pack()

    counter_label = tk.Label(
        progress_frame,
        text=f"0 / {total} listened",
        font=FONT_COUNTER,
        bg=BG,
        fg=DIM
    )
    counter_label.pack(pady=(4, 0))

    # --- Album art ---
    art_label = tk.Label(
    window,
    bg=BG
    )
    art_label.pack(pady=(15, 10))

    # --- Cassette label area ---
    label_frame = tk.Frame(
        window,
        bg=LABEL_BG,
        highlightbackground=ACCENT,
        highlightthickness=1,
        padx=20,
        pady=15
    )
    label_frame.pack(padx=40, fill="x")

    album_label = tk.Label(
        label_frame,
        text="[ press PLAY to generate ]",
        font=FONT_ALBUM,
        bg=LABEL_BG,
        fg=ACCENT,
        wraplength=380
    )
    album_label.pack()

    artist_label = tk.Label(
        label_frame,
        text="",
        font=FONT_ARTIST,
        bg=LABEL_BG,
        fg=WHITE
    )
    artist_label.pack(pady=(6, 0))

    meta_label = tk.Label(
        label_frame,
        text="",
        font=FONT_META,
        bg=LABEL_BG,
        fg=DIM
    )
    meta_label.pack(pady=(4, 0))

    link_button = tk.Button(
        label_frame,
        text="▶  open in apple music",
        font=FONT_META,
        bg=LABEL_BG,
        fg=ACCENT,
        relief="flat",
        cursor="hand2",
        pady=4,
        borderwidth=0,
        activebackground=LABEL_BG,
        activeforeground=WHITE
    )

    def update_progress():
        history = load_history()
        count = len(history)
        progress_bar["value"] = count
        counter_label.config(text=f"{count} / {total} listened")

    def on_generate():
        album = pick_album(albums)

        album_label.config(text=album["Album"])
        artist_label.config(text=album["Artist"])
        meta_label.config(text=f'{album["Genre"]}  ·  rec. by {album["Suggested By"]}')

        # Fetch and display album art
        img = fetch_album_art(album["Artist"], album["Album"], size=ART_SIZE)
        if img:
            photo = ImageTk.PhotoImage(img)
            current_image["photo"] = photo
            art_label.config(image=photo, width=ART_SIZE, height=ART_SIZE)
        else:
            current_image["photo"] = None
            art_label.config(image="", text="[ no art found ]", fg=DIM, font=FONT_META)

        # Handle link button
        link = album.get("Link")
        if link and str(link) != "nan":
            link_button.config(command=lambda: webbrowser.open(str(link)))
            link_button.pack(pady=(8, 0))
        else:
            link_button.pack_forget()

        update_progress()

    def on_reset():
        reset_history()
        album_label.config(text="[ tape rewound. press PLAY. ]")
        artist_label.config(text="")
        meta_label.config(text="")
        art_label.config(image="", text="", width=0, height=0)
        current_image["photo"] = None
        link_button.pack_forget()
        update_progress()

    # --- Buttons ---
    button_frame = tk.Frame(window, bg=BG)
    button_frame.pack(pady=20)

    tk.Button(
        button_frame,
        text="▶  PLAY",
        font=FONT_BUTTON,
        bg=ACCENT,
        fg="#111111",
        relief="flat",
        cursor="hand2",
        padx=22,
        pady=10,
        command=on_generate,
        activebackground=WHITE,
        activeforeground="#111111"
    ).pack(side="left", padx=10)

    tk.Button(
        button_frame,
        text="◀◀  REWIND",
        font=FONT_BUTTON,
        bg="#222200",
        fg=ACCENT,
        relief="flat",
        cursor="hand2",
        padx=22,
        pady=10,
        command=on_reset,
        activebackground="#333300",
        activeforeground=ACCENT
    ).pack(side="left", padx=10)

    update_progress()
    window.mainloop()