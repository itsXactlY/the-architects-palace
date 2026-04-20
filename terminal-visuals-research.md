# Cutting-Edge Terminal Visual Capabilities Research (2025-2026)

## 1. GHOSTTY TERMINAL - GPU SHADER SUPPORT

Ghostty (50,929 stars) is the hottest terminal emulator right now. It natively supports custom GLSL fragment shaders.

### How It Works
Add to ~/.config/ghostty/config:
  custom-shader = ~/.config/ghostty/shaders/shader.glsl

Shaders use the standard mainImage(out vec4 fragColor, in vec2 fragCoord) entry point with Shadertoy-compatible uniforms (iTime, iResolution, iMouse).

### Ghostty Shaders Repository (0xhckr/ghostty-shaders - 1,259 stars)
Repo: https://github.com/hackr-sh/ghostty-shaders

Available shaders (35+ effects):
  CRT/Retro: crt.glsl, bettercrt.glsl, in-game-crt.glsl, retro-terminal.glsl
  Matrix variants: inside-the-matrix.glsl, matrix-hallway.glsl
  Galaxy/Space: galaxy.glsl, starfield.glsl, starfield-colors.glsl
  Fire/Smoke: sparks-from-fire.glsl, smoke-and-ghost.glsl, fireworks.glsl
  Water: underwater.glsl, water.glsl
  Glitch: glitchy.glsl, glow-rgbsplit-twitchy.glsl, negative.glsl
  Mechanical: gears-and-belts.glsl, cubes.glsl
  Other: bloom.glsl, dither.glsl, spotlight.glsl, gradient-background.glsl
  Cursor effects: cursor_blaze.glsl, in-game-crt-cursor.glsl

---

## 2. TERMGL - SHADERTOY IN YOUR TERMINAL

Repo: https://github.com/Cubified/termgl (12 stars)

The most impressive find for shader-in-terminal rendering.

What it does:
  - Creates an invisible GLFW/OpenGL context
  - Renders any Shadertoy-compatible fragment shader
  - Converts pixel data to ANSI escape sequences
  - Supports iTime, iResolution, iMouse uniforms
  - Multi-threaded: renders on one thread, handles mouse input on another

Usage:
  ./configure --with-pthreads && make
  ./termgl demos/1-basic.frag

Works with any Shadertoy shader (copy-paste the GLSL).
Runs best in GPU-accelerated terminals like Kitty or Alacritty.

---

## 3. TERMINAL GRAPHICS LIBRARIES & TOOLS

### Chafa (4,599 stars) - Terminal Graphics for the 21st Century
Repo: https://github.com/hpjansson/chafa
  - Converts images/video to terminal output
  - Supports symbols, half-blocks, braille, sixel, Kitty protocol, iTerm2 protocol
  - Best-in-class Unicode/braille rendering
  - Usage: chafa image.png or chafa video.mp4

### Notcurses (4,466 stars) - Blingful Character Graphics
Repo: https://github.com/dankamongmen/notcurses
  - C library for TUI with pixel support
  - Supports sixel, Kitty, iTerm2 image protocols
  - Unicode/braille rendering engine
  - Real-time video playback in terminal

### timg (2,600 stars) - Terminal Image & Video Viewer
Repo: https://github.com/hzeller/timg
  - Renders images, videos, PDFs, SVGs in terminal
  - Braille/quadrant character rendering fallback

### viu (3,155 stars) - Terminal Image Viewer
Repo: https://github.com/atanunq/viu
  - Native Kitty and iTerm2 graphics protocol support
  - Animated GIF support
  - Rust-based, fast

### lsix (4,156 stars) - Like ls but for Images
Repo: https://github.com/hackerb9/lsix
  - Shows image thumbnails in terminal using sixel

---

## 4. ADVANCED UNICODE/BRAILLE ART TECHNIQUES

### Character Density Levels (sparse to dense)
  Blocks:    ░▒▓█
  Braille:   ⠀⠁⠃⠇⠏⠟⠿⡿⣿
  Quadrants: ▘▖▗▝▞▟▌▐█
  Lines:     ─│┌┐└┘├┤┬┴┼
  Shades:    ░▒▓ (25% 50% 75%)

