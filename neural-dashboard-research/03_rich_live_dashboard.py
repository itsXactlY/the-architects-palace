"""
Rich Live Dashboard Example
Real-time updating panels without full TUI framework
"""
import random
import time
from datetime import datetime
from rich.console import Console
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text
from rich.columns import Columns
from rich.align import Align


def generate_neural_activity() -> str:
    """Generate a sparkline of neural activity"""
    bars = " ▁▂▃▄▅▆▇█"
    data = [random.uniform(0.2, 1.0) for _ in range(50)]
    max_val = max(data)
    min_val = min(data)
    range_val = max_val - min_val or 1

    line = ""
    for val in data:
        idx = int((val - min_val) / range_val * (len(bars) - 1))
        line += bars[idx]
    return line


def generate_cpu_bar(percentage: float) -> str:
    """Generate a CPU usage bar"""
    bar_width = 30
    filled = int(percentage / 100 * bar_width)
    bar = "█" * filled + "░" * (bar_width - filled)
    return f"{bar} {percentage:.1f}%"


def get_dashboard() -> Layout:
    """Create the full dashboard layout"""
    layout = Layout()

    # Split into sections
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="main"),
        Layout(name="footer", size=3)
    )

    # Split main area
    layout["main"].split_row(
        Layout(name="left", ratio=2),
        Layout(name="right", ratio=1)
    )

    layout["left"].split_column(
        Layout(name="neural", ratio=2),
        Layout(name="gauges", size=8)
    )

    layout["right"].split_column(
        Layout(name="agents"),
        Layout(name="processes")
    )

    # Header
    layout["header"].update(Panel(
        Align.center(Text("HERMES NEURAL DASHBOARD", style="bold #f5b731")),
        border_style="#f5b731"
    ))

    # Neural Activity
    activity_line = generate_neural_activity()
    layout["neural"].update(Panel(
        Text(activity_line, style="#f5b731"),
        title="[bold #f5b731]Neural Activity[/]",
        border_style="#f5b731"
    ))

    # System Gauges
    gauges = Table(show_header=False, border_style="#f5b731", padding=(0, 1))
    gauges.add_column("Metric", style="#f5b731")
    gauges.add_column("Bar")

    cpu = random.uniform(20, 95)
    mem = random.uniform(30, 80)
    disk = random.uniform(10, 60)
    net = random.uniform(5, 45)

    gauges.add_row("CPU    ", generate_cpu_bar(cpu))
    gauges.add_row("Memory ", generate_cpu_bar(mem))
    gauges.add_row("Disk   ", generate_cpu_bar(disk))
    gauges.add_row("Network", generate_cpu_bar(net))

    layout["gauges"].update(Panel(
        gauges,
        title="[bold #f5b731]System Resources[/]",
        border_style="#f5b731"
    ))

    # Agent Status
    agents = Table(show_header=True, border_style="#f5b731")
    agents.add_column("Agent", style="#f5b731")
    agents.add_column("Status")

    agent_list = [
        ("Hermes-Core", random.choice(["ACTIVE", "IDLE", "THINKING"])),
        ("Memory-Idx", random.choice(["ACTIVE", "ACTIVE", "ACTIVE"])),
        ("Tool-Exec", random.choice(["IDLE", "ACTIVE"])),
        ("Neural-Brg", random.choice(["ACTIVE", "THINKING"])),
    ]

    for name, status in agent_list:
        color = {"ACTIVE": "green", "IDLE": "yellow", "THINKING": "#ff8800"}.get(status, "white")
        agents.add_row(name, f"[{color}]{status}[/]")

    layout["agents"].update(Panel(
        agents,
        title="[bold #f5b731]Agents[/]",
        border_style="#f5b731"
    ))

    # Process Monitor
    procs = Table(show_header=True, border_style="#f5b731")
    procs.add_column("PID", style="#666677")
    procs.add_column("Name", style="#f5b731")
    procs.add_column("CPU", justify="right")

    process_list = [
        (1234, "hermes-core", random.uniform(1, 20)),
        (1235, "mem-index", random.uniform(0.5, 10)),
        (1236, "tool-exec", random.uniform(0.1, 5)),
        (1237, "neural-brg", random.uniform(2, 15)),
    ]

    for pid, name, cpu_pct in sorted(process_list, key=lambda x: x[2], reverse=True):
        cpu_color = "green" if cpu_pct < 10 else "yellow" if cpu_pct < 50 else "red"
        procs.add_row(str(pid), name, f"[{cpu_color}]{cpu_pct:.1f}%[/]")

    layout["processes"].update(Panel(
        procs,
        title="[bold #f5b731]Processes[/]",
        border_style="#f5b731"
    ))

    # Footer - Clock
    now = datetime.now().strftime("%H:%M:%S")
    layout["footer"].update(Panel(
        Align.center(Text(f"⏰ {now}  |  Press Ctrl+C to exit", style="#f5b731")),
        border_style="#f5b731"
    ))

    return layout


def main():
    console = Console()

    try:
        with Live(get_dashboard(), console=console, refresh_per_second=4, screen=True):
            while True:
                time.sleep(0.25)
    except KeyboardInterrupt:
        console.print("\n[yellow]Dashboard closed.[/]")


if __name__ == "__main__":
    main()
