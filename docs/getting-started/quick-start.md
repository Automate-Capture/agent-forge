# Quick Start

This page runs the loop that ships in the repository and then shows the same loop in your own code. All three modules are in the repository root: `agent.py` (the agent), `environment.py` (the world) and `main.py` (the loop). Install steps are on the [Installation](installation.md) page.

## Run the example

```bash
python main.py
```

It prints the state before and after each of ten steps, then `✓ Agent completed 10 steps successfully.` The agent starts at cell (2, 2) of the 5x5 grid. The actions it chooses are:

`left, left, collect, up, up, collect, right, right, right, right`

After step 10, 3 of the 5 items remain. The agent is deterministic, so every run prints the same thing.

## The same loop in your own code

```python
from agent import ReasoningAgent
from environment import SimpleGridWorld

env = SimpleGridWorld(agent_pos=(2, 2), num_items=5)
agent = ReasoningAgent(start_position=(2, 2))

for step in range(10):
    agent.observe(env.get_state())
    action = agent.think()
    agent.act(action, env)

print(env.get_state()["items_remaining"])   # 3
print(agent.action_history)
```

Run it from the repository root so the imports resolve.

## Change the agent

`ReasoningAgent.think()` is the part to replace. It reads the stored observation (`self.observations`) and returns one of `"up"`, `"down"`, `"left"`, `"right"`, `"collect"` or `"wait"`. A subclass that overrides `think()` works with the same `observe()` and `act()`:

```python
from agent import ReasoningAgent


class LeftThenWait(ReasoningAgent):
    def think(self):
        return "left" if self.position[1] > 0 else "wait"
```

## One thing to know

The agent keeps its own position and passes it to the environment on every call. `env.get_state()["agent_position"]` is therefore always the starting position and does not follow the agent. Read `agent.position` for the current cell.
