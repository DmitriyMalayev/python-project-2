"""
Python startup hook: format script output with Rich (panel + key/value colors).
Activate by adding this file's directory to PYTHONPATH.

In ~/.zshrc (or ~/.bashrc):
  export PYTHONPATH="$HOME/.python-elegant:$PYTHONPATH"

Then any `python3 script.py` will show elegant output. No code changes needed.
"""
import atexit
import os
import sys

def _should_activate():
    if not sys.argv or not sys.argv[0].endswith(".py"):
        return False
    script = os.path.basename(sys.argv[0])
    if "run_elegant" in script:
        return False
    return True

def _install():
    if not _should_activate():
        return
    try:
        from rich.console import Console
        from rich.panel import Panel
        from rich.theme import Theme
    except ImportError:
        return

    _original_stdout = sys.stdout
    _original_stderr = sys.stderr
    _stdout_buffer = []
    _stderr_buffer = []
    _script_name = os.path.basename(sys.argv[0])

    class _BufferWriter:
        def __init__(self, buffer, original):
            self._buffer = buffer
            self._original = original

        def write(self, s):
            self._buffer.append(s)

        def flush(self):
            self._original.flush()

        def writable(self):
            return True

        def isatty(self):
            return self._original.isatty()

    sys.stdout = _BufferWriter(_stdout_buffer, _original_stdout)
    sys.stderr = _BufferWriter(_stderr_buffer, _original_stderr)

    def _style_line(line: str) -> str:
        if ": " in line and not line.strip().startswith("#"):
            key, _, value = line.partition(": ")
            value = value.replace("[", "\\[").replace("]", "\\]")
            return f"[key]{key}:[/key] [value]{value}[/value]"
        return line.replace("[", "\\[").replace("]", "\\]")

    def _on_exit():
        sys.stdout = _original_stdout
        sys.stderr = _original_stderr
        theme = Theme({"key": "cyan", "value": "white"})
        # Use a wide width so long lines (e.g. sys.path) don't wrap aggressively
        console = Console(file=_original_stdout, theme=theme, width=132)
        stdout_text = "".join(_stdout_buffer).rstrip()
        stderr_text = "".join(_stderr_buffer).rstrip()
        if stdout_text:
            lines = stdout_text.split("\n")
            styled = "\n".join(_style_line(ln) for ln in lines)
            console.print(Panel(styled, title=f"[bold]{_script_name}[/bold]", border_style="blue", padding=(1, 2)))
        if stderr_text:
            console.print(Panel(stderr_text.rstrip(), title="[bold red]stderr[/bold red]", border_style="red", padding=(1, 2)))

    atexit.register(_on_exit)

_install()
