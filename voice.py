import speech_recognition as sr
import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)      # Speed of speech
engine.setProperty('volume', 1.0)    # Max volume


def speak(text):
    """
    Converts text to speech and prints it on screen.
    """
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def listen():
    """
    Listens to the microphone and converts speech into text.
    Returns an empty string if nothing is understood.
    """
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        # Adjusts for background noise before listening
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio)
            print(f"You: {command}")
            return command.lower()

        except sr.WaitTimeoutError:
            # No speech detected within timeout
            return ""

        except sr.UnknownValueError:
            # Speech was unclear/unrecognized
            return ""

        except sr.RequestError:
            # Google Speech API unavailable (no internet, etc.)
            speak("Speech service is unavailable.")
            return ""