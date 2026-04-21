import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass


API_KEY = os.getenv("API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "mock-model")
EVALUATOR_MODEL_NAME = os.getenv("EVALUATOR_MODEL_NAME", MODEL_NAME)
BASE_URL = os.getenv("BASE_URL", "https://api.openai.com/v1")
RANDOM_SEED = int(os.getenv("RANDOM_SEED", "7"))

# TODO: Load configuration from environment variables or a .env file.
# TODO: Add endpoint and timeout configuration for real API calls.
