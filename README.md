# cmdhlp

Translate or explain command-line help text using DeepSeek AI.

Package name: `cmdhlp` | Command: `hlp`

## Install

```bash
pip install cmdhlp
# or
pipx install cmdhlp
```

## Quick Start

```bash
# 1. Set your DeepSeek API key
hlp config set api_key sk-your-key-here

# 2. Register shell shortcuts (optional)
hlp init
source ~/.zshrc  # or restart your terminal

# 3. Use it
nvm --help | hlp trans    # Translate help text to Chinese
nvm --help | hlp expl     # Explain the command in Chinese

# With shortcuts (after hlp init):
nvm --help | TT           # Same as hlp trans
nvm --help | EE           # Same as hlp expl
```

## Commands

| Command | Description |
|---|---|
| `hlp trans` | Translate piped help text to Chinese |
| `hlp expl` | Explain piped help text in Chinese |
| `hlp config set <key> <value>` | Set config (api_key, model, base_url) |
| `hlp config show` | Show current config |
| `hlp config reset` | Reset config to defaults |
| `hlp init` | Register shell shortcuts (TT, EE) |
| `hlp uninit` | Remove shell shortcuts |

## Configuration

Config file: `~/.config/hlp/config.json`

| Key | Default | Description |
|---|---|---|
| `api_key` | (empty) | DeepSeek API key |
| `model` | `deepseek-chat` | Model name |
| `base_url` | `https://api.deepseek.com` | API base URL |

Environment variable `DEEPSEEK_API_KEY` overrides config file.

## License

AGPL-3.0
