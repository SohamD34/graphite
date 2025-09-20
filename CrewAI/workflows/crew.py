import warnings
warnings.filterwarnings('ignore')
from crewai import Crew, Process
from agents import *
from tools import *
from tasks import *
import os


load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

crew = Crew(
    agents = [blog_researcher, blog_writer],
    tasks = [research_task, write_task],
    process = Process.sequential,
    memory = True,
    cache = True,
    max_rpm = 100,
    share_crew = True
)


# Execution

result = crew.kickoff(inputs={'topic':'AI vs ML vs DL vs Data Science'})
print(result)