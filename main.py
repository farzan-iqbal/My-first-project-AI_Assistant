import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musiclibrary
from google import genai
client = genai.Client(api_key="AIzaSyCUcXuoH2Kwpzba1GUnfgNHCk2Lg1Y9ffA") 

#pip install pocketsphinx

r = sr.Recognizer()
engine = pyttsx3.init()
engine.startLoop(False)

def speak(text):
    try:
        engine.say(text)
        # engine.runAndWait()
        # time.sleep(0.3)
        engine.iterate()
    except Exception as e:
        print(f"the error is {e}")

def aiproccess(command):
   
    completion = client.models.generate_content(
        model="gemini-2.5-flash",
        config=dict(
            system_instruction="you are a virtual assistant name jarvis skilled in general tasks like Alexa and Google." \
            " Give **short, concise answers** only."
        ),
        contents= command 
    ) 
   
    return completion.text

def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open twitter" in c.lower() or "open x" in c.lower():
        webbrowser.open("https://twitter.com")
    elif "open whatsapp" in c.lower():
        webbrowser.open("https://web.whatsapp.com")
    elif "open snapchat" in c.lower():
        webbrowser.open("https://snapchat.com")
    elif "open pinterest" in c.lower():
        webbrowser.open("https://pinterest.com")
    elif "open reddit" in c.lower():
        webbrowser.open("https://reddit.com")
    elif "open quora" in c.lower():
        webbrowser.open("https://quora.com")
    elif "open discord" in c.lower():
        webbrowser.open("https://discord.com")
    elif "open telegram" in c.lower():
        webbrowser.open("https://web.telegram.org")
    elif "open gmail" in c.lower():
        webbrowser.open("https://mail.google.com")
    elif "open outlook" in c.lower():
        webbrowser.open("https://outlook.com")
    elif "open yahoo mail" in c.lower():
        webbrowser.open("https://mail.yahoo.com")
    elif "open netflix" in c.lower():
        webbrowser.open("https://netflix.com")
    elif "open hotstar" in c.lower():
        webbrowser.open("https://hotstar.com")
    elif "open prime video" in c.lower():
        webbrowser.open("https://primevideo.com")
    elif "open disney plus" in c.lower():
        webbrowser.open("https://disneyplus.com")
    elif "open crunchyroll" in c.lower():
        webbrowser.open("https://www.crunchyroll.com")
    elif "open gogoanime" in c.lower():
        webbrowser.open("https://gogoanime.hu")
    elif "open 9anime" in c.lower():
        webbrowser.open("https://9anime.id")
    elif "open funimation" in c.lower():
        webbrowser.open("https://www.funimation.com")
    elif "open animelab" in c.lower():
        webbrowser.open("https://www.animelab.com")
    elif "open aniwatch" in c.lower():
        webbrowser.open("https://aniwatch.to")
    elif "open spotify" in c.lower():
        webbrowser.open("https://spotify.com")
    elif "open soundcloud" in c.lower():
        webbrowser.open("https://soundcloud.com")
    elif "open apple music" in c.lower():
        webbrowser.open("https://music.apple.com")
    elif "open gaana" in c.lower():
        webbrowser.open("https://gaana.com")
    elif "open amazon" in c.lower():
        webbrowser.open("https://amazon.com")
    elif "open flipkart" in c.lower():
        webbrowser.open("https://meesho.com")
    elif "open ebay" in c.lower():
        webbrowser.open("https://ebay.com")
    elif "open aliexpress" in c.lower():
        webbrowser.open("https://aliexpress.com")
    elif "open shein" in c.lower():
        webbrowser.open("https://shein.com")
    elif "open zomato" in c.lower():
        webbrowser.open("https://zomato.com")
    elif "open swiggy" in c.lower():
        webbrowser.open("https://swiggy.com")
    elif "open uber eats" in c.lower():
        webbrowser.open("https://ubereats.com")
    elif "open chatgpt" in c.lower():
        webbrowser.open("https://chat.openai.com")
    elif "open perplexity" in c.lower():
        webbrowser.open("https://perplexity.ai")
    elif "open midjourney" in c.lower():
        webbrowser.open("https://www.midjourney.com")
    elif "open stable diffusion" in c.lower():
        webbrowser.open("https://stability.ai")
    elif "open runway" in c.lower():
        webbrowser.open("https://runwayml.com")
    elif "open bard" in c.lower() or "open gemini" in c.lower():
        webbrowser.open("https://gemini.google.com")
    elif "open copilot" in c.lower():
        webbrowser.open("https://copilot.microsoft.com")
    elif "open huggingface" in c.lower():
        webbrowser.open("https://huggingface.co")
    elif "open canva" in c.lower():
        webbrowser.open("https://canva.com")
    elif "open notion" in c.lower():
        webbrowser.open("https://notion.so")
    elif "open figma" in c.lower():
        webbrowser.open("https://figma.com")
    elif "open github" in c.lower():
        webbrowser.open("https://github.com")
    elif "open gitlab" in c.lower():
        webbrowser.open("https://gitlab.com")
    elif "open stackoverflow" in c.lower():
        webbrowser.open("https://stackoverflow.com")
    elif "open coursera" in c.lower():
        webbrowser.open("https://coursera.org")
    elif "open udemy" in c.lower():
        webbrowser.open("https://udemy.com")
    elif "open khan academy" in c.lower():
        webbrowser.open("https://khanacademy.org")
    elif "open skillshare" in c.lower():
        webbrowser.open("https://skillshare.com")
    elif "open duolingo" in c.lower():
        webbrowser.open("https://duolingo.com")
    elif "open ted" in c.lower():
        webbrowser.open("https://ted.com")
    elif "open imdb" in c.lower():
        webbrowser.open("https://imdb.com")
    elif "open rottentomatoes" in c.lower():
        webbrowser.open("https://rottentomatoes.com")
    elif "open letterboxd" in c.lower():
        webbrowser.open("https://letterboxd.com")
    elif "open cricbuzz" in c.lower():
        webbrowser.open("https://cricbuzz.com")
    elif "open espn" in c.lower():
        webbrowser.open("https://espn.com")
    elif "open fifa" in c.lower():
        webbrowser.open("https://www.fifa.com")
    elif "open twitch" in c.lower():
        webbrowser.open("https://twitch.tv")
    elif "open steam" in c.lower():
        webbrowser.open("https://store.steampowered.com")
    elif "open epic games" in c.lower():
        webbrowser.open("https://epicgames.com")
    elif "open roblox" in c.lower():
        webbrowser.open("https://roblox.com")
    elif "open minecraft" in c.lower():
        webbrowser.open("https://minecraft.net")
    elif "open bbc" in c.lower():
        webbrowser.open("https://bbc.com")
    elif "open cnn" in c.lower():
        webbrowser.open("https://cnn.com")
    elif "open ndtv" in c.lower():
        webbrowser.open("https://ndtv.com")
    elif "open financial times" in c.lower():
        webbrowser.open("https://ft.com")
    elif "open forbes" in c.lower():
        webbrowser.open("https://forbes.com")
    elif "open bloomberg" in c.lower():
        webbrowser.open("https://bloomberg.com")
    elif "open business insider" in c.lower():
        webbrowser.open("https://businessinsider.com")
    elif "open medium" in c.lower():
        webbrowser.open("https://medium.com")
    elif "open wordpress" in c.lower():
        webbrowser.open("https://wordpress.com")
    elif "open tumblr" in c.lower():
        webbrowser.open("https://tumblr.com")
    elif "open weebly" in c.lower():
        webbrowser.open("https://weebly.com")
        
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]    
        webbrowser.open(link) 
    
    else:
        output = aiproccess(c)
        speak (output)
        

if __name__ == "__main__":
    speak("Initializing Jarvis.....")

    while True:
        # listen for the wake word "jarvis"    
        # obtain audio from the microphone
      
        # recognize speech using Sphinx
        print("recognizing....")
        try:
            with sr.Microphone() as source:
                print("listening")
                audio = r.listen(source, timeout=3, phrase_time_limit=10)
                command = r.recognize_google(audio, language='en-us')
                print(command)
            if "jarvis" in command.lower():
                speak("yes what can i do for you")

                #listen for command 
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio, language='en-us')
                    print(command)
                    processcommand(command)
        except Exception as e:
            print("Error; {0}".format(e))
