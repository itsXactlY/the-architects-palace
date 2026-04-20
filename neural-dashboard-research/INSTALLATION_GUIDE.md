# Installation Guide for Hermes Neural Dashboard

## Quick Start

### 1. Python Virtual Environment
```bash
cd ~/neural-dashboard-research
python3 -m venv venv
source venv/bin/activate
pip install textual rich psutil
```

### 2. Run the Examples
```bash
# Full Textual dashboard (interactive)
python 01_textual_dashboard.py

# Matrix rain effect
python 02_matrix_rain.py

# Rich Live dashboard (simpler, no interaction)
python 03_rich_live_dashboard.py

# Combined dashboard with all features
python 04_combined_dashboard.py
```

### 3. Apply btop Theme
```bash
# Theme already copied to ~/.config/btop/themes/
# Run btop and select theme:
btop
# Press 't' for theme selector, choose 'hermes-amber'
```

### 4. Apply tmux Theme
```bash
# Source the config
tmux source-file ~/neural-dashboard-research/tmux-hermes.conf

# Or add to ~/.tmux.conf
cat ~/neural-dashboard-research/tmux-hermes.conf >> ~/.tmux.conf
```

### 5. Apply Zellij Theme
```bash
# Copy config
cp ~/neural-dashboard-research/zellij-hermes.kdl ~/.config/kdl/config.kdl
```

## Color Scheme Reference

| Element | Color | Hex |
|---------|-------|-----|
| Primary Text | Amber | #f5b731 |
| Background | Dark Navy | #1a1a24 |
| Secondary BG | Darker | #2a2a34 |
| Accent Lines | Dim | #333344 |
| Inactive Text | Muted | #666677 |
| Warning | Orange | #ff8800 |
| Error | Red | #ff3333 |
| Success | Green | #33cc33 |

## Framework Comparison

| Framework | Pros | Cons | Best For |
|-----------|------|------|----------|
| Textual | Rich widgets, CSS styling, keyboard nav, reactive | Steeper learning curve | Full interactive dashboards |
| Rich Live | Simple API, great for status displays | No interaction, full redraws | Simple monitoring |
| curses | Fast, low-level control | Complex, no widgets | Custom effects like matrix rain |
| btop | Ready-made, great visuals | Limited customization | System monitoring panels |

## Key Textual Features for Dashboard

### Animation
```python
# Timer-based (best for data updates)
self.set_interval(0.5, self.update_data)

# Auto-refresh (best for visual effects)
self.auto_refresh = 1 / 30  # 30 FPS

# Programmatic animation
self.animate("opacity", 0.0, duration=0.5)
```

### Reactive Variables
```python
from textual.reactive import reactive

class MyWidget(Static):
    value = reactive(0.0)

    def watch_value(self, old, new):
        # Called automatically when value changes
        self.refresh()
```

### CSS Theming
```python
CSS = """
Screen {
    background: #1a1a24;
    color: #f5b731;
}
Widget {
    border: solid #f5b731;
}
"""
```

## Performance Tips

1. Use `auto_refresh = 1/N` instead of `set_interval(1/N, refresh)` for animation
2. Batch data updates before calling `self.refresh()`
3. Use `RichLog` for scrolling text instead of rebuilding full panels
4. Keep matrix rain column count reasonable (80-160 columns)
5. Use `reactive` variables to minimize re-renders
