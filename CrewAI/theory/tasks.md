# Tasks
A specific assignment to be completed by an agent.
It provides all necessary details for execution - description, the agent responsible, and the tools to be used.

Tasks can be collaborative - requiring multiple agents to work together.This is managed by task properties and orchestrated using the Crew's process.



```python
from crewai import Task

summarize_ai_news = Task(
    description="Find and summarize today's top AI news with links.",
    agent=researcher,
    expected_output="5 bullet points with one-line summaries and source URLs.",
)


@task
def summarize(self) -> Task:
    return Task{
        config = self.tasks_config['summarize_news'],
    }
```

