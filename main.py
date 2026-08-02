import os
from  pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from .extracter import extracter

load_dotenv()

my_api_key = os.getenv('groq_api_key')
if not my_api_key:
    raise ValueError('Could not find Groq API Key')

client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"

path = input('Enter your file path: ').strip().strip("'\"")
data = extracter(path)
print(data)