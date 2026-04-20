# SmolVM × Neural Memory Stack — Feasibility Analysis

## Date: April 18, 2026

---

## The Vision

Package the ENTIRE Neural Memory + MSSQL backend as a single `.smolmachine` executable.
Unpack. Boot. Have a full Neural Memory system running in <200ms. Zero dependencies.

---

## Current Neural Memory Stack (What Needs Packaging)

```
Layer 1: Database
  └── MSSQL Server (Linux) — ODBC, T-SQL procs, ~450-700 MB installed

Layer 2: C++ Engine
  └── libneural_memory.so — AVX2 SIMD, ODBC client, ~2 MB

Layer 3: Python Orchestration
  ├── neural_memory.py — Memory class
  ├── cpp_bridge.py — ctypes wrapper
  ├── dream_engine.py — NREM/REM/Insight phases
  ├── dream_mssql_store.py — MSSQL dream backend
  ├── mssql_store.py — MSSQL persistence
  ├── embed_provider.py — Embedding backend (BAAI/bge-m3, ~2.4 GB)
  └── deps: pyodbc, sentence-transformers, torch, numpy

Layer 4: Hermes Integration
  ├── plugins/memory/neural/ — Plugin files
  ├── UNIX socket (embed.sock) — shared embedding server
  └── Gateway communication

Resource Profile (Production):
  - MSSQL: ~500 MB RAM (min), 1-2 GB recommended
  - Embedding model (bge-m3): ~2.4 GB GPU or ~3 GB RAM (CPU)
  - Python runtime + deps: ~200 MB
  - Neural Memory data: variable (currently ~284 MB in prod)
  - TOTAL: ~4-7 GB RAM minimum
```

---

## SmolVM Architecture (What We'd Use)

```
smolvm pack create
  ├── OCI base image (Alpine or custom)
  ├── Layer: MSSQL Server + ODBC driver
  ├── Layer: C++ libneural_memory.so
  ├── Layer: Python 3.12 + deps
  ├── Layer: Neural Memory plugin + scripts
  ├── Layer: Embedding model (bge-m3)
  ├── Layer: Init scripts (start MSSQL, start embed server, start dream)
  └── Output: neural-memory.smolmachine (single binary)

smolvm machine run
  ├── libkrun hypervisor (macOS: Hypervisor.framework, Linux: KVM)
  ├── Custom minimal kernel (libkrunfw)
  ├── <200ms boot
  ├── Elastic memory (virtio balloon)
  ├── Egress filtering (only allow specific hosts)
  └── SSH agent forwarding
```

---

## Feasibility Matrix

| Component | Feasible? | Difficulty | Notes |
|-----------|-----------|------------|-------|
| MSSQL Server in VM | YES | Medium | Official Docker images exist (~700 MB compressed) |
| C++ libneural_memory.so | YES | Easy | Just copy .so + ODBC config |
| Python orchestration | YES | Easy | Standard Python + pip install |
| Embedding model | YES | Easy | ~2.4 GB file, just include it |
| .smolmachine packaging | YES | Medium | OCI layers, need custom Dockerfile |
| <200ms boot | PARTIAL | Hard | MSSQL startup takes 5-15s even in containers |
| Elastic memory | YES | Easy | virtio balloon handles this |
| Cross-platform | YES | Easy | SmolVM supports macOS + Linux |
| Egress filtering | YES | Easy | SmolVM has `--allow-host` |
| Single executable | YES | Easy | That's literally what .smolmachine is |

**VERDICT: FULLY FEASIBLE — but MSSQL cold boot is the bottleneck, not SmolVM.**

---

## The Real Problem: MSSQL Boot Time

SmolVM boots in <200ms. But MSSQL Server needs 5-15 seconds to initialize.
The VM is fast; the database inside it isn't.

### Solutions (in order of preference):

**Option A: SQLite-Only Mode (INSTANT)**
- Ship SQLite as primary, not MSSQL
- C++ SQLite backend already exists (fallback mode)
- Boot: <200ms. Neural Memory ready instantly.
- Trade-off: No T-SQL procs, no concurrent multi-process access
- For single-user Hermes: THIS IS PROBABLY ENOUGH

**Option B: MSSQL with Pre-Warmed State**
- Take a snapshot of MSSQL after initialization
- Restore from snapshot on boot (like a VM snapshot within a VM)
- Boot: ~2-3s instead of 10-15s
- Complex to implement but possible

