"""
test/test_enregistrement_vocal.py
test_enregistrement_vocal.py a pour but de tester l'enregistrement du micro
"""

"""
test 1: utilise pathlib, sounddevice et scripy
source : https://thepythoncode.com
"""
from pathlib import Path
import sounddevice as sd
from scipy.io.wavfile import write


def record_microphone(output_path: str = "microphone.wav", seconds: int = 8, sample_rate: int = 16_000) -> Path:
    print(f"Recording for {seconds} seconds...")
    audio = sd.rec(int(seconds * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    write(output_path, sample_rate, audio)
    return Path(output_path)


"""
test 2: vosk-model-small-fr-0.22 
source: gpt / https://alphacephei.com/vosk
"""

import json
import queue

import sounddevice as sd
from vosk import Model, KaldiRecognizer

vocabulary = [
    "pythagore",
    "ouvre opera",
    "ouvre pycharm",
    "ouvre un nouveau bureau",
]


# Chargement du modèle français
model = Model("../models/vosk-model-small-fr-0.22")

# File d'attente pour les données audio
audio_queue = queue.Queue()


def audio_callback(indata, frames, time, status):
    """
    Fonction appelée automatiquement
    lorsqu'un nouveau bloc audio est disponible.
    """
    if status:
        print(status)

    audio_queue.put(bytes(indata))


# Création du moteur de reconnaissance
recognizer = KaldiRecognizer(model,
                             1600)


print("Parle dans ton microphone...")
print("Appuie sur Ctrl+C pour arrêter.")


try:
    # Ouverture du microphone
    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=audio_callback,
    ):

        while True:
            # Récupération d'un bloc audio
            data = audio_queue.get()

            # Traitement du son
            if recognizer.AcceptWaveform(data):

                # Phrase terminée
                result = json.loads(
                    recognizer.Result()
                )

                text = result.get("text", "")

                if text:
                    print("Texte :", text)

            else:
                # Résultat temporaire
                partial = json.loads(
                    recognizer.PartialResult()
                )

                text = partial.get("partial", "")

                if text:
                    print(
                        text,
                        end="\r",
                        flush=True
                    )

except KeyboardInterrupt:
    print("\nArrêt de la reconnaissance.")


"""
Test 3: PocketSphinx
source: gpt / 
"""

"""
import json
import queue

import sounddevice as sd
from vosk import Model, KaldiRecognizer


MODEL_PATH = "models/vosk-model-small-fr-0.22"
SAMPLE_RATE = 16000

audio_queue = queue.Queue()

model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)


def audio_callback(indata, frames, time, status):
    if status:
        print(status)

    audio_queue.put(bytes(indata))


print("Parle dans ton microphone...")
print("Appuie sur Ctrl+C pour arrêter.")

try:
    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=audio_callback,
    ):
        while True:
            audio_data = audio_queue.get()

            if recognizer.AcceptWaveform(audio_data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")

                if text:
                    print("Texte :", text)

except KeyboardInterrupt:
    print("\nArrêt.")
"""