# Neural Dashboard TUI Framework Research

## Research Date: 2026-04-17

## Summary of Findings

### 1. Python Textual Framework - Animation & Matrix Effects

**YES - Textual CAN do animated/Matrix-like effects through multiple mechanisms:**

#### A. Widget.animate() Method
- Textual has built-in animation support via `widget.animate(attribute, value, duration=, speed=)`
- Supports easing functions (linear, in_out_cubic, out_elastic, etc.)
- Can animate: opacity, offset, color, size, scroll position
- Example: `self.animate("opacity", 1.0, duration=0.5)`

#### B. Reactive + Timer-based Animation
- `reactive` variables auto-update UI when changed
- `set_interval()` or `set_timer()` for frame-based updates
- `auto_refresh = 1/30` for 30fps rendering
- The splash.py example uses `LinearGradient(time() * 90, STOPS)` with auto_refresh

#### C. CSS Animations
- Textual CSS supports `transition` property for smooth state changes
- NO keyframe animation support (no @keyframes)
- BUT: programmatic animation via animate() compensates

#### D. Custom Renderables
- Can create custom `RenderableType` classes
- Rich's `Console` rendering engine used under the hood
- Can render any Rich renderable (tables, trees, progress, sparklines)

#### E. Built-in Dashboard Widgets
- **Sparkline**: Mini charts for time-series data
- **ProgressBar**: With gradient support
- **DataTable**: Sortable, selectable data tables
- **Tree/DirectoryTree**: Hierarchical data
- **Log/RichLog**: Scrolling log panels
- **Digits**: Large numeric display (clock-style)
- **Collapsible**: Expandable sections
- **TabbedContent**: Tabbed panels

**VERDICT: Textual is EXCELLENT for dashboards but needs manual work for Matrix rain effects.
The auto_refresh + custom renderable pattern gives full animation control.**

---

### 2. Rich Live for Real-time Updating Panels

**Rich Live provides console-level real-time updates:**

```python
from rich.live import Live
from rich.table import Table
from rich.console import Console

with Live(get_renderable, refresh_per_second=4) as live:
    while True:
        # Update data, Live re-renders automatically
        time.sleep(0.25)
```

**Key Features:**
- `refresh_per_second` controls update rate
- Can switch between multiple renderables
- Works with: Tables, Panels, Trees, Columns, Progress
- **Limitation**: Full screen redraws (no differential updates like Textual)
- **Best for**: Simple status displays, not complex interactive dashboards

---

### 3. Matrix Rain in Terminal - Python Libraries

**Existing Solutions:**

#### A. CMatrix-style (pure Python)
- `cmatrix` - C implementation, can be wrapped
- `matrix-rain` - Various GitHub implementations
- Most are curses-based

#### B. Recommended Implementation (custom):
```python
# Matrix rain as a Rich/Textual renderable
import random
import string
from rich.console import Console, RenderableType
from rich.style import Style

class MatrixRain:
    """Matrix rain effect as a renderable"""
    def __init__(self, width=80, height=24):
        self.width = width
        self.height = height
        self.drops = [random.randint(-height, 0) for _ in range(width)]
        self.chars = string.ascii_letters + string.digits + "!@#$%^&*()"

    def advance(self):
        for i in range(self.width):
            if self.drops[i] > self.height:
                self.drops[i] = random.randint(-10, 0)
            self.drops[i] += 1
```

**Key Insight**: Best approach is CUSTOM implementation using:
- Textual's `auto_refresh` for frame updates
- Custom renderable with Rich markup for colored characters
- Pre-calculate columns for performance

---

### 4. btop/bpytop Customization for Themed Look

**btop supports full theming via `.config/btop/themes/`:**

