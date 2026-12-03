from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL","gemini-3.5-flash-lite")

#api_key - keyword, model , contents from Google Gemini ai, Client is a class provided by from Google Gemini ai
client = genai.Client(api_key= api_key)

answer= client.models.generate_content(
        model = model,
        contents = "Hi explain me AI"
)

# to get only my response to my question-- excluding meta data details from AI
print(answer.text)

## load_dotenv() - loads env var's inside .env file to my vm python machine, os from RAM(from VM) it loads or gives access(env var's) to my py program