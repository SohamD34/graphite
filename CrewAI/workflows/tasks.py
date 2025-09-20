import warnings
warnings.filterwarnings('ignore')
from crewai import Task
from agents import blog_researcher, blog_writer
from tools import yt_tool

# Define research_task using explicit arguments to avoid passing a dict (which causes the error)
research_task = Task(
    description = (
        "Identify the video {topic}.\n"
        "Get detailed information about the video from the channel."
    ),
    expected_output = "A comprehensive 3 paragraph long report based on the {topic} of video content.",
    tools = [yt_tool],
    agent = blog_researcher
)

write_task = Task(
    description = "Get the information from the YouTube channel on the topic - {topic}.",
    expected_output = "Summarize the information from the YouTube channel video on the topic {topic} and write a blog based on it.",
    agent = blog_writer,
    async_execution = False,
    output_file = 'new_blog_post.md',
    tools = [yt_tool]
)