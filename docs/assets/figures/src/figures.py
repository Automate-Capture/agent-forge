"""Figures for the README. Run: python3 figures.py (writes into the parent folder)."""

from pathlib import Path

from figkit import Fig

OUT = Path(__file__).resolve().parent.parent


def loop() -> Fig:
    f = Fig(
        760, 330,
        "The loop in AgentForge: SimpleGridWorld gives its state to ReasoningAgent, which "
        "observes it, thinks by choosing a move toward the nearest item, and acts by calling "
        "the environment. Run from the middle of a 5 by 5 grid, the first six steps are left, "
        "left, collect, up, up, collect, which leaves three items of five.",
    )
    f.tag(24, 22, "The loop")
    f.box(24, 40, 230, 64, "SimpleGridWorld", "5x5 grid, items at fixed cells", mono=False, id="env")
    f.box(506, 40, 230, 64, "ReasoningAgent", "think(): go to the nearest item", kind="accent", id="ag")
    f.arrow((254, 62), (506, 62), "get_state() -> observe(state)", _ends=("env", "ag"))
    f.arrow((506, 86), (254, 86), "think() -> act(action, env) -> env.step()", _ends=("env", "ag"))
    f.tag(24, 150, "Steps 0 to 5 from the middle cell (2, 2), as printed by this code")
    acts = ["left", "left", "collect", "up", "up", "collect"]
    pos = ["(2, 1)", "(2, 0)", "(2, 0)", "(1, 0)", "(0, 0)", "(0, 0)"]
    left = ["5", "5", "4", "4", "4", "3"]
    for i, (a, p, r) in enumerate(zip(acts, pos, left)):
        x = 24 + i * 120
        f.box(x, 164, 104, 40, a, kind="accent" if a == "collect" else "plain", id=f"s{i}")
        f.text(x + 52, 224, p, "ref", "middle")
        f.text(x + 52, 242, r + " items left", "note", "middle")
    f.text(24, 292, "No model and no learning: think() is a fixed rule that picks the nearest item.", "say")
    f.text(24, 312, "Ties go to the topmost, then leftmost, item.", "note")
    return f


if __name__ == "__main__":
    for name, fn in [("loop", loop)]:
        print(fn().save(OUT / name))
