import cv2
import mediapipe as mp
import pygame
import os
import time

# Inisialisasi pygame mixer
pygame.mixer.init()

# Preload semua file suara .wav
sounds = {
    "halo": pygame.mixer.Sound("gestures/halo_fixed.wav"),
    "perkenalkan": pygame.mixer.Sound("gestures/perkenalkan_fixed.wav"),
    "nama_saya": pygame.mixer.Sound("gestures/nama_saya_fixed.wav"),
    "diva": pygame.mixer.Sound("gestures/diva_fixed.wav"),
    "terima_kasih": pygame.mixer.Sound("gestures/terima_kasih_fixed.wav"),
    "sampai_jumpa": pygame.mixer.Sound("gestures/sampai_jumpa_fixed.wav")
}

# Subtitle mapping
subtitles = {
    "halo": "Halo!",
    "perkenalkan": "Perkenalkan.",
    "nama_saya": "Nama saya...",
    "diva": "Diva.",
    "terima_kasih": "Terima kasih!",
    "sampai_jumpa": "Sampai jumpa!"
}

# Fungsi untuk memutar suara
def play_sound(name):
    if name in sounds:
        sounds[name].play()

# Setup MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# Fungsi klasifikasi gestur
def classify_gesture(hand_landmarks):
    fingers = []
    tip_ids = [4, 8, 12, 16, 20]

    for i in range(1, 5):
        if hand_landmarks.landmark[tip_ids[i]].y < hand_landmarks.landmark[tip_ids[i] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    thumb = hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x
    fingers.insert(0, int(thumb))

    if fingers == [1, 1, 0, 0, 1]:  # 🤟🏼
        return "halo"
    elif fingers == [0, 0, 0, 0, 0]:  # ✊🏼
        return "perkenalkan"
    elif fingers == [0, 1, 0, 0, 0]:  # ☝🏼
        return "nama_saya"
    elif fingers == [0, 1, 1, 0, 0]:  # ✌🏼
        return "diva"
    elif fingers == [1, 0, 0, 0, 0]:  # 👍🏼
        return "terima_kasih"
    elif fingers == [1, 1, 1, 1, 1]:  # 👋🏼
        return "sampai_jumpa"
    else:
        return None

# Mulai kamera
cap = cv2.VideoCapture(0)
with mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7) as hands:
    last_gesture = None
    subtitle_text = ""
    subtitle_timer = 0
    last_play_time = 0

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            continue

        image = cv2.flip(image, 1)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                gesture = classify_gesture(hand_landmarks)
                current_time = time.time()

                if gesture and gesture != last_gesture and (current_time - last_play_time >= 1.0):
                    play_sound(gesture)
                    subtitle_text = subtitles.get(gesture, "")
                    subtitle_timer = 60  # tampil selama ~2 detik
                    last_gesture = gesture
                    last_play_time = current_time

        # Tampilkan subtitle jika aktif
        if subtitle_timer > 0:
            cv2.putText(image, subtitle_text, (10, 450), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
            subtitle_timer -= 1

        cv2.imshow('Gesture Intro', image)
        if cv2.waitKey(5) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()
