# ui_pygame.py
# Pygame UI for Conway / Cellular Automata.
# Controls:
#   Space  = pause/unpause
#   N      = step once (when paused)
#   R      = randomize
#   C      = clear
#   Mouse  = left click/drag to draw alive, right click/drag to erase
#   +/-    = speed up / slow down
#   G      = toggle grid lines
#   Esc/Q  = quit

import pygame


class PygameUI:
    def __init__(
        self,
        grid,
        engine,
        randomize_fn=None,
        clear_fn=None,
        cell_size=14,
        margin=1,
        fps_cap=60,
        start_paused=False,
    ):
        self.grid = grid
        self.engine = engine
        self.randomize_fn = randomize_fn
        self.clear_fn = clear_fn

        self.cell_size = int(cell_size)
        self.margin = int(margin)
        self.fps_cap = int(fps_cap)

        self.paused = bool(start_paused)
        self.show_grid = True

        # simulation speed: steps per second
        self.steps_per_second = 10.0

        # mouse drawing mode
        self._mouse_drawing = False
        self._mouse_value = 1  # 1 draw alive, 0 erase

    def _window_size(self):
        w = self.grid.cols * (self.cell_size + self.margin) + self.margin
        h = self.grid.rows * (self.cell_size + self.margin) + self.margin
        return w, h

    def _cell_from_mouse(self, mx, my):
        stride = self.cell_size + self.margin
        c = (mx - self.margin) // stride
        r = (my - self.margin) // stride
        if 0 <= r < self.grid.rows and 0 <= c < self.grid.cols:
            return int(r), int(c)
        return None

    def _draw(self, screen):
        screen.fill((0, 0, 0))

        stride = self.cell_size + self.margin

        for r in range(self.grid.rows):
            for c in range(self.grid.cols):
                x = self.margin + c * stride
                y = self.margin + r * stride

                alive = self.grid.cells[r][c] == 1
                color = (230, 230, 230) if alive else (20, 20, 20)

                rect = pygame.Rect(x, y, self.cell_size, self.cell_size)
                pygame.draw.rect(screen, color, rect)

                if self.show_grid and self.margin > 0:
                    pygame.draw.rect(screen, (40, 40, 40), rect, 1)

    def _handle_key(self, key):
        if key in (pygame.K_ESCAPE, pygame.K_q):
            return "quit"

        if key == pygame.K_SPACE:
            self.paused = not self.paused

        elif key == pygame.K_n:
            # step once (best when paused)
            self.engine.step()

        elif key == pygame.K_r:
            if self.randomize_fn:
                self.randomize_fn()
            else:
                self.grid.randomize()

        elif key == pygame.K_c:
            if self.clear_fn:
                self.clear_fn()
            else:
                self.grid.clear()

        elif key == pygame.K_g:
            self.show_grid = not self.show_grid

        elif key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
            self.steps_per_second = min(240.0, self.steps_per_second * 1.25)

        elif key in (pygame.K_MINUS, pygame.K_KP_MINUS):
            self.steps_per_second = max(1.0, self.steps_per_second / 1.25)

        return None

    def _handle_mouse_down(self, button, pos):
        cell = self._cell_from_mouse(*pos)
        if cell is None:
            return

        r, c = cell

        # left draw alive, right erase
        if button == 1:
            self._mouse_drawing = True
            self._mouse_value = 1
            self.grid.set(r, c, 1)
        elif button == 3:
            self._mouse_drawing = True
            self._mouse_value = 0
            self.grid.set(r, c, 0)

    def _handle_mouse_up(self, button):
        if button in (1, 3):
            self._mouse_drawing = False

    def _handle_mouse_motion(self, pos):
        if not self._mouse_drawing:
            return
        cell = self._cell_from_mouse(*pos)
        if cell is None:
            return
        r, c = cell
        self.grid.set(r, c, self._mouse_value)

    def run(self):
        pygame.init()
        pygame.display.set_caption("Game of Life (pygame)")

        screen = pygame.display.set_mode(self._window_size())
        clock = pygame.time.Clock()

        # time accumulator to step simulation at steps_per_second
        acc = 0.0

        running = True
        while running:
            dt = clock.tick(self.fps_cap) / 1000.0  # seconds since last frame
            acc += dt

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    action = self._handle_key(event.key)
                    if action == "quit":
                        running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self._handle_mouse_down(event.button, event.pos)

                elif event.type == pygame.MOUSEBUTTONUP:
                    self._handle_mouse_up(event.button)

                elif event.type == pygame.MOUSEMOTION:
                    self._handle_mouse_motion(event.pos)

            # step the simulation when not paused
            if not self.paused:
                step_interval = 1.0 / self.steps_per_second
                while acc >= step_interval:
                    self.engine.step()
                    acc -= step_interval
            else:
                # don’t accumulate tons of "catch-up" steps while paused
                acc = min(acc, 0.2)

            self._draw(screen)
            pygame.display.flip()

        pygame.quit()
