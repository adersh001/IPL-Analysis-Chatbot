import google.generativeai as genai
import re
import os

API_KEY = os.getenv("GOOGLE_API_KEY")  # Load from environment variable
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


#API_KEY="AIzaSyCBqUapfPyxl32IEKuv4ddnWguW3ltdxSw"

def clean_code(response_text:str) ->str:
    cleaned = re.sub(r"```(python)?|```", "", response_text)
    return cleaned.strip()

def generate_code(question:str,columns:list):
    prompt = f""" you are a data expert. you are workingwith a pandas DAtaFrame with the following columns: {columns},
                    Answer the user's uestion by writing valid python code using pandas only,
                    Return only the code, and store the final result in a variable called 'result',
                    Question: {question} """
    response = model.generate_content(prompt)
    code = clean_code(response.text)
    return code