import time
import tkinter as tk
import threading

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

lyrics = [
    (0.0,  "It's crazy, but it's true"),
    (2.5,  "There's nothing I won't do"),
    (6.0,  "I'd risk it all for you"),
    (12.0, "I would swim across the sea just to show you"),
    (19, "Sacrifice my life just to hold you"),
    (24.0, "I could go on and on"),
    (27.0, "To prove that you belong here in my arms"),
    (39.0, "Say you want the moon"),
    (29.0, "Watch me learn to fly"),
    (32.0, "Ain't no mountain you could point to"),
    (35.0, "I wouldn't climb"),
    (39.0, "It's crazy, but it's true"),
    (42.0, "There's nothing I won't do"),
    (45.0, "I'd risk it all for you"),
    (49.0, "It's crazy, but it's true"),
    (52.0, "There's nothing I won't do"),
    (55.0, "I'd risk it all for you"),
]

SONG_TITLE = "Risk It All - Bruno Mars"

# Card colors
BG_COLOR = "#000000"
CARD_BG = "#000000"
BORDER_COLOR = "#ffffff"
BORDER_WIDTH = 2
TITLE_COLOR = "#ffffff"
LYRIC_COLOR = "#eaeaea"
FONT_TITLE = ("Segoe UI", 11, "bold")
FONT_LYRIC = ("Segoe UI", 16, "bold")

def fade_in(popup, alpha=0.0, step=0.1, interval=25, on_done=None):
    alpha = min(1.0, alpha + step)
    popup.attributes("-alpha", alpha)
    if alpha < 1.0:
        popup.after(interval, lambda: fade_in(popup, alpha, step, interval, on_done))
    elif on_done:
        on_done()

def fade_out(popup, alpha=1.0, step=0.1, interval=25):
    alpha = max(0.0, alpha - step)
    popup.attributes("-alpha", alpha)
    if alpha > 0.0:
        popup.after(interval, lambda: fade_out(popup, alpha, step, interval))
    else:
        popup.destroy()

def show_popup(text):
    log(f"Showing popup: {text}")
    try:
        popup = tk.Tk()
        popup.title("")
        popup.withdraw()
        popup.configure(bg=BG_COLOR)
        popup.attributes("-topmost", True)
        popup.attributes("-alpha", 0.0)
        popup.overrideredirect(True)  # No window chrome for cleaner card look

        popup.update_idletasks()
        w, h = 480, 160
        x = (popup.winfo_screenwidth() - w) // 2
        y = (popup.winfo_screenheight() - h) // 2
        popup.geometry(f"{w}x{h}+{x}+{y}")
        popup.deiconify()

        # White border frame around card
        border_frame = tk.Frame(popup, bg=BORDER_COLOR)
        border_frame.pack(fill=tk.BOTH, expand=True)

        # Card frame (inset creates visible white border)
        card = tk.Frame(border_frame, bg=CARD_BG, padx=24, pady=20)
        card.pack(fill=tk.BOTH, expand=True, padx=BORDER_WIDTH, pady=BORDER_WIDTH)

        # Song title at top
        title_label = tk.Label(
            card, text=SONG_TITLE,
            font=FONT_TITLE, fg=TITLE_COLOR, bg=CARD_BG
        )
        title_label.pack(anchor=tk.W)

        # Lyric text
        lyric_label = tk.Label(
            card, text=text,
            font=FONT_LYRIC, fg=LYRIC_COLOR, bg=CARD_BG,
            wraplength=420, justify=tk.LEFT
        )
        lyric_label.pack(anchor=tk.W, pady=(12, 0))

        # Fade in, hold, then fade out (smooth transition to next card)
        hold_ms = 5000  # Time at full opacity (longer so you can read the lyrics)

        def schedule_fade_out():
            popup.after(hold_ms, lambda: fade_out(popup))

        fade_in(popup, on_done=schedule_fade_out)
        popup.mainloop()
    except Exception as e:
        log(f"ERROR in show_popup: {e}")

TRANSITION_OVERLAP = 0.5  # Start next card 0.5s early so transitions overlap

def run_lyrics():
    log("Program started. Lyrics will appear automatically.")
    start = time.time()
    log("Timer started! Lyrics will appear in sync with the song.")
    for timestamp, line in lyrics:
        trigger_at = max(0, timestamp - TRANSITION_OVERLAP)
        log(f"Waiting until {trigger_at}s for: {line[:30]}...")
        while time.time() - start < trigger_at:
            time.sleep(0.05)
        log(f"Triggering lyric at {timestamp}s (started 0.5s early for overlap)")
        threading.Thread(target=show_popup, args=(line,), daemon=True).start()
    log("All lyrics queued. Program will exit when popups close.")

log("bruno.py loaded successfully")
run_lyrics()