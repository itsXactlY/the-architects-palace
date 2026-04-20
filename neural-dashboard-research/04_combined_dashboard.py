"""
Hermes Combined Neural Dashboard
Full implementation with Matrix rain background, real-time metrics, and agent monitoring.
This demonstrates all researched concepts working together.
"""
import random
import string
import time
from datetime import datetime
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical, Grid
from textual.widgets import Header, Footer, Static, ProgressBar, RichLog
from textual.reactive import reactive
from textual.timer import Timer
from rich.console import RenderableType, Console
from rich.text import Text
from rich.panel import Panel
from rich.table import Table
from rich.layout import Layout
from rich.align import Align


# ============================================
# MATRIX RAIN COMPONENT
# ============================================
class MatrixColumn:
    """Single column of falling characters"""
    def __init__(self, x: int, height: int):
        self.x = x
        self.height = height
        self.y = random.randint(-30, 0)
        self.trail = random.randint(8, 20)
        self.speed = random.uniform(0.2, 0.8)
        self.chars = string.ascii_letters + string.digits + "!@#$%^&*()<>{}[]|;:."

    def advance(self):
        """Yield (y, char, brightness) tuples"""
        for i in range(self.trail):
            y = self.y - i
            if 0 <= y < self.height:
                yield (y, random.choice(self.chars), 1.0 - (i / self.trail))
        self.y += 1
        if self.y - self.trail > self.height:
            self.y = random.randint(-30, 0)
            self.trail = random.randint(8, 20)


