import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")
app_name = os.getenv("APP_NAME")

print(app_name)
print("API Key loaded:", bool(api_key))