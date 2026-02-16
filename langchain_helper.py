from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

model = GoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=os.environ['API_SECRET'])

def pet_name_generator(animal_type):
    prompt = PromptTemplate(input_variables=['animal_type'], template="I have a {animal_type} pet and I want a cool name for it. Suggest me five cool names for my pet.")

    chain = prompt | model

    return chain.invoke({"animal_type": animal_type})