import os
import time
import tkinter as tk
from PIL import Image, ImageTk
from gtts import gTTS

IMAGES = {
    "IGRIS": r"C:\Users\ts826\Downloads\IGRIS.png",
    "TUSK": r"C:\Users\ts826\Downloads\TUSK.png",
    "GREED": r"C:\Users\ts826\Downloads\GREED.png",
    "BERU": r"C:\Users\ts826\Downloads\BERU.png",
    "IRON": r"C:\Users\ts826\Downloads\IRON.png",
    "KAISEL": r"C:\Users\ts826\Downloads\KAISEL.png",
    "BELLION": r"C:\Users\ts826\Downloads\BELLION.png",
    "TANK": r"C:\Users\ts826\Downloads\TANK.png"
}

LANG = {
    "IGRIS": "ja",
    "TUSK": "ko",
    "GREED": "zh-CN",
    "BERU": "hi",
    "IRON": "en",
    "KAISEL": "de",
    "BELLION": "it",
    "TANK": "fr"
}

# Short conversation - around 30 seconds
CONVERSATION = [

    ("IGRIS", "戦いの時間だ。全員、準備しろ。"),

    ("TUSK", "모든 준비가 끝났다. 이제 움직일 시간이다."),

    ("GREED", "敌人正在靠近。大家保持冷静。"),

    ("BERU", "मैं तैयार हूँ। हम सब मिलकर आगे बढ़ेंगे।"),

    ("IRON", "Stay together. We move as one."),

    ("KAISEL", "Ich werde den Weg aus der Luft beobachten."),

    ("BELLION", "Siamo pronti. Andiamo avanti insieme."),

    ("TANK", "Je protégerai la ligne. Avançons ensemble.")
]


def speak(text, lang):

    filename = "shadow_voice.mp3"

    gTTS(
        text=text,
        lang=lang,
        slow=False
    ).save(filename)

    os.system(
        f'start /min "" "{filename}"'
    )

    # Short dialogue wait
    time.sleep(3.2)

    try:
        os.remove(filename)
    except:
        pass


def show_character(name, text):

    root = tk.Tk()

    root.attributes("-fullscreen", True)
    root.configure(bg="black")
    root.attributes("-topmost", True)

    root.bind(
        "<Escape>",
        lambda e: root.destroy()
    )

    try:

        image = Image.open(IMAGES[name])

        # Lightweight resize
        w = root.winfo_screenwidth()
        h = root.winfo_screenheight()

        image.thumbnail((w, h))

        photo = ImageTk.PhotoImage(image)

        label = tk.Label(
            root,
            image=photo,
            bg="black"
        )

        label.image = photo
        label.pack(expand=True)

        root.update()

        time.sleep(0.2)

        speak(
            text,
            LANG[name]
        )

    finally:

        root.destroy()


# =========================
# START
# =========================

if __name__ == "__main__":

    for name, text in CONVERSATION:

        show_character(
            name,
            text
        )

        time.sleep(0.2)