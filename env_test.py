import os
from dotenv import load_dotenv

load_dotenv()                      # reads the .env file
key = os.getenv("ANTHROPIC_API_KEY")
print("Key loaded:", key is not None)   # never print the key itself