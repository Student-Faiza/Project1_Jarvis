# 🤖 Jarvis – Python Voice Assistant

Jarvis is a voice-controlled personal assistant built in Python. It listens to voice commands, responds using speech, and can answer general questions using Google's Gemini AI.

##  Features

- 🎤 Voice input (Speech-to-Text)
- 🔊 Voice output (Text-to-Speech)
- 🧠 AI-powered question answering (Gemini API)
- 🕒 Tells current time and date
- 😂 Tells jokes
- 🌐 Opens websites (YouTube, Google, GitHub, Gmail)
- 👋 Exits on voice command

## Built With

- Python 3.13
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) – converts speech to text
- [pyttsx3](https://pypi.org/project/pyttsx3/) – converts text to speech
- [google-genai](https://pypi.org/project/google-genai/) – Gemini AI integration
- [PyAudio](https://pypi.org/project/PyAudio/) – microphone access

## Project Structure
Project1_Jarvis/

├── jarvis.py     # Main entry point — runs the assistant loop

├── brain.py      # Handles AI responses via Gemini API

├── skills.py     # Time, date, jokes, and website-opening functions

├── voice.py      # Speech-to-text and text-to-speech functions

└── README.md

##  How to Run

1. Clone this repository
git clone https://github.com/Student-Faiza/Project1_Jarvis.git

2. Install dependencies
pip install SpeechRecognition pyttsx3 google-genai pyaudio requests

3. Add your Gemini API key in `brain.py`
```python
   client = genai.Client(api_key="YOUR_GEMINI_API_KEY")
```
   Get a free key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

4. Run the assistant
python jarvis.py

## 🗣️ Example Commands

| Say this | Jarvis does |
|---|---|
| "Hello" | Greets you |
| "What time is it" | Tells the current time |
| "What is the date" | Tells today's date |
| "Tell me a joke" | Tells a joke |
| "Open YouTube" | Opens YouTube in browser |
| "What is machine learning" | Answers using Gemini AI |
| "Goodbye" | Exits the assistant |

##  Future Improvements

- Add a wake word ("Hey Jarvis") instead of always listening
- Add weather feature using OpenWeatherMap API
- Build a simple GUI version

## 👤 Author

Faiza – CS Student