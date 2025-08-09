import os
import time
import webbrowser
import pyttsx3
import speech_recognition as sr
import requests
from datetime import datetime

class XebecAI:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 175)
        self.engine.setProperty('voice', 'com.apple.speech.synthesis.voice.kyoko')  # Male voice
        self.news_api = "29139c382596476a8a52683521bd5935"  # আপনার NewsAPI Key

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source)
            try:
                return r.recognize_google(audio).lower()
            except:
                return ""

    def get_news(self):
        url = f"https://newsapi.org/v2/top-headlines?apiKey={self.news_api}&country=us"
        response = requests.get(url).json()
        for article in response['articles'][:5]:
            self.speak(article['title'])

    def run(self):
        self.speak("Xebec AI Activated. How can I help?")
        while True:
            command = self.listen()
            if "news" in command:
                self.speak("Fetching latest news")
                self.get_news()
            elif "exit" in command:
                self.speak("Goodbye!")
                break

if __name__ == "__main__":
    ai = XebecAI()
    ai.run()
