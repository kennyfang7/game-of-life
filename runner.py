# runner.py
from config import CFG
from grid import Grid
from engine import Engine
from ui_pygame import PygameUI


def main():
    grid_cfg = CFG["grid"]
    rules_cfg = CFG["rules"]
    runtime_cfg = CFG["runtime"]
    ui_cfg = CFG["ui"]

    g = Grid(
        rows=grid_cfg["rows"],
        cols=grid_cfg["cols"],
        boundary=grid_cfg["boundary"].value,  # Enum -> string
    )

    def do_randomize():
        g.randomize(alive_prob=grid_cfg["alive_prob"], seed=runtime_cfg["seed"])

    def do_clear():
        g.clear()

    if grid_cfg["random_start"]:
        do_randomize()

    eng = Engine(
        grid=g,
        birth=rules_cfg["birth"],
        survive=rules_cfg["survive"],
        neighborhood=grid_cfg["neighborhood"].value,
    )

    # You can tweak these values freely:
    ui = PygameUI(
        grid=g,
        engine=eng,
        randomize_fn=do_randomize,
        clear_fn=do_clear,
        cell_size=14,     # change to 8 for bigger grids, 20 for chunkier cells
        margin=1,
        fps_cap=60,
        start_paused=False,
    )

    # Optional: initialize speed from config tick_seconds if you want
    # (tick_seconds ~ time per step)
    if runtime_cfg["tick_seconds"] > 0:
        ui.steps_per_second = 1.0 / runtime_cfg["tick_seconds"]

    ui.run()


if __name__ == "__main__":
    main()
