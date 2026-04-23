import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv() 

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found. Check your .env file!")
    exit()

client = genai.Client(api_key=api_key)

# Google Search Tool
search_tool = types.Tool(
    google_search=types.GoogleSearch()
)


model_id = "gemini-2.5-flash"  

# Chat Session
chat = client.chats.create(
    model=model_id,
    config=types.GenerateContentConfig(
        tools=[search_tool],
        temperature=0.7
    )
)

def ask_gemini(user_input):
    try:
        response = chat.send_message(user_input)
        
        print(f"\nGemini: {response.text}")
        
        if response.candidates[0].grounding_metadata:
            metadata = response.candidates[0].grounding_metadata
            if metadata.search_entry_point:
                print("Sources: Grounded with Google Search")
                
    except Exception as e:
        print(f"Error: {e}")

print("--- Gemini AI Assistant (Type 'exit' to quit) ---")
while True:
    user_query = input("\nYou: ")
    if user_query.lower() in ['exit', 'quit']:
        break
    
    ask_gemini(user_query)