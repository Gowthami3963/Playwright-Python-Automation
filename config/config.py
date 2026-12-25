import os
from dotenv import load_dotenv

# Load application settings from .env
load_dotenv()

BASE_URL = os.getenv("BASE_URL")
APP_USERNAME = os.getenv("APP_USERNAME")
APP_PASSWORD = os.getenv("APP_PASSWORD")