**Option C: MSSQL Always-On (Persistent Machine)**
- Use `smolvm machine create/start` instead of pack
- MSSQL stays running across restarts
- No cold boot penalty
- Trade-off: Not a single executable, needs persistent state

**Option D: Hybrid — SQLite Fast Start + MSSQL Hot Swap**
- Boot with SQLite (<200ms, usable immediately)
- Background: start MSSQL, sync data from SQLite
- When MSSQL ready: hot-swap backend pointer
- Best of both worlds: instant start + production database

---

## Recommended Architecture: Option D (Hybrid)

```
neural-memory.smolmachine
│
├── [Boot Phase 0-200ms]
│   ├── libkrun kernel boots
│   ├── Init: start embed_server (loads bge-m3 from bundled model)
│   ├── Init: start neural-memory with SQLite backend
│   └── Result: Neural Memory READY, embeddings working
│
├── [Background Phase 200ms-15s]
│   ├── Start MSSQL Server in background
│   ├── Wait for MSSQL ready (health check on 127.0.0.1:1433)
│   ├── Deploy schema (NeuralMemory, GraphNodes_v2, GraphEdges_v2)
│   ├── Sync SQLite → MSSQL (existing migration tool)
│   └── Swap backend pointer: SQLite → C++ MSSQL
│
├── [Steady State]
│   ├── C++ libneural_memory.so → ODBC → MSSQL (primary)
│   ├── Dream Engine running (NREM/REM/Insight cycles)
│   ├── Embed Server on UNIX socket
│   └── Hermes connects via socket
│
└── [Shutdown]
    ├── Graceful MSSQL shutdown
    ├── Save state snapshot (optional: speed up next boot)
    └── Clean up
```

---

## Dockerfile Strategy

```dockerfile
# Stage 1: Base — Alpine + Python + ODBC
FROM python:3.12-alpine AS base

# Install MSSQL ODBC driver
RUN apk add --no-cache curl gnupg
RUN curl https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > /etc/apk/keys/microsoft.gpg
RUN echo "https://packages.microsoft.com/alpine/3.19/prod" >> /etc/apk/repositories
RUN apk add --no-cache msodbcsql18 unixodbc-dev

# Stage 2: MSSQL Server
FROM mcr.microsoft.com/mssql/server:2022-latest AS mssql

# Stage 3: Final image
FROM base AS final

# Copy MSSQL binaries from official image
COPY --from=mssql /opt/mssql /opt/mssql

# Install Python deps
COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# Copy Neural Memory stack
COPY libneural_memory.so /usr/local/lib/
COPY plugins/memory/neural/ /app/neural/
COPY tools/ /app/tools/
COPY cpp_bridge.py /app/

# Copy embedding model (bge-m3)
COPY models/bge-m3/ /app/models/bge-m3/

# Copy init scripts
COPY scripts/init.sh /app/
COPY scripts/start-mssql.sh /app/
COPY scripts/start-embed-server.sh /app/

# ODBC config
COPY odbcinst.ini /etc/

EXPOSE 1433
ENTRYPOINT ["/app/init.sh"]
```

---

## Smolfile Configuration

```toml
image = "neural-memory:latest"
net = true
cpus = 4
mem = 8192  # 8 GB — MSSQL needs room

[network]
# MSSQL doesn't need external network
# Only embed model downloads need it (first run only)
allow_hosts = ["huggingface.co", "cdn-lfs.huggingface.co"]

[dev]
init = [
    "/app/init.sh"
]

# Volume for persistent data
volumes = ["./data:/var/opt/mssql"]

# Environment
[env]
MSSQL_SERVER = "127.0.0.1"
MSSQL_DATABASE = "NeuralMemory"
MSSQL_USERNAME = "SA"
NEURAL_MEMORY_DB_PATH = "/app/data/memory.db"
NEURAL_EMBEDDING_MODEL = "/app/models/bge-m3"
```

---

## Build & Pack Commands

```bash
# 1. Build Docker image
docker build -t neural-memory:latest .

# 2. Pack into .smolmachine
smolvm pack create --image neural-memory:latest -o ./neural-memory

# 3. Run
./neural-memory run -- net -- sh -c "/app/init.sh"

# Or: persistent machine
smolvm machine create --net --image neural-memory:latest nm-instance
smolvm machine start --name nm-instance
smolvm machine exec --name nm-instance -- python3 /app/neural/test_connection.py
```

