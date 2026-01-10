# config.py
# Simple place to keep all your tweakable settings in one spot.
# The rest of the code can just import `CFG` and go.

from enum import Enum


# --- enums (fixed choices so you don't typo strings everywhere) ---
class UIType(str, Enum):
    TERMINAL = "terminal"
    PYGAME = "pygame"          # for later
    MATPLOTLIB = "matplotlib"  # for later
    NONE = "none"              # headless/testing


class BoundaryMode(str, Enum):
    DEAD_EDGE = "dead_edge"  # outside grid = dead
    WRAP = "wrap"            # torus (wrap around)


class NeighborhoodType(str, Enum):
    MOORE = "moore"           # 8 neighbors (standard GoL)
    VON_NEUMANN = "von_neumann"  # 4 neighbors


class RulePreset(str, Enum):
    CONWAY = "conway"       # B3/S23
    HIGHLIFE = "highlife"   # B36/S23
    SEEDS = "seeds"         # B2/S


# --- helpers ---
def preset_to_rules(preset: RulePreset):
    """Return (birth_counts, survive_counts) for a preset."""
    if preset == RulePreset.CONWAY:
        return (3,), (2, 3)
    if preset == RulePreset.HIGHLIFE:
        return (3, 6), (2, 3)
    if preset == RulePreset.SEEDS:
        return (2,), ()
    raise ValueError(f"Unknown RulePreset: {preset}")


def validate_cfg(cfg: dict) -> None:
    """Basic sanity checks (keep it simple)."""
    rows = cfg["grid"]["rows"]
    cols = cfg["grid"]["cols"]
    alive_prob = cfg["grid"]["alive_prob"]
    tick = cfg["runtime"]["tick_seconds"]
    max_steps = cfg["runtime"]["max_steps"]

    if rows <= 0 or cols <= 0:
        raise ValueError("grid.rows and grid.cols must be > 0")
    if not (0.0 <= alive_prob <= 1.0):
        raise ValueError("grid.alive_prob must be between 0 and 1")
    if tick < 0:
        raise ValueError("runtime.tick_seconds must be >= 0")
    if max_steps is not None and max_steps <= 0:
        raise ValueError("runtime.max_steps must be > 0 or None")


# --- main config object ---
# edit these values as you like
RULE_PRESET = RulePreset.CONWAY
BIRTH, SURVIVE = preset_to_rules(RULE_PRESET)

CFG = {
    "meta": {
        "name": "Cellular Automata",
        "version": "0.1.0",
    },

    "grid": {
        "rows": 20,
        "cols": 40,
        "boundary": BoundaryMode.WRAP,
        "neighborhood": NeighborhoodType.MOORE,
        "random_start": True,
        "alive_prob": 0.30,   # used only if random_start = True
    },

    "rules": {
        "preset": RULE_PRESET,
        "birth": BIRTH,
        "survive": SURVIVE,
    },

    "runtime": {
        "tick_seconds": 0.10,  # mostly for autoplay/graphical UIs
        "max_steps": None,     # None = run until user quits
        "seed": None,          # set an int for reproducible randomness
    },

    "ui": {
        "type": UIType.PYGAME,
        "alive_char": "█",
        "dead_char": " ",
        "clear_screen_each_frame": True,
    },
}

validate_cfg(CFG)


# optional: quick way to override a few settings without rewriting the dict
def apply_overrides(overrides: dict) -> dict:
    """
    Example:
        cfg = apply_overrides({
            "grid": {"rows": 60, "cols": 120},
            "runtime": {"tick_seconds": 0.03}
        })
    """
    import copy

    new_cfg = copy.deepcopy(CFG)

    for section, vals in (overrides or {}).items():
        if section not in new_cfg or not isinstance(vals, dict):
            new_cfg[section] = vals
            continue
        new_cfg[section].update(vals)

    # if someone changed preset, recompute birth/survive
    if "rules" in (overrides or {}) and "preset" in overrides["rules"]:
        preset = new_cfg["rules"]["preset"]
        b, s = preset_to_rules(preset)
        new_cfg["rules"]["birth"] = b
        new_cfg["rules"]["survive"] = s

    validate_cfg(new_cfg)
    return new_cfg
