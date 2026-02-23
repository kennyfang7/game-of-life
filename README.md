# Game of Life (Python)

A configurable implementation of Conway's Game of Life with a real-time **pygame UI** and a simple **terminal UI** fallback.

## Features

- Config-driven simulation (`config.py`)
- Customizable rules (Conway, HighLife, Seeds)
- Two neighborhood modes:
  - Moore (8 neighbors)
  - von Neumann (4 neighbors)
- Two boundary modes:
  - Wrap (toroidal world)
  - Dead edge (outside cells are dead)
- Interactive pygame controls for play/pause, stepping, drawing, clearing, and randomizing

## Project Structure

- `runner.py` - app entrypoint
- `config.py` - global settings and presets
- `grid.py` - grid storage and boundary behavior
- `engine.py` - simulation step logic
- `ui_pygame.py` - graphical interface
- `ui_terminal.py` - terminal fallback UI
- `requirements.txt` - Python dependencies

## Requirements

- Python 3.10+
- pygame (`pip install -r requirements.txt`)

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Run

```bash
python runner.py
```

## Pygame Controls

- `Space` - pause / unpause
- `N` - step once
- `R` - randomize grid
- `C` - clear grid
- `G` - toggle grid lines
- `+` / `-` - increase / decrease simulation speed
- `Mouse left drag` - draw live cells
- `Mouse right drag` - erase cells
- `Esc` or `Q` - quit

## Configuration

Edit `config.py` to tune:

- Grid size (`rows`, `cols`)
- Start state (`random_start`, `alive_prob`)
- Boundary mode (`WRAP`, `DEAD_EDGE`)
- Neighborhood (`MOORE`, `VON_NEUMANN`)
- Rule preset (`CONWAY`, `HIGHLIFE`, `SEEDS`)
- Runtime options (`tick_seconds`, `seed`, `max_steps`)

Example preset switch:

```python
RULE_PRESET = RulePreset.HIGHLIFE
```

## Notes

- The current default UI in config is pygame.
- `ui_terminal.py` can be used as a lightweight fallback if needed.