### Braille Rendering (2x4 pixel grid per character)
Each braille character = 2-wide x 4-tall pixel grid (8 dots).
4x the resolution of basic block characters.
Used by chafa, notcurses, and many terminal image viewers.

### Half-Block Technique
Uses ▄ ▀ █ characters to achieve 2x vertical resolution.

### Quarter-Block Technique
Uses ▘▖▗▝ characters for 2x2 sub-character resolution.

---

## 5. TERMINAL ANIMATION & EFFECTS LIBRARIES

### cli-spinners (2,842 stars) & ora (9,665 stars)
  - 60+ built-in terminal spinner animations

### slides (11,445 stars) - Terminal Presentations
Repo: https://github.com/maaslalani/slides

### vhs (19,388 stars) - Terminal Video Recorder
Repo: https://github.com/charmbracelet/vhs

### FTXUI (9,954 stars) - C++ TUI Library
Repo: https://github.com/ArthurSonzogni/FTXUI
  - Canvas component for custom drawing
  - Animated transitions

### TermCaster (7 stars) - Terminal Raycaster
Repo: https://github.com/tmpstpdwn/TermCaster
  - Wolfenstein-style raycaster rendering to terminal

---

## 6. MODERN TERMINAL EMULATORS WITH ADVANCED RENDERING

### Ghostty (50,929 stars)
  - Native GLSL custom shader support
  - GPU-accelerated via platform-native rendering
  - macOS + Linux

### Kitty
  - GPU-accelerated OpenGL rendering
  - Custom image protocol (highest fidelity)
  - Font ligatures, custom shaders

### WezTerm
  - GPU-accelerated via WebGPU/OpenGL
  - Lua-configurable
  - Image protocol support

### Alacritty (your current)
  - Pure GPU-accelerated OpenGL rendering
  - No image protocol (by design)
  - Fastest raw text rendering

---

## 7. CUTTING-EDGE TECHNIQUES (2025-2026)

1. Custom GLSL Shaders in Ghostty/Kitty
   CRT simulation, matrix rain 3D, galaxy backgrounds, fire/smoke,
   glitch/RGB split, animated gradients, cursor-tracking spotlights

2. Sixel + Kitty Protocol Image Rendering
   Display actual images/video in terminal at near-pixel quality

3. Braille Unicode Rendering
   2x4 pixel grid per char = pseudo-graphics at high density
   Terminal raycasters, image viewers, data viz, mini-games

4. TermGL - Any Shadertoy Shader in Terminal
   Metaballs, fractals, raymarching - all in your terminal

5. Terminal Game Engines
   ASCII/braille raycasters, particle systems at 30-60fps

---

## 8. RECOMMENDED SETUP FOR YOUR ALACRITTY + i3

### Available in Alacritty NOW:
  - chafa for image/video viewing
  - viu for image protocol
  - notcurses demos for rich TUI
  - termgl for Shadertoy shaders in terminal
  - Braille-based terminal art tools
  - slides for presentations
  - vhs for recording

### Requires Ghostty (for GPU shaders):
  - Custom GLSL fragment shaders
  - CRT, matrix, galaxy, fire effects
  - Animated backgrounds
  - Cursor tracking spotlights

### Migration Path:
  1. Install ghostty alongside Alacritty
  2. Copy shaders from 0xhckr/ghostty-shaders
  3. Configure: custom-shader = ~/.config/ghostty/shaders/crt.glsl
  4. Your amber-on-dark scheme works in Ghostty natively

---

## 9. QUICK START COMMANDS

  # Install chafa
  sudo -S -p '' pacman -S chafa

  # Install termgl for Shadertoy shaders
  git clone https://github.com/Cubified/termgl.git
  cd termgl && ./configure --with-pthreads && make
  ./termgl demos/1-basic.frag

  # Install viu for image viewing
  cargo install viu

  # Get Ghostty shaders
  git clone --depth 1 https://github.com/hackr-sh/ghostty-shaders

  # Install slides
  go install github.com/maaslalani/slides@latest

  # Install vhs for recording
  go install github.com/charmbracelet/vhs@latest
