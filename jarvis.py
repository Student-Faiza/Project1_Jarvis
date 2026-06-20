from voice import speak, listen
from brain import ask_ai
from skills import get_time, get_date, get_weather, tell_joke, open_site

def process_command(command):
    if not command:
        return

    if command.strip() in ["hello", "hi", "hey"] or command.strip().startswith("hello jarvis") or command.strip() == "hey jarvis":
        speak("Hello! I'm Jarvis. How can I help you?")

    elif "time" in command:
        speak(get_time())

    elif "date" in command:
        speak(get_date())

    elif "weather" in command:
        speak(get_weather("Karachi"))

    elif "joke" in command:
        speak(tell_joke())

    elif "open" in command:
        result = open_site(command)
        if result:
            speak(result)
        else:
            speak("I don't know that site yet.")

    elif any(word in command for word in ["exit", "quit", "bye", "goodbye"]):
        speak("Goodbye! Have a great day.")
        return "EXIT"

    else:
        speak("Let me think...")
        response = ask_ai(command)
        speak(response)

def main():
    speak("Initializing Jarvis... All systems ready.")
    while True:
        command = listen()
        result = process_command(command)
        if result == "EXIT":
            break

if __name__ == "__main__":
    main()