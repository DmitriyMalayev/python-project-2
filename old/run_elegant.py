#!/usr/bin/env python3
"""
Run a Python script and display its output with Rich formatting.
Usage: python run_elegant.py <script> [script args...]
Example: python run_elegant.py test
No changes to your script required.
"""
import subprocess
import sys
from pathlib import Path

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_elegant.py <script> [args...]")
        print("Example: python run_elegant.py test")
        sys.exit(1)

    try:
        from rich.console import Console
        from rich.panel import Panel
        from rich.theme import Theme
    except ImportError:
        print("Install Rich first: pip install rich")
        sys.exit(1)

    script = sys.argv[1]
    if not script.endswith(".py"):
        script = script + ".py"
    if not Path(script).exists():
        print(f"Script not found: {script}")
        sys.exit(1)

    args = [sys.executable, script] + sys.argv[2:]
    result = subprocess.run(args, capture_output=True, text=True)

    theme = Theme({
        "key": "cyan",
        "value": "white",
        "out": "default",
    })
    # Wide width so long lines (e.g. sys.path) don't wrap aggressively
    console = Console(theme=theme, width=132)

    def style_line(line: str) -> str:
        if ": " in line and not line.strip().startswith("#"):
            key, _, value = line.partition(": ")
            # Escape [ ] so Rich doesn't treat them as markup
            value = value.replace("[", "\\[").replace("]", "\\]")
            return f"[key]{key}:[/key] [value]{value}[/value]"
        return line.replace("[", "\\[").replace("]", "\\]")

    stdout = result.stdout
    stderr = result.stderr

    if stdout:
        lines = stdout.rstrip().split("\n")
        styled = "\n".join(style_line(ln) for ln in lines)
        console.print(Panel(styled, title=f"[bold]{script}[/bold]", border_style="blue", padding=(1, 2)))

    if stderr:
        console.print(Panel(stderr.rstrip(), title="[bold red]stderr[/bold red]", border_style="red", padding=(1, 2)))

    sys.exit(result.returncode)

if __name__ == "__main__":
    main()
