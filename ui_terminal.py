# ui_terminal.py
# Simple terminal UI for rendering + basic controls.
# Keeps UI separate from engine/grid so you can swap in pygame later.
# Fallback UI

import os
import time


class TerminalUI:
    def __init__(
        self,
        grid,
        engine,
        alive_char="█",
        dead_char=" ",
        clear_screen_each_frame=True,
        tick_seconds=0.10,
    ):
        self.grid = grid
        self.engine = engine
        self.alive_char = alive_char
        self.dead_char = dead_char
        self.clear_screen_each_frame = clear_screen_each_frame
        self.tick_seconds = tick_seconds

        # autoplay state (optional)
        self.autoplay = False

    def clear_screen(self):
        # Windows uses 'cls', mac/linux use 'clear'
        os.system("cls" if os.name == "nt" else "clear")

    def render(self):
        if self.clear_screen_each_frame:
            self.clear_screen()

        for row in self.grid.cells:
            print("".join(self.alive_char if x == 1 else self.dead_char for x in row))
        print()

        # small help line
        print("Enter=step | a=autoplay toggle | r=randomize | c=clear | q=quit")

    def run(self, randomize_fn=None, clear_fn=None):
        """
        randomize_fn: function to randomize the grid (so UI doesn't need config details)
        clear_fn: function to clear the grid
        """
        while True:
            self.render()

            if self.autoplay:
                # in autoplay, just step + sleep (no blocking input)
                self.engine.step()
                time.sleep(self.tick_seconds)

                # non-blocking input in pure stdlib is messy across OS,
                # so we keep autoplay "soft": user stops autoplay by pressing Ctrl+C,
                # or you can switch to pygame later for real-time controls.
                continue

            cmd = input("> ").strip().lower()

            if cmd == "q":
                break
            elif cmd == "a":
                self.autoplay = not self.autoplay
            elif cmd == "r":
                if randomize_fn:
                    randomize_fn()
                else:
                    # fallback: randomize with default prob
                    self.grid.randomize()
            elif cmd == "c":
                if clear_fn:
                    clear_fn()
                else:
                    self.grid.clear()
            else:
                # default: step once
                self.engine.step()
