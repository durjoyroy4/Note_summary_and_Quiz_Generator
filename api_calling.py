from google import genai
from dotenv import load_dotenv
from gtts import gTTS
import io
import os


#loading the environment variable
load_dotenv()

my_api_key = os.environ.get("GEMINI_API_KEY")

#initializing a client
client = genai.Client(api_key = my_api_key)

# note generator  
def note_generator(images):
    prompt = "Summarize the picture in note format at max 100 words, make sure to add necessary markdown to differentiate difference"
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,prompt]
    )

    return response.text

def audio_generator(text):
    speech = gTTS(text,lang ='en',slow = False)

    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)

    return audio_buffer

def quiz_generator(images,difficulty):
    prompt = f"generate 3 quizes based on {difficulty} . Make sure to add markdown to differentiate the option"
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,prompt]
    )

    return response.text