# CrewAI Agents
In CrewAI, agents are the core building blocks that perform tasks.

## Attributes - 

### 1. role
The role of the agent - what do you want the agent to do.

### 2. goal
The ultimate objective of the agent

### 3. backstory
The backstory of the agent, gives more context to the agent about the role and the goal.

### 4. LLM
YOu can choose the language model taht runs in the background of the agent.

### 5. function_calling_llm
The language model used for tool calling

### 6. allow_code_execution
Enables code execution for the agent - default is false.

### 7. memory
Boolean - whether the agent should remember the conversation history.

### 8. verbose
Boolean - whether the agent should print the output to what the agentis doing behind the scenes

### 9. tools
Tools that the agent can use to perform tasks - SearchTools, GitHub Tools, etc.

```python
from crewai import Agent

# Custom define all parameters
agent = Agent(
    role = 'Data Analyst',
    goal = 'Extract actionable insights',
    backstory = """You are a dataanalyst at a large company.""",
    tools = [tool1, tool2],
    verbose = True,
    memory = True,
    allow_code_execution = True,
    function_calling_llm = 'gpt-4o-mini',
    llm = 'gpt-4o-mini'
)

# Use a config file
@agent
def call(self) -> Agent:
    return Agent(
        config = self.agents_config['data_analyst']
    )
```

