from src.config import Config

print("=" * 50)

print("API Key Loaded :", Config.API_KEY is not None)

print("Base URL :", Config.BASE_URL)

print("Model :", Config.MODEL_NAME)

print("Default Year :", Config.DEFAULT_YEAR)

print("=" * 50)