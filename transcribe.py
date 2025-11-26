"""transcribe.py - basic transcription using speech_recognition (offline example)
Install: pip install SpeechRecognition
For better accuracy connect to Google Speech API or other cloud ASR.
"""
import speech_recognition as sr
import sys

def transcribe_file(path):
    r = sr.Recognizer()
    with sr.AudioFile(path) as src:
        audio = r.record(src)
    try:
        text = r.recognize_google(audio)
        return text
    except Exception as e:
        return f"ERROR: {e}"

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python transcribe.py /path/to/audio.wav')
    else:
        print(transcribe_file(sys.argv[1]))
