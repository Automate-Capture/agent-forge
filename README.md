# AgentForge

AgentForge is a teaching example of the observe, think, act loop: about 200 lines of dependency-free Python in which a fixed-rule agent collects items on a 5x5 grid.

> **Status:** an experimental implementation from the Research Radar pipeline, run from source. There is no language model and no learning in it, and nothing here has been measured beyond the 22 unit tests in `test_agent.py`. Published code alone does not establish independent reproduction or production readiness.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Docs](https://img.shields.io/badge/docs-mkdocs-informational.svg)](https://automate-capture.github.io/agent-forge/)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/loop-dark.svg">
    <img src="docs/assets/figures/loop-light.svg" alt="The loop in AgentForge: SimpleGridWorld gives its state to ReasoningAgent, which observes it, thinks by choosing a move toward the nearest item, and acts by calling the environment. Run from the middle of a 5 by 5 grid, the first six steps are left, left, collect, up, up, collect, which leaves three items of five." width="780">
  </picture>
</p>

An agent, in the textbook sense, repeats three steps: it *observes* the state of its world, *thinks* about what to do, and *acts* on the world. AgentForge writes that loop out in two small classes so each step can be read and changed. `SimpleGridWorld` is the world: a 5x5 grid with items at fixed cells. `ReasoningAgent` is the agent: its `think()` is a fixed rule (collect if standing on an item, otherwise step toward the nearest one), not a learned or language-model policy. It is meant for readers who want a concrete starting point before moving to larger agent frameworks.

## Try it

Needs Python 3.10 or later and nothing else. The code is plain modules (`agent.py`, `environment.py`, `main.py`) in the repository root, not an installable package, so run it from a clone:

```bash
git clone https://github.com/Automate-Capture/agent-forge.git
cd agent-forge
python main.py
```

It prints the state and the chosen action for ten steps, then `Agent completed 10 steps successfully.` From the starting cell (2, 2) the actions are `left, left, collect, up, up, collect, right, right, right, right`, and 3 of the 5 items remain after step 10 (checked by running the code once).

The same loop in your own code:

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

## How it works

1. **Observe.** `env.get_state()` returns a dict with `agent_position`, `grid` (1 where an item is, 0 elsewhere), `items_remaining` and `step_count`. `agent.observe(state)` stores it.
2. **Think.** `agent.think()` returns one of `"up"`, `"down"`, `"left"`, `"right"`, `"collect"` or `"wait"`. It collects if its own position holds an item; otherwise it finds the item with the smallest Manhattan distance (ties: topmost, then leftmost) and moves along rows first, then columns. With no items left it waits. The same observation always gives the same action.
3. **Act.** `agent.act(action, env)` calls `env.step(action, position)`. The agent updates its own `position` only if the move was inside the grid, and appends the action to `action_history`. An unknown action raises `ValueError`.

One thing to know when reading the code: the agent keeps its own position, and the environment is told the position on each call. `env.get_state()["agent_position"]` is therefore always the starting position and does not follow the agent.

## Reference

### `ReasoningAgent` (`agent.py`)

- `ReasoningAgent(start_position=(2, 2))`: places the agent at a `(row, col)` cell.
- `observe(observation_dict)`: stores the dict from `env.get_state()` in `self.observations`.
- `think() -> str`: the action chosen from the stored observation.
- `act(action, environment)`: applies the action; fields `position` and `action_history`.

### `SimpleGridWorld` (`environment.py`)

- `SimpleGridWorld(agent_pos=(2, 2), num_items=5)`: items are placed at `(0,0)`, `(0,4)`, `(2,0)`, `(4,0)`, `(4,4)` in that order, skipping the agent's cell, up to `num_items`.
- `step(action, agent_pos) -> bool`: `True` if the action worked (in-bounds move, collect on an item, or wait), `False` otherwise. Each success adds one to `step_count`.
- `get_state() -> dict`: described above.
- `is_valid_position(pos) -> bool`: whether `pos` is inside the 5x5 grid.

### Tests

`test_agent.py` holds 22 pytest tests (`pip install pytest`, then `pytest`).

## Paper

The repository includes a short paper by the project author, [`paper/AgentForge-Young2026.pdf`](paper/AgentForge-Young2026.pdf) (LaTeX source in `paper/main.tex`), describing this teaching framework. It is not a replication of an earlier published method, and the repository records no benchmark results. The [documentation site](https://automate-capture.github.io/agent-forge/) has more prose on the same code.

## Contributing and licence

See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licence: [LICENSE](LICENSE).