---

## Memory Budget (8 GB VM)

| Component | Min RAM | Max RAM | Notes |
|-----------|---------|---------|-------|
| Kernel + agent | 64 MB | 128 MB | libkrun overhead |
| MSSQL Server | 512 MB | 2 GB | Default limit 80% of available |
| Embed model (bge-m3) | 500 MB | 3 GB | CPU mode in VM (no GPU passthrough) |
| Python + neural_memory | 200 MB | 500 MB | Depends on graph size |
| SQLite (temp, during hot swap) | 50 MB | 300 MB | Dropped after MSSQL ready |
| Neural Memory data | 100 MB | 500 MB | Current prod: 284 MB |
| **TOTAL** | **~1.4 GB** | **~6.4 GB** | **Fits in 8 GB default** |

For heavier workloads (10K+ memories, large embeddings):
`smolvm pack create --mem 16384` for 16 GB VM.

---

## Open Questions & Risks

### 1. MSSQL License
MSSQL Server Developer Edition is free for dev/test. For production deployment:
- Express Edition: Free, 1 GB RAM limit, 10 GB DB size
- Standard: Requires license
- **Recommendation**: Use Express for the .smolmachine (1 GB RAM cap is tight but workable for personal use)

### 2. GPU Passthrough
SmolVM (libkrun) does NOT support GPU passthrough. Embedding model runs in CPU mode.
- Impact: Embedding speed ~100-500ms per text (vs ~10-50ms on GPU)
- Mitigation: Use smaller model (all-MiniLM-L6-v2, 80MB vs bge-m3 2.4GB) for the packaged version
- Or: Pre-compute embeddings for known memories, embed on-the-fly only for new content

### 3. Data Persistence
`.smolmachine` is read-only (like a container image). Data needs a volume mount:
- `./data:/var/opt/mssql` for MSSQL data
- `./data/memory.db` for SQLite fallback
- `./data/dream_sessions.db` for dream tracking
- User must create `./data/` directory before first run

### 4. First-Run Model Download
If embedding model isn't bundled (to reduce .smolmachine size):
- First `remember()` call downloads model (~2.4 GB)
- Needs network access to huggingface.co
- Subsequent runs use cached model
- `allow_hosts` must include huggingface.co

### 5. Update Strategy
`.smolmachine` is immutable. Updates = rebuild + repack.
- Option: Mount plugin directory from host for live code updates
- Option: Two-layer architecture (immutable base + mutable overlay)

---

## Comparison: SmolVM vs Alternatives

| Approach | Boot Time | Isolation | Portability | Complexity |
|----------|-----------|-----------|-------------|------------|
| **SmolVM .smolmachine** | <200ms* | Full VM | Single binary | Medium |
| Docker Compose | ~2-5s | Container | Needs Docker | Low |
| systemd service | ~5-15s | None | Needs Linux | Low |
| QEMU snapshot | ~3-10s | Full VM | ~4GB image | High |
| Firecracker | <125ms | Full VM | Needs Linux/KVM | Very High |
| SQLite-only (no MSSQL) | <50ms | None | Single .so | Minimal |

* VM boot; MSSQL adds 5-15s unless using Option D hybrid

---

## Recommendation

**Build Option D (Hybrid SQLite + MSSQL) as a `smolvm pack` artifact.**

Phase 1: SQLite-Only Proof of Concept
- Package just Python + C++ + SQLite + embedding model
- Verify <200ms boot, full Neural Memory working
- Total size: ~3 GB

Phase 2: Add MSSQL Layer
- Add MSSQL to Dockerfile
- Implement hot-swap from SQLite → MSSQL
- Verify data sync works

Phase 3: Production Hardening
- Egress filtering (no external network after first model download)
- Volume mount for data persistence
- Init script health checks
- .smolmachine distribution

Phase 4: Hermes Integration
- Auto-detect .smolmachine vs local install
- `hermes neural install` command downloads + unpacks
- Config wizard for MSSQL credentials

---

## Key Insight

The REAL value isn't "MSSQL in a box." It's:

**"Zero-config Neural Memory for anyone."**

```
curl -sSL neural-memory.ai/install.sh | bash
# <200ms later: full Neural Memory with 2000+ memories, 
# knowledge graph, dream engine, embedding server
# Running. Isolated. Portable.
```

THAT is the product. SmolVM is the delivery mechanism.