#### Theme File Format:
```
# Theme: hermes-amber
# Amber on dark theme for neural dashboard

theme[main_bg]="#1a1a24"
theme[main_fg]="#f5b731"
theme[title]="#f5b731"
theme[hi_fg]="#ffcc00"
theme[selected_bg]="#2a2a34"
theme[selected_fg]="#f5b731"
theme[inactive_fg]="#666677"
theme[graph_text]="#f5b731"
theme[meter_bg]="#1a1a24"
theme[proc_misc]="#f5b731"
theme[cpu_box]="#f5b731"
theme[mem_box]="#f5b731"
theme[net_box]="#f5b731"
theme[proc_box]="#f5b731"
theme[div_line]="#333344"
theme[temp_start]="#f5b731"
theme[temp_mid]="#ff8800"
theme[temp_end]="#ff3333"
theme[cpu_start]="#f5b731"
theme[cpu_mid]="#ff8800"
theme[cpu_end]="#ff3333"
theme[free_start]="#f5b731"
theme[free_mid]="#ff8800"
theme[free_end]="#ff3333"
theme[cached_start]="#f5b731"
theme[cached_mid]="#ff8800"
theme[cached_end]="#ff3333"
theme[available_start]="#f5b731"
theme[available_mid]="#ff8800"
theme[available_end]="#ff3333"
theme[used_start]="#f5b731"
theme[used_mid]="#ff8800"
theme[used_end]="#ff3333"
theme[download_start]="#f5b731"
theme[download_mid]="#ff8800"
theme[download_end]="#ff3333"
theme[upload_start]="#f5b731"
theme[upload_mid]="#ff8800"
theme[upload_end]="#ff3333"
```

**bpytop (Python version) uses similar theme format in `~/.config/bpytop/themes/`**

---

### 5. tmux/zellij Powerline Themes - Amber/Dark Scheme

#### tmux-powerline:
```bash
# In ~/.tmux-powerlinerc or powerline config
TMUX_POWERLINE_DEFAULT_BACKGROUND_COLOR="1a1a24"
TMUX_POWERLINE_DEFAULT_FOREGROUND_COLOR="f5b731"

# Segment colors
TMUX_POWERLINE_SEGMENT_SEPARATOR=""
TMUX_POWERLINE_LEFT_SEPARATOR=""
TMUX_POWERLINE_RIGHT_SEPARATOR=""
```

#### tmux theme in tmux.conf:
```bash
# Status bar
set -g status-style "bg=#1a1a24,fg=#f5b731"
set -g status-left "#[bg=#f5b731,fg=#1a1a24] #S #[bg=#1a1a24,fg=#f5b731]"
set -g status-right "#[bg=#1a1a24,fg=#f5b731] %H:%M #[bg=#f5b731,fg=#1a1a24] %d-%b "

# Window tabs
setw -g window-status-format "#[fg=#666677] #I:#W "
setw -g window-status-current-format "#[bg=#2a2a34,fg=#f5b731,bold] #I:#W "

# Pane borders
set -g pane-border-style "fg=#333344"
set -g pane-active-border-style "fg=#f5b731"

# Message text
set -g message-style "bg=#1a1a24,fg=#f5b731"
```

#### Zellij:
```kdl
// In ~/.config/kdl/config.kdl
theme "custom"
themes {
    custom {
        fg "#f5b731"
        bg "#1a1a24"
        black "#1a1a24"
        red "#ff3333"
        green "#33ff33"
        yellow "#f5b731"
        blue "#3333ff"
        magenta "#ff33ff"
        cyan "#33ffff"
        white "#ffffff"
        orange "#ff8800"
    }
}
```

---

## Performance Considerations

| Framework | FPS | CPU Usage | Best For |
|-----------|-----|-----------|----------|
| Textual | 30-60 | Low-Medium | Interactive dashboards |
| Rich Live | 4-10 | Low | Simple status displays |
| curses | 30+ | Low | Custom matrix rain |
| btop | 1-2 | Medium | System monitoring |

## Recommendations for Hermes Dashboard

### Architecture:
1. **Main Dashboard**: Textual framework (best widget support + animation)
2. **Matrix Rain**: Custom renderable with Textual auto_refresh
3. **System Stats**: Embed btop with themed config OR use psutil + Textual widgets
4. **Agent Status**: Textual DataTable + Sparkline widgets
5. **Process Monitor**: Textual Tree or DataTable

### Color Scheme Implementation:
```python
# In Textual CSS
DASHBOARD_CSS = """
Screen {
    background: #1a1a24;
    color: #f5b731;
}
Widget {
    border: solid #f5b731;
}
ProgressBar > .bar--bar {
    color: #f5b731;
}
Sparkline > .sparkline--max-color {
    color: #f5b731;
}
"""
```

