import warnings
warnings.filterwarnings('ignore')
from crewai import Agent
from pathlib import Path
from typing import Dict, Tuple
from tools import yt_tool 
import os
import yaml
from dotenv import load_dotenv


def read_yaml_key_values(file_path: str) -> Dict:
    with open(file_path, 'r') as f:
        data = yaml.safe_load(f)
    return data



load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
researcher_config = read_yaml_key_values('config/researcher.yaml')
writer_config = read_yaml_key_values('config/writer.yaml')


# Initialising agents

researcher_config['tools'] = [yt_tool]
writer_config['tools'] = [yt_tool]


blog_researcher = Agent(
    name = "Senior Blog Content Researcher",
    role = "YouTube Researcher and Blog Creator",
    goal = '''Get the relevant video content for video topic - {topic} - from the YouTube channnel''',
    verbose = True,
    memory = True,
    backstory = '''This agent is an expert in understanding videos in AI, Data Science, Machine Learning, Generative AI, summarizing material and providing suggestions based on it.''',
    allow_delegation = True
)

blog_writer = Agent(
    name = "Senior Blog Writer",
    role = "Writer",
    goal = '''Narrate compelling tech stories about the video - {topic} - from YouTube channel.''',
    verbose = True,
    memory = True,
    backstory = '''With a flair for simplifying complex topics, you craft engaging narratives that captivate and educate, bringing new discoveries to light in an accessible manner.'''
)

