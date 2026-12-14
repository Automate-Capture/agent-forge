# API Reference

Everything below is in the repository root and is imported by module name (`from agent import ReasoningAgent`). The signatures are those in the code.

## `agent.py`

### `ReasoningAgent(start_position=(2, 2))`

Places the agent at a `(row, col)` cell. Fields: `position`, `observations` (dict, empty at first) and `action_history` (list of actions taken).

| Method | What it does |
|---|---|
| `observe(observation_dict)` | Stores the dict from `env.get_state()` in `self.observations`. |
| `think() -> str` | Returns `"up"`, `"down"`, `"left"`, `"right"`, `"collect"` or `"wait"` from the stored observation. Needs a prior `observe()` call: with no grid stored it fails. |
| `act(action, environment)` | Calls `environment.step(action, self.position)`, moves `position` if a directional move succeeded, and appends the action to `action_history`. Raises `ValueError` for an unknown action. |

```python
from agent import ReasoningAgent
from environment import SimpleGridWorld

env = SimpleGridWorld(agent_pos=(2, 2), num_items=5)
agent = ReasoningAgent(start_position=(2, 2))

agent.observe(env.get_state())
print(agent.think())          # left
agent.act("left", env)
print(agent.position)         # (2, 1)
```

## `environment.py`

### `SimpleGridWorld(agent_pos=(2, 2), num_items=5)`

A 5x5 grid. Items are placed at `(0,0)`, `(0,4)`, `(2,0)`, `(4,0)`, `(4,4)` in that order, skipping `agent_pos`, up to `num_items`.

| Method | What it does |
|---|---|
| `step(action, agent_pos) -> bool` | `True` if the action worked (in-bounds move, collect on an item, or wait), `False` otherwise. Each success adds one to `step_count`. A collect removes the item and lowers the item count. |
| `get_state() -> dict` | `agent_position` (the position given at construction, not the agent's current one), `grid` (1 where an item is), `items_remaining`, `step_count`. |
| `is_valid_position(pos) -> bool` | Whether `pos` is inside the 5x5 grid. |

## `main.py`

### `main() -> int`

Runs the ten-step loop described in [Quick Start](getting-started/quick-start.md), prints each state and action, and returns 0. It takes no arguments. Run it with `python main.py`.
