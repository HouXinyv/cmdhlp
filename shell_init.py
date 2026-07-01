import os
import sys
from pathlib import Path

BEGIN_MARKER = "# >>> hlp >>>"
END_MARKER = "# <<< hlp <<<"

BLOCK_ZSH_BASH = """# >>> hlp >>>
alias TT='hlp trans'
alias EE='hlp expl'
# <<< hlp <<<"""

BLOCK_FISH = """# >>> hlp >>>
alias TT 'hlp trans'
alias EE 'hlp expl'
# <<< hlp <<<"""


def detect_shell():
    shell = os.environ.get("SHELL", "")
    basename = os.path.basename(shell)
    if basename in ("zsh", "bash", "fish"):
        return basename
    return None


def get_rc_file(shell):
    home = Path.home()
    if shell == "zsh":
        return home / ".zshrc"
    elif shell == "bash":
        bashrc = home / ".bashrc"
        profile = home / ".bash_profile"
        return bashrc if bashrc.exists() else profile
    elif shell == "fish":
        return home / ".config" / "fish" / "config.fish"
    return None


def get_block(shell):
    if shell in ("zsh", "bash"):
        return BLOCK_ZSH_BASH
    elif shell == "fish":
        return BLOCK_FISH
    return None


def has_block(rc_file):
    if not rc_file.exists():
        return False
    content = rc_file.read_text()
    return BEGIN_MARKER in content


def install(force=False):
    shell = detect_shell()
    if not shell:
        print("Unable to detect shell. Supported: zsh, bash, fish.")
        print("\nAdd these aliases manually:")
        print(BLOCK_ZSH_BASH)
        return False

    rc_file = get_rc_file(shell)
    if not rc_file:
        print(f"Cannot determine rc file for {shell}.")
        return False

    if has_block(rc_file):
        if not force:
            print(f"hlp shortcuts already exist in {rc_file}")
            print("Use 'hlp init --force' to overwrite.")
            return False
        uninstall()

    block = get_block(shell)
    rc_file.parent.mkdir(parents=True, exist_ok=True)

    with open(rc_file, "a") as f:
        f.write("\n" + block + "\n")

    print(f"Shortcuts registered in {rc_file}")
    print()
    print("  TT  →  hlp trans")
    print("  EE  →  hlp expl")
    print()
    print(f"Run: source {rc_file}")
    return True


def uninstall():
    shell = detect_shell()
    if not shell:
        print("Unable to detect shell.")
        return False

    rc_file = get_rc_file(shell)
    if not rc_file or not rc_file.exists():
        print("No rc file found.")
        return False

    content = rc_file.read_text()
    if BEGIN_MARKER not in content:
        print("No hlp shortcuts found.")
        return False

    lines = content.splitlines(keepends=True)
    new_lines = []
    inside = False
    for line in lines:
        if BEGIN_MARKER in line:
            inside = True
            continue
        if END_MARKER in line:
            inside = False
            continue
        if not inside:
            new_lines.append(line)

    result = "".join(new_lines).rstrip("\n") + "\n"
    rc_file.write_text(result)
    print(f"Shortcuts removed from {rc_file}")
    return True
