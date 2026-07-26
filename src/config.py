import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    API_KEY = os.getenv("TIGER_API_KEY")

    BASE_URL = os.getenv("TIGER_BASE_URL")

    MODEL_NAME = os.getenv("TIGER_MODEL")

    DEFAULT_YEAR = 2025