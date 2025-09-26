from google import genai

client = genai.Client(api_key="AIzaSyCUcXuoH2Kwpzba1GUnfgNHCk2Lg1Y9ffA") 

completion = client.models.generate_content(
    model="gemini-2.5-flash",
    config=dict(
        system_instruction="you are a virtual assistant name jarvis skilled in general tasks like Alexa and Google"
    ),
    contents="what is coding" 
)

print(completion.text)