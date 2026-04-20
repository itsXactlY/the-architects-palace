"""
Matrix Rain Effect - Textual Implementation
Amber #f5b731 on Dark #1a1a24
"""
import random
import string
from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Static
from textual.reactive import reactive
from rich.console import RenderableType
from rich.text import Text


class MatrixColumn:
    """Single column of matrix rain"""
    def __init__(self, x: int, height: int):
        self.x = x
        self.height = height
        self.y = random.randint(-20, 0)
        self.speed = random.uniform(0.3, 1.0)
        self.chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.trail_length = random.randint(5, 15)
        self.active = True

    def advance(self) -> list[tuple[int, str, float]]:
        """Advance and return list of (y, char, brightness)"""
        if not self.active:
            return []

        cells = []
        for i in range(self.trail_length):
            y = self.y - i
            if 0 <= y < self.height:
                # Brightness fades along trail
                brightness = 1.0 - (i / self.trail_length)
                char = random.choice(self.chars)
                cells.append((y, char, brightness))

        self.y += 1
        if self.y - self.trail_length > self.height:
            self.y = random.randint(-20, 0)
            self.trail_length = random.randint(5, 15)

        return cells


class MatrixRain(Static):
    """Matrix rain effect widget"""
    frame_count = reactive(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.columns: list[MatrixColumn] = []
        self.width = 80
        self.height = 24

    def on_mount(self) -> None:
        self.width = self.size.width or 80
        self.height = self.size.height or 24
        self.columns = [MatrixColumn(x, self.height) for x in range(self.width)]
        # 30 FPS
        self.auto_refresh = 1 / 30

    def on_resize(self) -> None:
        self.width = self.size.width or 80
        self.height = self.size.height or 24
        self.columns = [MatrixColumn(x, self.height) for x in range(self.width)]

    def render(self) -> RenderableType:
        """Render matrix rain frame"""
        # Create grid
        grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        brightness_grid = [[0.0 for _ in range(self.width)] for _ in range(self.height)]

        # Update all columns
        for col in self.columns:
            for y, char, brightness in col.advance():
                if 0 <= y < self.height and 0 <= col.x < self.width:
                    grid[y][col.x] = char
                    brightness_grid[y][col.x] = max(brightness_grid[y][col.x], brightness)

        # Build rich text
        lines = []
        for y in range(self.height):
            line = Text()
            for x in range(self.width):
                char = grid[y][x]
                brightness = brightness_grid[y][x]

                if char == ' ':
                    line.append(' ')
                elif brightness > 0.8:
                    # Leading character - bright white/amber
                    line.append(char, style="bold #ffffff")
                elif brightness > 0.5:
                    # Mid trail - bright amber
                    line.append(char, style="bold #f5b731")
                elif brightness > 0.2:
                    # Tail - dim amber
                    line.append(char, style="#997a1d")
                else:
                    # Faintest - dark
                    line.append(char, style="#4d3d0e")

            lines.append(line)

        self.frame_count += 1
        return Text("\n").join(lines)


class MatrixApp(App):
    """Full-screen matrix rain"""
    CSS = """
    Screen {
        background: #1a1a24;
    }
    MatrixRain {
        width: 100%;
        height: 100%;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        yield MatrixRain()


if __name__ == "__main__":
    app = MatrixApp()
    app.run()
