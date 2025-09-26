import speech_recognition as sr
import pyttsx3
def takeCommand():
    r = sr.Recognizer()
    engine = pyttsx3.init()

    with sr.Microphone() as source:

        print("Listening...")
        r.pause_threshold = .5
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-us')
        print("User said: {query}\n")
    
        

        # For Mac, If you face error related to "pyobjc" when running the `init()` method :
        # Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

        engine.say("I will speak this text")
        engine.runAndWait()

    except Exception as e:
        print(e)
        print("Unable to understand.")
        return "None"

    return query

test = takeCommand()
print(test)


from openai import OpenAI

client = OpenAI(
  api_key="sk-proj-YzX-VMtSrOchXGrd5uD9VwdALx4QJIBig5Y5klWo1qHFfpLTAfjBMnKLI0xo7dinmhh-zZBmIGT" \
  "3BlbkFJcfRWpIdmPYn6g1VIP1jYIBnGasTMe3NwhvFzFuVPO7USXenv4K-hgd37KxDUAKA11r4bwQOSIA",
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "you are a virtual assistant name jarvis  skilled  in general tasks like Alexa ang google"},
        {"role": "user", "content": "what is coding"}
    ]
)

print(completion.choices[0].message)