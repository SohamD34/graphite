# Crew

## Attributes

### 1. tasks
List of tasks assigned to the crew

### 2. agents
List of agents which are part of the crew

### 3. process
The process flow that the crew will follow (eg - sequential/parallel)

### 4. manager_agent
Manager sets a custom agent - manages the processing of the crew.

### 5. Verbose
The verbosity level during logging of the execution - default false.

### 6. planning 
Adds planning ability to the Crew. When activated before each Crew iteration, all the Crew data is sent to an AgentPlanner that will plan the tasks and this plan will be added to each of the Task Description.  


```python
from crewai import Crew

@crew
def crew(self) -> Crew:
    """ Creates a research crew """
    return Crew(
        agents = self.agents,
        tasks = self.tasks,
        process = Process.sequential,
        verbose = True,
    )

crew_output = crew.kickoff()
```

