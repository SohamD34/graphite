import warnings
warnings.filterwarnings('ignore')
from dotenv import load_dotenv 
import os
import time
import random
from crewai_tools import YoutubeVideoSearchTool
from typing import Type
from pydantic import BaseModel, Field

load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')


yt_tool = YoutubeVideoSearchTool()