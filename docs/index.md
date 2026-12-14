# AgentForge

AgentForge is a teaching example of the observe, think, act loop: about 200 lines of dependency-free Python in which a fixed-rule agent collects items on a 5x5 grid.

!!! note "Status"
    An experimental implementation from the Research Radar pipeline, run from source. There is no language model and no learning in it, and nothing here has been measured beyond the 22 unit tests in `test_agent.py`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/loop-dark.svg">
  <img src="assets/figures/loop-light.svg" alt="The loop in AgentForge: SimpleGridWorld gives its state to ReasoningAgent, which observes it, thinks by choosing a move toward the nearest item, and acts by calling the environment. Run from the middle of a 5 by 5 grid, the first six steps are left, left, collect, up, up, collect, which leaves three items of five." width="780">
</picture>

## What it is

An agent repeats three steps: it observes the state of its world, thinks about what to do, and acts on the world. AgentForge writes that loop out in two small classes so each step can be read and changed.

- `SimpleGridWorld` (`environment.py`) is the world: a 5x5 grid with items at fixed cells.
- `ReasoningAgent` (`agent.py`) is the agent. Its `think()` is a fixed rule: collect if standing on an item, otherwise step toward the nearest one. It is not a learned or language-model policy.
- `main.py` runs the loop for ten steps and prints each state and action.

## Run it

The code is three plain modules in the repository root, not an installable package. It needs Python 3.10 or later and nothing else.

```bash
git clone https://github.com/Automate-Capture/agent-forge.git
cd agent-forge
python main.py
```

See [Quick Start](getting-started/quick-start.md) for the output and for using the classes in your own code, [Architecture](architecture.md) for how the pieces fit, and [API Reference](reference.md) for every method.
