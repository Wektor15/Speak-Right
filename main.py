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
poziom = input("wybierz poziom trudności łatwy|średni|trudny: ")

translator = Translator()

if poziom == 'łatwy':
    while True:
        a = random.choice(words_by_level["łatwy"])  # ✔ poprawka
        print("Powiedz po angielsku:", a)

        # ✔ tłumaczenie PL → EN
        translated = translator.translate(a, src="pl", dest="en").text.lower()

        print("Mów teraz...")
        time.sleep(1)

        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16")
        sd.wait()

        wav.write("output.wav", sample_rate, recording)
        print("Nagrywanie zakończone, trwa rozpoznawanie...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-US")  # ✔ angielski
            text = text.lower()

            print("Powiedziałeś:", text)
            print("(poprawna odpowiedź:", translated, ")")  # debug

            # ✔ porównanie
            if translated in text:
                print('✅ dobra odpowiedź, dostajesz jeden punkt')
                score += 1
                print("liczba twoich punktów:", score)
            else:
                print("❌ źle, poprawnie jest:", translated)
                errors += 1
                print(f"masz {errors}/3 błędy")

            if errors >= max_errors:
                print("Koniec gry!")
                break

        except Exception as e:
            print("Błąd rozpoznawania:", e)

        except Exception:
            print("Problem z tłumaczeniem — pomijam słowo")
            continue

elif poziom == 'średni':
    while True:
        a = random.choice(words_by_level["średni"])  # ✔ poprawka
        print("Powiedz po angielsku:", a)

        # ✔ tłumaczenie PL → EN
        translated = translator.translate(a, src="pl", dest="en").text.lower()

        print("Mów teraz...")
        time.sleep(1)

        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16")
        sd.wait()

        wav.write("output.wav", sample_rate, recording)
        print("Nagrywanie zakończone, trwa rozpoznawanie...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-US")  # ✔ angielski
            text = text.lower()

            print("Powiedziałeś:", text)
            print("(poprawna odpowiedź:", translated, ")")  # debug

            # ✔ porównanie
            if translated in text:
                print('✅ dobra odpowiedź, dostajesz jeden punkt')
                score += 1
                print("liczba twoich punktów:", score)
            else:
                print("❌ źle, poprawnie jest:", translated)
                errors += 1
                print(f"masz {errors}/3 błędy")

            if errors >= max_errors:
                print("Koniec gry!")
                break

        except Exception as e:
            print("Błąd rozpoznawania:", e)

        except Exception:
            print("Problem z tłumaczeniem — pomijam słowo")
            continue
            
elif poziom == 'trudny':
    while True:
        a = random.choice(words_by_level["trudny"])  # ✔ poprawka
        print("Powiedz po angielsku:", a)

        # ✔ tłumaczenie PL → EN
        translated = translator.translate(a, src="pl", dest="en").text.lower()

        print("Mów teraz...")
        time.sleep(1)

        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16")
        sd.wait()

        wav.write("output.wav", sample_rate, recording)
        print("Nagrywanie zakończone, trwa rozpoznawanie...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-US")  # ✔ angielski
            text = text.lower()

            print("Powiedziałeś:", text)
            print("(poprawna odpowiedź:", translated, ")")  # debug

            # ✔ porównanie
            if translated in text:
                print('✅ dobra odpowiedź, dostajesz jeden punkt')
                score += 1
                print("liczba twoich punktów:", score)
            else:
                print("❌ źle, poprawnie jest:", translated)
                errors += 1
                print(f"masz {errors}/3 błędy")

            if errors >= max_errors:
                print("Koniec gry!")
                break

        except Exception as e:
            print("Błąd rozpoznawania:", e)

        except Exception:
            print("Problem z tłumaczeniem — pomijam słowo")
            continue

else:
    print('niepoprawny wybór')
    poziom = input("wybierz ponownie poziom trudności łatwy|średni|trudny: ")trudny")
