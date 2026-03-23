import os
from dotenv import load_dotenv
load_dotenv()

LANGSMITH_API_KEY = os.environ['LANGSMITH_API_KEY']
OPENAI_API_KEY = os.environ['OPENAI_API_KEY']
OPENAI_MODEL_NAME = os.environ['OPENAI_MODEL_NAME']
LOCAL_MODEL_NAME = os.environ['LOCAL_MODEL_NAME']

