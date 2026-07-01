import json
import os
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "hlp"
CONFIG_FILE = CONFIG_DIR / "config.json"

DEFAULTS = {
    "api_key": "",
    "model": "deepseek-chat",
    "base_url": "https://api.deepseek.com",
}

VALID_KEYS = set(DEFAULTS.keys())


def _ensure_dir():
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)


def load():
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            stored = json.load(f)
        cfg = {**DEFAULTS, **stored}
    else:
        cfg = dict(DEFAULTS)
    env_key = os.environ.get("DEEPSEEK_API_KEY")
    if env_key:
        cfg["api_key"] = env_key
    return cfg


def save(cfg):
    _ensure_dir()
    with open(CONFIG_FILE, "w") as f:
        json.dump(cfg, f, indent=2)


def set_value(key, value):
    if key not in VALID_KEYS:
        print(f"Unknown key: {key}")
        print(f"Valid keys: {', '.join(sorted(VALID_KEYS))}")
        return False
    cfg = load()
    cfg[key] = value
    save(cfg)
    if key == "api_key":
        value = _mask(value)
    print(f"Set {key} = {value}")
    return True


def show():
    cfg = load()
    print("HLP Configuration")
    print(f"  Config file: {CONFIG_FILE}")
    print()
    for k, v in cfg.items():
        display = _mask(v) if k == "api_key" else v
        print(f"  {k}: {display}")


def reset():
    save(dict(DEFAULTS))
    print("Config reset to defaults.")


def _mask(val):
    if not val:
        return "(not set)"
    if len(val) <= 8:
        return "****"
    return val[:4] + "****" + val[-4:]
