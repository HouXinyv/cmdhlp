import re
import sys

RESET = "\033[0m"
DIM = "\033[90m"
BOLD = "\033[1m"
CYAN = "\033[36m"
YELLOW = "\033[33m"
GREEN = "\033[32m"
MAGENTA = "\033[35m"
WHITE = "\033[37m"
UNDERLINE = "\033[4m"


class TransLineRenderer:
    """Renders streaming translation with colored structural elements."""

    def __init__(self):
        self._line_buf = ""

    def feed(self, token):
        self._line_buf += token
        while "\n" in self._line_buf:
            line, self._line_buf = self._line_buf.split("\n", 1)
            self._render_line(line)
            sys.stdout.write("\n")
            sys.stdout.flush()

    def finish(self):
        if self._line_buf.strip():
            self._render_line(self._line_buf)
        sys.stdout.write(RESET + "\n")
        sys.stdout.flush()

    def _render_line(self, line):
        stripped = line.strip()
        if stripped.startswith("━━"):
            sys.stdout.write(BOLD + CYAN + line + RESET)
        elif stripped.startswith("──"):
            sys.stdout.write(DIM + line + RESET)
        elif "▸" in line:
            idx = line.index("▸")
            sys.stdout.write(line[:idx] + YELLOW + BOLD + line[idx:] + RESET)
        else:
            sys.stdout.write(line)


class ExplRenderer:
    """Renders streaming markdown with inline ANSI formatting."""

    def __init__(self):
        self._line_buf = ""
        self._in_code_block = False

    def feed(self, token):
        self._line_buf += token
        while "\n" in self._line_buf:
            line, self._line_buf = self._line_buf.split("\n", 1)
            self._render_line(line)
            sys.stdout.write("\n")
            sys.stdout.flush()

    def finish(self):
        if self._line_buf.strip():
            self._render_line(self._line_buf)
        sys.stdout.write(RESET + "\n")
        sys.stdout.flush()

    def _render_line(self, line):
        stripped = line.lstrip()

        if stripped.startswith("```"):
            self._in_code_block = not self._in_code_block
            sys.stdout.write(DIM + line + RESET)
            return

        if self._in_code_block:
            sys.stdout.write(GREEN + "  " + line + RESET)
            return

        if stripped.startswith("### "):
            sys.stdout.write(BOLD + CYAN + "  ◆ " + stripped[4:] + RESET)
        elif stripped.startswith("## "):
            sys.stdout.write("\n" + BOLD + CYAN + "━━ " + stripped[3:] + " " + "━" * max(0, 36 - len(stripped[3:])) + RESET)
        elif stripped.startswith("# "):
            sys.stdout.write(BOLD + UNDERLINE + CYAN + stripped[2:] + RESET)
        elif stripped.startswith("- **") or stripped.startswith("* **"):
            self._render_list_item(line, stripped)
        elif stripped.startswith("- ") or stripped.startswith("* "):
            prefix = line[:len(line) - len(stripped)]
            sys.stdout.write(prefix + CYAN + "  • " + RESET)
            self._render_inline(stripped[2:])
        elif stripped.startswith("> "):
            sys.stdout.write(DIM + "  │ " + RESET + stripped[2:])
        else:
            indent = line[:len(line) - len(stripped)]
            sys.stdout.write(indent)
            self._render_inline(stripped)

    def _render_list_item(self, line, stripped):
        prefix = line[:len(line) - len(stripped)]
        content = stripped[2:]
        sys.stdout.write(prefix + CYAN + "  • " + RESET)
        self._render_inline(content)

    def _render_inline(self, text):
        parts = re.split(r'(\*\*.*?\*\*|`[^`]+`)', text)
        for part in parts:
            if part.startswith("**") and part.endswith("**"):
                sys.stdout.write(YELLOW + BOLD + part[2:-2] + RESET)
            elif part.startswith("`") and part.endswith("`"):
                sys.stdout.write(GREEN + part + RESET)
            else:
                sys.stdout.write(part)
