import random
import time
import os
from playsound import playsound  # pip install playsound

# Ismlar ro‘yxati
ismlar = ["Behzod", "Sherzod", "Azizbek", "Javohir", "Dilshod"]

print("Operator tanlash boshlandi... 🎰")

# 7 soniya davomida ismlar aylanadi
boshlanish_vaqti = time.time()
while time.time() - boshlanish_vaqti < 7:
    ism = random.choice(ismlar)
    print("\rTanlanmoqda: " + ism, end="")
    time.sleep(0.2)  # tez aylanishi uchun

# Yakuniy tanlov
tanlangan = random.choice(ismlar)
print("\n✅ Operator tanlandi:", tanlangan)

# Musiqa ijro etish (shu papkaga music.mp3 qo‘yib qo‘ying)
try:
    playsound("music.mp3")
except:
    print("🎵 Musiqa fayli topilmadi (music.mp3)!")
