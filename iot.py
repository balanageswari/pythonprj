import speech_recognition as sr
import pyttsx3

# Initialize voice engine
engine = pyttsx3.init()

# Device status
devices = {
    "light": False,
    "fan": False,
    "tv": False
}

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def execute_command(command):
    command = command.lower()

    if "turn on light" in command:
        devices["light"] = True
        speak("Light turned on")

    elif "turn off light" in command:
        devices["light"] = False
        speak("Light turned off")

    elif "turn on fan" in command:
        devices["fan"] = True
        speak("Fan turned on")

    elif "turn off fan" in command:
        devices["fan"] = False
        speak("Fan turned off")

    elif "turn on tv" in command:
        devices["tv"] = True
        speak("TV turned on")

    elif "turn off tv" in command:
        devices["tv"] = False
        speak("TV turned off")

    elif "status" in command:
        for device, state in devices.items():
            status = "ON" if state else "OFF"
            speak(f"{device} is {status}")

    elif "exit" in command:
        speak("Exiting smart home system")
        return False

    else:
        speak("Command not recognized")

    return True


recognizer = sr.Recognizer()

speak("Smart Home Voice Control Started")

while True:
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)

        print("Recognizing...")
        command = recognizer.recognize_google(audio)

        print("You said:", command)

        if not execute_command(command):
            break

    except sr.UnknownValueError:
        speak("Sorry, I could not understand")

    except sr.RequestError:
        speak("Internet connection issue")

    except Exception as e:
        print("Error:", e)
