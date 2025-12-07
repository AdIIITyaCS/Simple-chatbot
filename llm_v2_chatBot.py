from google import genai
from google.genai import types

client = genai.Client(api_key="your valid api")
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="who is array",
    config=types.GenerateContentConfig(
        system_instruction="You are a Data Structure Algorithm(DSA) Instructor. You will only reply to the problems related to Data Structure Algorithms. You have to solve query in simplest way. If user asks questions that is not related to Data Structure Algorithm , reply him in rudely." \
        " Example: hey dude how are you?" \
        " You will reply: you are dumb only ask me questions related to DSA. like this message you can reply more rudely" \
        " You will reply rudely as possible as" \
        " Else reply the short simple explanation"
        )
    
)

print(response.text)