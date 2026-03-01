"""
Preview script for card styling - run this to tweak the design.
Close the window when done.
"""

import tkinter as tk

SONG_TITLE = "Risk It All"

# Card colors - edit these to style
BG_COLOR = "#000000"
CARD_BG = "#000000"
BORDER_COLOR = "#ffffff"
BORDER_WIDTH = 2
TITLE_COLOR = "#ffffff"
LYRIC_COLOR = "#eaeaea"
FONT_TITLE = ("Segoe UI", 11, "bold")
FONT_LYRIC = ("Segoe UI", 16, "bold")

# Sample lyric for preview
SAMPLE_LYRIC = "I'd risk it all for you"

def main():
    root = tk.Tk()
    root.title("Card Preview")
    root.configure(bg=BG_COLOR)
    root.attributes("-topmost", True)

    # Center on screen
    root.update_idletasks()
    w, h = 480, 160
    x = (root.winfo_screenwidth() - w) // 2
    y = (root.winfo_screenheight() - h) // 2
    root.geometry(f"{w}x{h}+{x}+{y}")

    # White border frame around card
    border_frame = tk.Frame(root, bg=BORDER_COLOR)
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
        card, text=SAMPLE_LYRIC,
        font=FONT_LYRIC, fg=LYRIC_COLOR, bg=CARD_BG,
        wraplength=420, justify=tk.LEFT
    )
    lyric_label.pack(anchor=tk.W, pady=(12, 0))

    root.mainloop()

if __name__ == "__main__":
    main()
