# app/config.py

import os
from dotenv import load_dotenv
load_dotenv()

AVIATIONSTACK_API_KEY = os.getenv("AVIATIONSTACK_API_KEY")

REDIS_URL = "redis://localhost:6379"