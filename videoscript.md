# Neural Memory — Video Drehbuch / Storyboard

## Konzept

**Format:** 3-5 Min Tech Demo Video
**Stil:** Terminal-First, "Show don't tell", Problem → Lösung → Demo
**Zielgruppe:** AI Engineers, DevOps, Open-Source Community
**Ton:** Sachlich, direkt, keine Marketing-Floskeln. Code spricht.

---

## Tools zur Produktion

| Zweck | Tool | Warum |
|-------|------|-------|
| Terminal Recording | [VHS](https://github.com/charmbracelet/vhs) | Perfekte GIFs/MP4s aus `.tape` Scripts, reproducible |
| Terminal Demo | [asciinema](https://asciinema.org) | Live-Recording mit Share-Link |
| Screen Capture | OBS Studio | Mixed Content (Terminal + Browser + Grafiken) |
| Editing | DaVinci Resolve / Kdenlive | Schnitt, Untertitel, Übergänge |
| TTS Voiceover | Hermes `text_to_speech` oder ElevenLabs | Für professionelle Sprachspur |
| Diagramme | Mermaid / Excalidraw | Architecture-Diagramme als Animations |

---

## Szene 1: Hook — Das Problem (30s)

**[Terminal: Black Screen, Cursor blinkt]**

```
Every AI agent forgets.
Restart the conversation — everything's gone.
2,000 memories. 240,000 connections.
All in RAM. All ephemeral.
```

**[Zeige: `hermes` Session startet, alte Kontexte sind weg]**

Voiceover:
> "Standard AI agents have no memory. Every session starts from zero. You spend hours building context — then it evaporates."

---

## Szene 2: Die Lösung — Neural Memory (30s)

**[Terminal: `neural_recall "what did we discuss about DayZ?"`]**

```
> neural_recall "DayZ modding"
Found 23 memories, 847 connections
├── DayZ Enforce Script reference (2026-03-15)
├── LBMaster groups integration (2026-03-22)
├── VanillaPPMap terrain fix (2026-04-01)
└── [connected: GPU cloud deploy, DayZ server setup]
```

**[Zeige: Memories kommen zurück — mit Verbindungen]**

Voiceover:
> "Neural Memory persists across sessions. Not a flat log — a knowledge graph with spreading activation. Ask about DayZ, and it connects to GPU deployment, server setup, related debugging sessions."

---

## Szene 3: Architecture Deep-Dive (60s)

**[Show Architecture Diagram — animiert]**

```
┌─────────────────────────────────────────────┐
│              Neural Memory                   │
│                                              │
│  ┌──────────┐  ┌──────────┐  ┌───────────┐  │
│  │ SQLite   │  │ MSSQL    │  │ C++ SIMD  │  │
│  │ Recall   │  │ Graph    │  │ Embeddings│  │
│  │ (semantic│  │ (edges,  │  │ (1024d    │  │
│  │  search) │  │  nodes)  │  │  bge-m3)  │  │
│  └────┬─────┘  └────┬─────┘  └─────┬─────┘  │
│       │              │              │        │
│  ┌────┴──────────────┴──────────────┴─────┐  │
│  │         Dream Engine (Background)       │  │
│  │  NREM: Strengthen active, weaken dead   │  │
│  │  REM:  Discover bridges, find patterns  │  │
│  │  Insight: Community detection            │  │
│  └─────────────────────────────────────────┘  │
│                                              │
│  ┌─────────────────────────────────────────┐  │
│  │      LSTM + kNN Pattern Learning        │  │
│  │  Predicts next relevant memory          │  │
│  │  Multi-signal re-ranking                │  │
│  └─────────────────────────────────────────┘  │
└─────────────────────────────────────────────┘
```

Voiceover:
> "Three storage layers. SQLite for fast semantic search. MSSQL for graph operations — 125,000 edges, 1,100 nodes. C++ SIMD for embedding computation — bge-m3, 1024 dimensions, on GPU."

---

## Szene 4: Live Demo — Remember & Recall (60s)

**[Terminal: Live Demo]**

```bash
# Store a memory
> neural_remember "Deployed ComfyUI with Z-Image Turbo on RTX 4090. 
  14.8GB VRAM free after embedding model smart-eject."
Stored: id=24312

# Recall — semantic search
> neural_recall "GPU memory management"
[
  {"id": 24312, "similarity": 0.94, 
   "content": "Deployed ComfyUI with Z-Image Turbo..."},
  {"id": 19847, "similarity": 0.87,
   "content": "Smart eject: 2.1GB freed after 20s idle..."},
  {"id": 21033, "similarity": 0.82,
   "content": "NVIDIA NIM key for SVD XT 1.1 generation..."}
]

# Think — explore connections
> neural_think 24312 --depth 3
Graph traversal: 12 connected memories
├── ComfyUI setup (direct)
│   ├── WanVideo 2.2 turbo I2V
│   └── SVD XT 1.1 configuration
├── GPU management (direct)
│   ├── nftables rules for Ollama
│   └── Embed server UNIX socket architecture
└── DayZ server (2 hops via GPU topic)
    ├── Mod compilation on same GPU
    └── LBMaster admin integration
```

Voiceover:
> "Not just keyword search. Spreading activation traverses the knowledge graph. Ask about GPU memory, it connects to ComfyUI, to DayZ server setup, to firewall rules. Context that builds itself."

---

## Szene 5: Dream Engine — Autonomous Consolidation (45s)

**[Terminal: `journalctl --user -u hermes-gateway | grep dream`]**

```
09:07:07 - dream_engine - INFO - Dream cycle triggered: idle=30s, new=2178
09:07:24 - dream_engine - INFO - Dream complete: 16.7s 
  | NREM: 1815 strengthened / 0 pruned
  | REM: 0 bridges  
  | Insights: 25 communities detected
```

**[Show dream engine code — NREM/REM/Insight phases]**

Voiceover:
> "While you're idle, the Dream Engine runs. NREM phase replays recent memories, strengthens active connections, prunes dead weight. REM phase searches for bridges between isolated clusters. Insight phase detects communities — 25 knowledge groups found automatically. Like sleep for your AI."

---

## Szene 6: Embed Server — Smart GPU Management (30s)

**[Terminal: nvidia-smi before/after]**

```bash
# Before: Model on GPU
$ nvidia-smi --query-gpu=memory.used --format=csv
3,068 MiB

# Eject to CPU (auto after 20s idle)
> embed eject
[embed-server] Ejected to CPU (freed GPU)

# After: GPU free
$ nvidia-smi --query-gpu=memory.used --format=csv
908 MiB

# Next embed call: auto-reload (407ms)
> embed "test"
[embed-server] Reloaded to GPU
Result: 1024d vector in 0.4s
```

Voiceover:
> "Embedding model is 2.1 gigabytes. Can't have that sitting on GPU forever. Smart eject moves it to CPU after 20 seconds idle. Next request? 400 milliseconds to reload. Your GPU stays free for actual work — image generation, video, inference."

---

## Szene 7: C++ Performance (30s)

**[Terminal: Benchmark output]**

```bash
$ ./bench_vector_ops
Vector operations (1024d, 1M ops):
  Dot product:  0.8ms (SIMD AVX2)
  Cosine sim:   1.2ms (SIMD AVX2)
  Batch 1000:   12ms (parallel)

$ python3 -c "from cpp_bridge import NeuralMemoryCpp; ..."
C++ bridge: libneural_memory.so loaded
MSSQL init: OK (14,803 vectors, 125,242 edges)
Store: 0.3ms/vector (vs 2.1ms pure Python)
```

Voiceover:
> "Critical paths are C++ with SIMD intrinsics. AVX2 dot products in under a millisecond. The Python bridge wraps it cleanly — 7x faster than pure Python. 14,800 vectors, 125,000 edges — all indexed."

---

## Szene 8: Production Stack (30s)

**[Show running system overview]**

```bash
$ systemctl --user status hermes-gateway
● Active: active (running) — PID 435137

$ ps aux | grep -E "hermes|ollama|mssql|embed"
hermes      gateway run --replace     # Messaging bridge
ollama      serve                      # Local LLM inference  
mssql       sqlservr                   # Graph database
python      embed-server               # Shared embedding server
python      neural-dashboard           # Live monitoring

$ curl -s localhost:8443 | head -5
# Neural Memory Dashboard — real-time 3D knowledge graph
```

Voiceover:
> "Running in production. Gateway handles Discord, Telegram, CLI simultaneously. Ollama for local inference. MSSQL for graph operations. Shared embed server across all sessions. Live dashboard at localhost:8443."

---

## Szene 9: Call to Action (15s)

**[Terminal: Git log, Star count]**

```bash
$ git log --oneline -5
1e65fd9 fix: add_bridge MERGE — prevent duplicate key race
5f8373c fix: reduce embed client timeouts — 10s default
8024517 fix: connection_history UPSERT
6c0f6a4 docs: add MSSQL troubleshooting sections
85ca91d fix(mssql): vector_dim, legacy_id, GraphNodes_v2

$ gh repo view itsXactlY/neural-memory
⭐ Star this project
🔗 github.com/itsXactlY/neural-memory
```

Voiceover:
> "Open source. Production-tested. Battle-scarred code — every bug fixed is a lesson learned and saved. Star it. Fork it. Build on it."

---

## Produktionsschritte

### 1. Terminal Recordings (VHS)

```ruby
# scene1-hook.tape
Output scene1-hook.mp4
Set FontSize 18
Set Width 1200
Set Height 600
Set Theme "Dracula"
Type@100ms "Every AI agent forgets."
Sleep 2s
Enter
Type@100ms "Restart the conversation — everything's gone."
Sleep 2s
Enter
Type@100ms "2,000 memories. 240,000 connections."
Sleep 2s
Enter
Type@100ms "All in RAM. All ephemeral."
Sleep 3s
```

### 2. Architecture Diagrams (Excalidraw)

- Speichere als `.excalidraw` JSON
- Animieren mit [excalidraw-animate](https://github.com/excalidraw/excalidraw-animate)
- Export als SVG → in Video-Editor importieren

### 3. Voiceover

```bash
# Hermes TTS für Draft
hermes tts "Every AI agent forgets. Restart the conversation — everything's gone."

# Oder ElevenLabs für Production-Quality
```

### 4. Schnitt

- Terminal-Szenen: Hard-Cuts, keine Übergänge (Tech-Stil)
- Diagramme: Fade-In, 3s Hold, Fade-Out
- Voiceover: Immer über Terminal-Aufnahmen
- Musik: Lo-fi / Ambient, leise, keine Vocals
- Untertitel: Weiße Sans-Serif, Schatten, unten zentriert

### 5. Export

- YouTube: 1080p60, H.264, 16:9
- GitHub README: GIF-Loops der Key-Szenen (asciinema → GIF)
- Twitter/X: 60s Cut der Szene 4 (Live Demo)

---

## Timeline

| Szene | Dauer | Inhalt | Tool |
|-------|-------|--------|------|
| 1 Hook | 30s | Das Problem | VHS + Voiceover |
| 2 Lösung | 30s | Neural Recall Demo | VHS + Voiceover |
| 3 Architektur | 60s | Diagram + Erklärung | Excalidraw + OBS |
| 4 Live Demo | 60s | remember/recall/think | VHS + Voiceover |
| 5 Dream Engine | 45s | Logs + Code | VHS + Voiceover |
| 6 Embed Server | 30s | GPU Management | VHS + Voiceover |
| 7 C++ Performance | 30s | Benchmarks | VHS + Voiceover |
| 8 Production | 30s | Running Stack | VHS + Voiceover |
| 9 CTA | 15s | GitHub Link | VHS |
| **Total** | **~5:30** | | |

---

## Referenzen — Gute Tech Demo Videos

- **Fireship "100 Seconds"** — Schnell, dicht, visuell. Perfektes Template.
- **3Blue1Brown** — Animations für komplexe Konzepte (Matrix, Neural Networks)
- **ThePrimeagen** — Terminal-First, authentisch, keine Floskeln
- **NetworkChuck** — Energiegeladen, Schritt-für-Schritt
- **Tauri "in 100 Seconds"** — Kompaktes Repo-Showcase

**Unser Stil:** Fireship-Dichte + Primeagen-Authentizität + eigene Terminal-Demos.
