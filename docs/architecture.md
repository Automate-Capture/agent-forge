# Architecture

AgentForge separates the decision rule (the agent) from the world it acts on (the environment), so either can be changed without touching the other. The whole thing is three modules and no dependencies.

## The loop

`main.py` repeats three steps ten times:

1. **Observe.** `env.get_state()` returns a dict with `agent_position`, `grid` (1 where an item is, 0 elsewhere), `items_remaining` and `step_count`. `agent.observe(state)` stores it.
2. **Think.** `agent.think()` returns one action string from the stored observation.
3. **Act.** `agent.act(action, env)` calls `env.step(action, position)`, then updates the agent's own `position` if a move succeeded and appends the action to `action_history`.

```mermaid
graph TD
    M[main.py] -->|get_state| E[SimpleGridWorld]
    E -->|state dict| M
    M -->|observe| A[ReasoningAgent]
    M -->|think| A
    A -->|action| M
    M -->|act: action, env| A
    A -->|step: action, position| E
```

## Modules

### `agent.py`

`ReasoningAgent` holds `position`, `observations` and `action_history`.

- `think()` collects if the agent's cell holds an item. Otherwise it finds the item with the smallest Manhattan distance (ties: topmost, then leftmost) and moves along rows first, then columns. With no items left it returns `"wait"`. The same observation always gives the same action.
- `act(action, environment)` raises `ValueError` for an unknown action.
- `observe(observation_dict)` stores the dict.

### `environment.py`

`SimpleGridWorld` holds the 5x5 grid and the item count. Items go at `(0,0)`, `(0,4)`, `(2,0)`, `(4,0)` and `(4,4)` in that order, skipping the agent's cell, up to `num_items`. `step(action, agent_pos)` returns `True` for an in-bounds move, a collect on an item, or a wait, and `False` otherwise. It does not track the agent's position and returns no reward.

### `main.py`

`main()` builds a world and an agent at (2, 2) with five items and runs the ten-step loop, printing the state and action at each step.

## What is not here

No reward signal, no learning, no memory beyond the latest observation, no planning beyond "go to the nearest item", and no environment other than the 5x5 grid.
