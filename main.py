import os
from  pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from extracter import extracter
import json

load_dotenv()

my_api_key = os.getenv('groq_api_key')
if not my_api_key:
    raise ValueError('Could not find Groq API Key')

client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"

resume_path = input('Enter your Candidate Resume file path: ').strip().strip("'\"")
resume_data = extracter(resume_path)

jd_path = input('Enter your JD file path: ').strip().strip("'\"")
jd_data = extracter(jd_path)

class Ticket(BaseModel):
    match_score: int

response_format = {"type": "json_object"}

system_prompt = {
    'role': 'system',
    'content': 'I will provide you a job description and Candidate Resume data. Compare them on skills, experience, and projects, and return only a JSON object with a "match_score" field (integer 0-100).'
}

message = {
    'role': 'user',
    'content': f'This is my resume data -- {resume_data} and job description -- {jd_data}. Match each other with skills, experience and project and return me a match score.'
}

messages = [system_prompt, message]
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
result = json.loads(response.choices[0].message.content)
print("Match Score : ",result["match_score"])
