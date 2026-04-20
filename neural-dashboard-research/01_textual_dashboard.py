"""
Hermes Neural Dashboard - Textual Framework Example
Demonstrates: Sparkline, ProgressBar, DataTable, auto_refresh animation
"""
import random
import time
from datetime import datetime
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical, Grid
from textual.widgets import (
    Header, Footer, Static, ProgressBar, Sparkline,
    DataTable, Label, Digits, RichLog
)
from textual.reactive import reactive
from textual.timer import Timer
from rich.text import Text
from rich.panel import Panel
from rich.table import Table


class NeuralMetrics(Static):
    """Animated neural activity display"""
    activity = reactive([0.0] * 60)

    def on_mount(self) -> None:
        self.set_interval(0.5, self.update_metrics)

    def update_metrics(self) -> None:
        """Update with random neural activity"""
        new_data = list(self.activity[1:]) + [random.uniform(0.2, 1.0)]
        self.activity = new_data
        self.refresh()

    def render(self) -> Panel:
        """Render as sparkline chart"""
        bars = " ▁▂▃▄▅▆▇█"
        max_val = max(self.activity) if self.activity else 1
        min_val = min(self.activity) if self.activity else 0
        range_val = max_val - min_val or 1

        line = ""
        for val in self.activity:
            idx = int((val - min_val) / range_val * (len(bars) - 1))
            line += bars[idx]

        return Panel(
            Text(line, style="bold #f5b731"),
            title="[bold #f5b731]Neural Activity[/]",
            border_style="#f5b731"
        )


class SystemGauge(Static):
    """CPU/Memory gauge with progress bar"""
    percentage = reactive(0.0)

    def on_mount(self) -> None:
        self.set_interval(1.0, self.update_gauge)

    def update_gauge(self) -> None:
        self.percentage = random.uniform(20, 95)

    def render(self) -> Panel:
        bar_width = 30
        filled = int(self.percentage / 100 * bar_width)
        bar = "█" * filled + "░" * (bar_width - filled)
        color = "#f5b731" if self.percentage < 70 else "#ff8800" if self.percentage < 90 else "#ff3333"

        return Panel(
            Text(f"{bar} {self.percentage:.1f}%", style=color),
            title=f"[bold #f5b731]{self.name}[/]",
            border_style="#f5b731"
        )


class AgentStatus(Static):
    """Agent status panel with live updates"""
    status_data = reactive({})

    def on_mount(self) -> None:
        self.status_data = {
            "Hermes-Core": {"status": "ACTIVE", "threads": 4, "memory": "128MB"},
            "Memory-Index": {"status": "ACTIVE", "threads": 2, "memory": "256MB"},
            "Tool-Executor": {"status": "IDLE", "threads": 1, "memory": "64MB"},
            "Neural-Bridge": {"status": "ACTIVE", "threads": 8, "memory": "512MB"},
        }
        self.set_interval(2.0, self.update_status)

    def update_status(self) -> None:
        """Randomly update agent statuses"""
        for agent in self.status_data:
            if random.random() > 0.7:
                self.status_data[agent]["status"] = random.choice(["ACTIVE", "IDLE", "THINKING"])
                self.status_data[agent]["memory"] = f"{random.randint(64, 512)}MB"
        self.refresh()

    def render(self) -> Panel:
        table = Table(show_header=True, border_style="#f5b731", style="#f5b731")
        table.add_column("Agent", style="bold #f5b731")
        table.add_column("Status")
        table.add_column("Mem")

        for agent, data in self.status_data.items():
            status_color = {
                "ACTIVE": "green",
                "IDLE": "yellow",
                "THINKING": "#ff8800",
                "ERROR": "red"
            }.get(data["status"], "white")
            table.add_row(
                agent,
                f"[{status_color}]{data['status']}[/]",
                data["memory"]
            )

        return Panel(
            table,
            title="[bold #f5b731]Agent Status[/]",
            border_style="#f5b731"
        )


class ProcessMonitor(Static):
    """Running processes display"""
    processes = reactive([])

    def on_mount(self) -> None:
        self.processes = [
            {"pid": 1234, "name": "hermes-core", "cpu": 12.5},
            {"pid": 1235, "name": "memory-index", "cpu": 5.2},
            {"pid": 1236, "name": "tool-exec", "cpu": 2.1},
        ]
        self.set_interval(1.5, self.update_processes)

    def update_processes(self) -> None:
        for proc in self.processes:
            proc["cpu"] = max(0.1, proc["cpu"] + random.uniform(-5, 5))
        self.refresh()

    def render(self) -> Panel:
        table = Table(show_header=True, border_style="#f5b731")
        table.add_column("PID", style="#666677")
        table.add_column("Process", style="#f5b731")
        table.add_column("CPU%", justify="right")

        for proc in sorted(self.processes, key=lambda x: x["cpu"], reverse=True):
            cpu_color = "green" if proc["cpu"] < 10 else "yellow" if proc["cpu"] < 50 else "red"
            table.add_row(
                str(proc["pid"]),
                proc["name"],
                f"[{cpu_color}]{proc['cpu']:.1f}%[/]"
            )

        return Panel(
            table,
            title="[bold #f5b731]Processes[/]",
            border_style="#f5b731"
        )


class SystemClock(Static):
    """Digital clock display"""
    def on_mount(self) -> None:
        self.set_interval(1.0, self.refresh)

    def render(self) -> Text:
        now = datetime.now()
        return Text(
            now.strftime("%H:%M:%S"),
            style="bold #f5b731",
            justify="center"
        )


class HermesDashboard(App):
    """
    Hermes Neural Dashboard
    Color scheme: Amber #f5b731 on Dark #1a1a24
    """
    CSS = """
    Screen {
        background: #1a1a24;
        color: #f5b731;
    }
    #dashboard {
        layout: grid;
        grid-size: 3 4;
        grid-gutter: 1;
        padding: 1;
    }
    .panel {
        border: solid #f5b731;
        padding: 1;
    }
    #header-panel {
        column-span: 3;
        height: 3;
        content-align: center middle;
    }
    #neural-panel {
        column-span: 2;
        row-span: 2;
    }
    #clock-panel {
        content-align: center middle;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "refresh", "Refresh"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()
        with Container(id="dashboard"):
            yield Static(
                Text("HERMES NEURAL DASHBOARD", style="bold #f5b731"),
                id="header-panel",
                classes="panel"
            )
            yield NeuralMetrics(id="neural-panel", classes="panel")
            yield SystemClock(id="clock-panel", classes="panel")
            yield SystemGauge("CPU", classes="panel")
            yield SystemGauge("Memory", classes="panel")
            yield AgentStatus(classes="panel")
            yield ProcessMonitor(classes="panel")
            yield SystemGauge("Disk I/O", classes="panel")
            yield SystemGauge("Network", classes="panel")
        yield Footer()

    def action_refresh(self) -> None:
        """Force refresh all widgets"""
        for widget in self.query(NeuralMetrics):
            widget.update_metrics()


if __name__ == "__main__":
    app = HermesDashboard()
    app.run()
