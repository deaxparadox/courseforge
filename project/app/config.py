import os
from pathlib import Path
import sys

from dotenv import load_dotenv


load_dotenv(override=True)


BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent


sys.path.append(PROJECT_ROOT)


OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL_OPENAI_GPT_4_1 = os.getenv("OPENROUTER_MODEL", "openai/gpt-4.1")
OPENROUTER_MODEL_OPENAI_GPT_4O=os.getenv("OPENAI_MODEL", "openai/gpt-4o")
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
PINECONE_API_KEY=os.getenv("PINECONE_API_KEY")
DATABASE_URL=os.getenv("DATABASE_URL")
PINECONE_TOP_K=1
HISTORY_QUERY_LIMIT=3