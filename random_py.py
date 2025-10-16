import random
import time
import os
import sys

ismlar = ["Behzod", "Sherzod", "Azizbek", "Javohir"]

def play_music(path):
    path = os.path.abspath(path)
    if not os.path.exists(path):
        print(f"🎵 Musiqa fayli topilmadi: {path}")
        return
    # 1) playsound (ko'pchilikda ishlaydi)
    try:
        from playsound import playsound
        playsound(path)
        return
    except Exception as e:
        print("playsound bilan xatolik:", e)
    # 2) pygame (mp3 uchun yaxshi)
    try:
        import pygame
        pygame.mixer.init()
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        # musiqa tugaguncha kutamiz
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        return
    except Exception as e:
        print("pygame bilan xatolik:", e)
    # 3) Windows uchun wav varianti
    if sys.platform.startswith("win") and path.lower().endswith(".wav"):
        try:
            import winsound
            winsound.PlaySound(path, winsound.SND_FILENAME)
            return
        except Exception as e:
            print("winsound bilan xatolik:", e)
    print("Musiqa ijro etilmadi. Iltimos, 'python -m pip install playsound pygame' ni bajaring yoki musiqani .wav formatiga o'zgartiring.")

def main():
    print("Operator tanlash boshlandi... 🎰")
    boshlanish = time.time()
    while time.time() - boshlanish < 7:
        ism = random.choice(ismlar)
        print("\rTanlanmoqda: " + ism, end="", flush=True)
        time.sleep(0.16)  # aylanish tezligi
    tanlangan = random.choice(ismlar)
    print("\n\n✅ Operator tanlandi:", tanlangan)
    # music fayl nomi (shu papkada music.mp3 bo'lsin yoki to'liq yo'l yozing)
    play_music("music.mp3")

if __name__ == "__main__":
    # diagnostika: ishchi papka
    print("Ishchi papka:", os.getcwd())
    main()