class MatrixBackground(Static):
    """Matrix rain as background effect"""
    frame = reactive(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.columns: list[MatrixColumn] = []
        self.w = 80
        self.h = 24

    def on_mount(self):
        self.w = self.size.width or 80
        self.h = self.size.height or 40
        self.columns = [MatrixColumn(x, self.h) for x in range(self.w)]
        self.auto_refresh = 1 / 20  # 20 FPS

    def on_resize(self):
        self.w = self.size.width or 80
        self.h = self.size.height or 40
        self.columns = [MatrixColumn(x, self.h) for x in range(self.w)]

    def render(self) -> RenderableType:
        grid = [[' ' for _ in range(self.w)] for _ in range(self.h)]
        bright = [[0.0 for _ in range(self.w)] for _ in range(self.h)]

        for col in self.columns:
            for y, ch, b in col.advance():
                if 0 <= y < self.h and 0 <= col.x < self.w:
                    grid[y][col.x] = ch
                    bright[y][col.x] = max(bright[y][col.x], b)

        lines = []
        for y in range(self.h):
            line = Text()
            for x in range(self.w):
                ch = grid[y][x]
                b = bright[y][x]
                if ch == ' ':
                    line.append(' ')
                elif b > 0.7:
                    line.append(ch, style="bold #f5f5f5")
                elif b > 0.4:
                    line.append(ch, style="#f5b731")
                else:
                    line.append(ch, style="#665500")
            lines.append(line)

        self.frame += 1
        return Text("\n").join(lines)


# ============================================
# DASHBOARD COMPONENTS
# ============================================
class NeuralWaveform(Static):
    """Animated neural activity waveform"""
    data = reactive([0.5] * 100)

    def on_mount(self):
        self.set_interval(0.1, self.tick)

    def tick(self):
        # Simulate neural oscillation with noise
        t = time.time()
        wave = [
            0.5 + 0.3 * __import__('math').sin(t * 2 + i * 0.1) + random.uniform(-0.1, 0.1)
            for i in range(100)
        ]
        self.data = wave

    def render(self) -> RenderableType:
        bars = " ▁▂▃▄▅▆▇█"
        line = ""
        for val in self.data:
            idx = max(0, min(len(bars)-1, int(val * (len(bars)-1))))
            line += bars[idx]

        return Panel(
            Text(line, style="bold #f5b731"),
            title="[bold #f5b731]⟨ Neural Activity ⟩[/]",
            subtitle=f"[#666677]Frame {int(time.time() * 10)}[/]",
            border_style="#f5b731"
        )


class MemoryGrid(Static):
    """Memory visualization grid"""
    memory = reactive([])

    def on_mount(self):
        self.memory = [random.choice([0, 1, 1, 1]) for _ in range(256)]
        self.set_interval(0.5, self.update_memory)

    def update_memory(self):
        # Flip some random bits
        new_mem = list(self.memory)
        for _ in range(random.randint(1, 10)):
            idx = random.randint(0, len(new_mem) - 1)
            new_mem[idx] = 1 - new_mem[idx]
        self.memory = new_mem

    def render(self) -> RenderableType:
        grid_text = Text()
        for i, bit in enumerate(self.memory):
            if bit:
                grid_text.append("█", style="#f5b731")
            else:
                grid_text.append("░", style="#333344")
            if (i + 1) % 32 == 0:
                grid_text.append("\n")

        active = sum(self.memory)
        total = len(self.memory)

        return Panel(
            grid_text,
            title=f"[bold #f5b731]Memory Map[/] [#666677]({active}/{total} active)[/]",
            border_style="#f5b731"
        )


class AgentPanel(Static):
    """Agent status with live updates"""
    agents = reactive({})

    def on_mount(self):
        self.agents = {
            "Hermes-Core": {"status": "ACTIVE", "thoughts": 1247, "uptime": "2h 34m"},
            "Memory-Index": {"status": "INDEXING", "thoughts": 892, "uptime": "2h 34m"},
            "Tool-Executor": {"status": "IDLE", "thoughts": 456, "uptime": "2h 34m"},
            "Neural-Bridge": {"status": "ACTIVE", "thoughts": 2103, "uptime": "2h 34m"},
            "Perception-Mod": {"status": "OBSERVING", "thoughts": 789, "uptime": "2h 34m"},
        }
        self.set_interval(1.0, self.update_agents)

    def update_agents(self):
        for name in self.agents:
            self.agents[name]["thoughts"] += random.randint(0, 5)
            if random.random() > 0.8:
                self.agents[name]["status"] = random.choice(
                    ["ACTIVE", "THINKING", "INDEXING", "IDLE", "OBSERVING"]
                )

    def render(self) -> RenderableType:
        table = Table(show_header=True, border_style="#f5b731", pad_edge=False)
        table.add_column("Agent", style="bold #f5b731", width=15)
        table.add_column("Status", width=12)
        table.add_column("Thoughts", justify="right", width=10)

        status_colors = {
            "ACTIVE": "green",
            "THINKING": "#ff8800",
            "INDEXING": "cyan",
            "IDLE": "yellow",
            "OBSERVING": "magenta",
            "ERROR": "red",
        }

        for name, data in self.agents.items():
            color = status_colors.get(data["status"], "white")
            table.add_row(
                name,
                f"[{color}]{data['status']}[/]",
                str(data["thoughts"])
            )

        return Panel(
            table,
            title="[bold #f5b731]⟨ Agent Status ⟩[/]",
            border_style="#f5b731"
        )


class SystemMetrics(Static):
    """System resource gauges"""
    metrics = reactive({})

    def on_mount(self):
        self.metrics = {
            "CPU": 45.2,
            "Memory": 67.8,
            "Disk I/O": 12.4,
            "Network": 8.7,
            "GPU": 23.1,
        }
        self.set_interval(0.5, self.update_metrics)

    def update_metrics(self):
        for key in self.metrics:
            delta = random.uniform(-5, 5)
            self.metrics[key] = max(1, min(99, self.metrics[key] + delta))

    def render(self) -> RenderableType:
        table = Table(show_header=False, border_style=None, pad_edge=False)
        table.add_column("Metric", style="#f5b731", width=12)
        table.add_column("Bar", width=35)
        table.add_column("Value", justify="right", width=7)

        for name, val in self.metrics.items():
            bar_width = 25
            filled = int(val / 100 * bar_width)
            if val < 50:
                bar_color = "#f5b731"
            elif val < 80:
                bar_color = "#ff8800"
            else:
                bar_color = "#ff3333"

            bar = Text()
            bar.append("█" * filled, style=bar_color)
            bar.append("░" * (bar_width - filled), style="#333344")
            table.add_row(name, bar, f"{val:.1f}%")

        return Panel(
            table,
            title="[bold #f5b731]⟨ System Resources ⟩[/]",
            border_style="#f5b731"
        )


class ProcessList(Static):
    """Live process monitor"""
    procs = reactive([])

    def on_mount(self):
        self.procs = [
            {"pid": 1001, "name": "hermes-core", "cpu": 12.5, "mem": 256},
            {"pid": 1002, "name": "memory-index", "cpu": 5.2, "mem": 512},
            {"pid": 1003, "name": "tool-executor", "cpu": 2.1, "mem": 128},
            {"pid": 1004, "name": "neural-bridge", "cpu": 8.7, "mem": 384},
            {"pid": 1005, "name": "perception-mod", "cpu": 15.3, "mem": 256},
        ]
        self.set_interval(1.0, self.update_procs)

    def update_procs(self):
        for p in self.procs:
            p["cpu"] = max(0.1, min(99, p["cpu"] + random.uniform(-3, 3)))
            p["mem"] = max(64, min(1024, p["mem"] + random.randint(-32, 32)))

    def render(self) -> RenderableType:
        table = Table(show_header=True, border_style="#f5b731")
        table.add_column("PID", style="#666677", width=6)
        table.add_column("Process", style="#f5b731", width=16)
        table.add_column("CPU%", justify="right", width=8)
        table.add_column("Mem MB", justify="right", width=8)

        for p in sorted(self.procs, key=lambda x: x["cpu"], reverse=True):
            cpu_color = "green" if p["cpu"] < 10 else "yellow" if p["cpu"] < 50 else "red"
            table.add_row(
                str(p["pid"]),
                p["name"],
                f"[{cpu_color}]{p['cpu']:.1f}[/]",
                str(p["mem"])
            )

        return Panel(
            table,
            title="[bold #f5b731]⟨ Processes ⟩[/]",
            border_style="#f5b731"
        )


class ActivityLog(Static):
    """Scrolling activity log"""
    log_lines = reactive([])

    def on_mount(self):
        self.log_lines = [
            "[#666677]00:00:01[/] [#f5b731]Hermes-Core[/] initialized",
            "[#666677]00:00:02[/] [green]Memory-Index[/] connected",
            "[#666677]00:00:03[/] [#f5b731]Neural-Bridge[/] established link",
        ]
        self.set_interval(2.0, self.add_log)

    def add_log(self):
        agents = ["Hermes-Core", "Memory-Index", "Tool-Exec", "Neural-Bridge"]
        events = [
            "processing query", "indexed 1024 nodes", "executed tool call",
            "updated context", "spawned sub-agent", "completed reasoning"
        ]
        now = datetime.now().strftime("%H:%M:%S")
        agent = random.choice(agents)
        event = random.choice(events)
        color = random.choice(["#f5b731", "green", "#ff8800", "cyan"])
        line = f"[#666677]{now}[/] [{color}]{agent}[/] {event}"
        self.log_lines = (self.log_lines + [line])[-15:]

    def render(self) -> RenderableType:
        text = Text("\n").join(
            Text.from_markup(line) for line in self.log_lines
        )
        return Panel(
            text,
            title="[bold #f5b731]⟨ Activity Log ⟩[/]",
            border_style="#f5b731"
        )


class ClockWidget(Static):
    """Digital clock with milliseconds"""
    def on_mount(self):
        self.auto_refresh = 1 / 10

    def render(self) -> RenderableType:
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S")
        ms = now.strftime("%f")[:3]
        return Panel(
            Text(f"{time_str}.{ms}", style="bold #f5b731", justify="center"),
            title="[bold #f5b731]Time[/]",
            border_style="#f5b731"
        )


# ============================================
# MAIN APPLICATION
# ============================================
class HermesNeuralDashboard(App):
    """
    ╔══════════════════════════════════════════╗
    ║   HERMES NEURAL DASHBOARD                ║
    ║   Amber #f5b731 on Dark #1a1a24          ║
    ╚══════════════════════════════════════════╝
    """
    CSS = """
    Screen {
        background: #1a1a24;
        color: #f5b731;
    }

    #main-grid {
        layout: grid;
        grid-size: 4 4;
        grid-gutter: 0 1;
        padding: 0 1;
        height: 100%;
    }

    .panel {
        border: solid #f5b731;
        padding: 0 1;
    }

    #header {
        column-span: 4;
        height: 3;
        content-align: center middle;
        dock: top;
    }

    #neural {
        column-span: 2;
        row-span: 1;
    }

    #memory {
        column-span: 2;
        row-span: 1;
    }

    #agents {
        column-span: 1;
        row-span: 2;
    }

    #metrics {
        column-span: 1;
        row-span: 1;
    }

    #processes {
        column-span: 1;
        row-span: 1;
    }

    #log {
        column-span: 2;
        row-span: 1;
    }

    #clock {
        column-span: 1;
        row-span: 1;
        height: 5;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "refresh", "Refresh"),
        ("m", "toggle_matrix", "Toggle Matrix"),
    ]

    show_matrix = reactive(True)

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Container(id="main-grid"):
            yield Static(
                Align.center(Text("⟨ HERMES NEURAL DASHBOARD ⟩", style="bold #f5b731")),
                id="header"
            )
            yield NeuralWaveform(id="neural", classes="panel")
            yield MemoryGrid(id="memory", classes="panel")
            yield AgentPanel(id="agents", classes="panel")
            yield SystemMetrics(id="metrics", classes="panel")
            yield ProcessList(id="processes", classes="panel")
            yield ActivityLog(id="log", classes="panel")
            yield ClockWidget(id="clock", classes="panel")
        yield Footer()

    def action_toggle_matrix(self) -> None:
        """Toggle matrix rain effect (placeholder for overlay version)"""
        self.notify("Matrix toggle not yet implemented in this view")


if __name__ == "__main__":
    app = HermesNeuralDashboard()
    app.run()
