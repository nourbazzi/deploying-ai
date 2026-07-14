"""
config.py

Centralizes environment/config loading and client creation for the assignment chatbot.
Mirrors the get_client() pattern you already used in Assignment 1, so the gateway/auth
behavior is consistent with what you've already tested and understand.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# --- Load environment variables from files ---
# The notebooks use Jupyter's `%dotenv` magic, which only works inside .ipynb cells.
# In a plain script we load the same files explicitly with python-dotenv instead.
# Your existing .env/.secrets already live in ./05_src/ (one level up from
# assignment_chat/), same as the notebooks use them -- so we point there instead
# of duplicating secrets into this subfolder.
_THIS_DIR = Path(__file__).resolve().parent
_SRC_DIR = _THIS_DIR.parent  # ./05_src/
load_dotenv(_SRC_DIR / ".env")
load_dotenv(_SRC_DIR / ".secrets")

# --- Environment variables ---
# USE_GATEWAY: if 'true', route requests through the course API gateway instead of
#   hitting OpenAI directly. Same flag name/behavior as Assignment 1.
# MODEL: which model to call. Defaults to gpt-4o-mini (course policy excludes GPT-5 family).
USE_GATEWAY = os.getenv('USE_GATEWAY', 'FALSE').upper() == 'TRUE'
MODEL = os.getenv('MODEL', 'gpt-4o-mini')

# Fixed gateway URL for the course; only used when USE_GATEWAY is True.
GATEWAY_URL = 'https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1'


def get_client(use_gateway: bool = USE_GATEWAY) -> OpenAI:
    """
    Returns an OpenAI client instance.

    If use_gateway is True, requests are routed through the course's API gateway,
    authenticated via the API_GATEWAY_KEY environment variable (loaded from .secrets).
    Otherwise, falls back to a standard OpenAI client (expects OPENAI_API_KEY).
    """
    if use_gateway:
        return OpenAI(
            base_url=GATEWAY_URL,
            api_key='any value',  # placeholder value; real auth happens via the header below
            default_headers={"x-api-key": os.getenv('API_GATEWAY_KEY')},
        )
    return OpenAI()