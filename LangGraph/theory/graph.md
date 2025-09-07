## Graph

A graph is a overarching structure that  maps out how different tasks (nodes) are connected and executed.
It visually represents the workflow, showing the sequence and conditional paths between various operations.


## Nodes

Individual functions or operations that perform specific tasks within the graph.
Each node receives input (often the current state), processes it, and produces an output or an updated state.

Analogy - an assembly line platforms


## Edges

Connections between nodes that determine the flow of execution.
They tell which node should be executed next after the current one completes its task.

Analogy - train tracks between stations (nodes)

### Conditional Edges

Specialized edges that decide the next node to execute based on specific conditions or logic applied to the current state.

Analogy - traffic lights - Green (GO), Red (STOP), Yellow (SLOW DOWN)