import os
from dotenv import load_dotenv

load_dotenv()

PYTHON_AI_PORT = int(os.getenv("PYTHON_AI_PORT", "8000"))
