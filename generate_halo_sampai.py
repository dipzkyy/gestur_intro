from gtts import gTTS
import os

# Pastikan folder gestures tersedia
os.makedirs("gestures", exist_ok=True)

# Daftar kalimat dan nama file
kalimat = {
    "halo": "Halo",
    "sampai_jumpa": "Sampai jumpa"
}

# Generate dan simpan file MP3
for nama, teks in kalimat.items():
    tts = gTTS(teks, lang='id')
    mp3_path = f"gestures/{nama}.mp3"
    tts.save(mp3_path)
    print(f"✅ {mp3_path} berhasil dibuat.")
