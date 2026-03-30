import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

for i, v in enumerate(voices):
    print(f"{i}: {v.name}")
    print(f"   ID: {v.id}")
    print(f"   LANG: {v.languages}")

engine.setProperty('voice', voices[1].id)
engine.say("Testing voice one")
engine.runAndWait()