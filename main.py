import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

# === Ustawienia ===
sample_rate = 44100
duration = 4 # sekundy nagrania
max_errors = 3
score = 0
errors = 0

# === Słowa w zależności od poziomu ===
words_by_level = {
"łatwy": ["kot", "pies", "jabłko", "mleko", "słońce"],
"średni": ["banan", "szkoła", "przyjaciel", "okno", "żółty"],
"trudny": ["technologia", "uniwersytet", "informacja", "wymowa", "wyobraźnia"]
}

print("Witaj w grze “Speak Right”")
poziom = input("wybierz poziom trudności łatwy|średni|trudny")

if poziom == 'łatwy':
    print(random.choice(words_by_level["łatwy"]))
elif poziom == 'średni':
    print(random.choice(words_by_level["średni"]))
elif poziom == 'trudny':
    while True:
        a = print(random.choice(words_by_level["trudny"]))
        print("Mów teraz...")
        recording = sd.rec(
        int(duration * sample_rate), # liczba próbek do nagrania
        samplerate=sample_rate,      # częstotliwość próbek
        channels=1,                  # 1 znaczy mono nagranie
        dtype="int16")               # typ danych dla nagranych próbek
        sd.wait()  # czekanie na zakończenie nagrywania

        wav.write("output.wav", sample_rate, recording)
        print("Nagrywanie zakończone, trwa rozpoznawanie...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="pl-PL")
            recognized = recognized.lower()
            print("Powiedziałeś:", text)
            translator = Translator()
            translated = translator.translate(a, dest=lang)

        if translated == text:
            print("Powiedziałeś:", text)
            print('dobra odpowiedź ,dostajesz jeden punkt')
            score + 1
            print("liczba twoich punktów", score )
        else:
            print("Powiedziałeś:", text)
            print("źle porawnie jest",a)
            print('masz',errors "/3 błędy")



else:
    print('niepoprawny wybór')-
    poziom = input("wybierz ponownie poziom trudności łatwy|średni|trudny")