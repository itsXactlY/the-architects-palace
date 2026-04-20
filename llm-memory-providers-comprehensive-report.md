# Comprehensive LLM Memory Provider Report
## As of April 16, 2026

---

## EXECUTIVE SUMMARY

The LLM memory space has exploded. I found 60+ memory providers/services, with 30+ being
dedicated memory systems. The field has matured with benchmark-driven competition (LongMemEval,
LoCoMo, ConvoMem) driving innovation.

---

## TIER 1: MAJOR ESTABLISHED PROVIDERS (10,000+ stars)

### 1. Mem0 (mem0ai/mem0)
- URL: https://github.com/mem0ai/mem0 | https://mem0.ai
- Type: Open source (Apache-2.0) + Commercial hosted platform (YC S24)
- Stars: 53,166
- Storage: Hybrid (local self-hosted or Mem0 Cloud)
- Cost: Free OSS; Cloud has paid tiers
- Architecture: Vector DB + hybrid search (BM25 + semantic), entity extraction
- Key Feature: Universal memory layer; +26% accuracy vs OpenAI Memory; 91% faster, 90% fewer tokens
- Consolidation: Yes (extracts facts from conversations)
- Graph Traversal: No (vector-based)
- External LLM: Yes (for memory extraction)
- Integration: Python/JS SDKs, LangChain, LlamaIndex
- Active: Very active (daily commits)

### 2. MemPalace (MemPalace/mempalace)
- URL: https://github.com/MemPalace/mempalace
- Type: Open source (MIT)
- Stars: 46,718
- Storage: Local (ChromaDB)
- Cost: Free, local only
- Architecture: Raw verbatim storage, Palace metaphor (wings/rooms/closets)
- Key Feature: Highest LongMemEval score ever (96.6% R@5), zero API calls
- Consolidation: No (stores raw conversations verbatim)
- Graph Traversal: Knowledge graph for navigation
- External LLM: Optional (raw mode needs none)
- Integration: Python, MCP server
- Active: Very active

### 3. OpenViking (volcengine/OpenViking)
- URL: https://github.com/volcengine/OpenViking
- Type: Open source (AGPL-3.0) - ByteDance/Volcengine
- Stars: 22,356
- Storage: Local
- Cost: Free
- Architecture: File-system paradigm; L0/L1/L2 tiered context loading
- Key Feature: Context database (not just memory); filesystem paradigm for memories/resources/skills
- Consolidation: Yes (auto session compression)
- Graph Traversal: Yes (directory traversal)
- External LLM: Yes (VLM + embedding models)
- Integration: Python package, Rust CLI
- Active: Very active

### 4. Letta / MemGPT (letta-ai/letta)
- URL: https://github.com/letta-ai/letta | https://letta.com
- Type: Open source (Apache-2.0) + Commercial platform
- Stars: 22,082
- Storage: Hybrid (local or Letta Cloud)
- Cost: Free OSS; Cloud API paid
- Architecture: Stateful agents with memory blocks, OS-inspired paging
- Key Feature: Self-improving agents; model-agnostic
- Consolidation: Yes (self-editing, archival memory)
- Graph Traversal: No
- External LLM: Yes
- Integration: Python/TS SDKs, CLI
- Active: Very active

### 5. Supermemory (supermemoryai/supermemory)
- URL: https://github.com/supermemoryai/supermemory | https://supermemory.ai
- Type: Open source (MIT) + Commercial Cloud
- Stars: 21,843
- Storage: Cloud or self-hosted
- Cost: Free OSS; Cloud has paid tiers
- Architecture: Hybrid (RAG + Memory + User Profiles + Connectors)
- Key Feature: #1 on LongMemEval, LoCoMo, ConvoMem; connectors (Google Drive, Gmail, Notion)
- Consolidation: Yes (auto-extracts facts, handles contradictions)
- Graph Traversal: No
- External LLM: Yes
- Integration: Python/JS SDKs, MCP
- Active: Very active

### 6. Graphiti by Zep (getzep/graphiti)
- URL: https://github.com/getzep/graphiti
- Type: Open source (Apache-2.0)
- Stars: 24,982
- Storage: Local (Neo4j graph DB)
- Cost: Free OSS
- Architecture: Temporal context graphs; entity-relationship-fact triplets with validity windows
- Key Feature: Real-time knowledge graphs; temporal awareness; hybrid retrieval
- Consolidation: Yes (episodic to semantic)
- Graph Traversal: Yes (core design - Neo4j graph DB)
- External LLM: Yes
- Integration: Python SDK, MCP server
- Active: Very active

### 7. Beads (gastownhall/beads)
- URL: https://github.com/gastownhall/beads
- Type: Open source (MIT)
- Stars: 20,795
- Storage: Local (Dolt - version-controlled SQL)
- Cost: Free
- Architecture: Distributed graph issue tracker for AI agents
- Key Feature: Memory decay/compaction; graph links; coding agent focused
- Consolidation: Yes (semantic compaction)
- Graph Traversal: Yes (dependency graph)
- External LLM: No
- Integration: CLI, MCP, Python/Go
- Active: Very active

---

## TIER 2: STRONG PROVIDERS (2,000-15,000 stars)

### 8. Memvid (memvid/memvid)
- URL: https://github.com/mvid/memvid
- Stars: 14,931 | Lang: Rust
- Architecture: Smart Frames (video-encoding-inspired), single-file
- Key Feature: +35% SOTA on LoCoMo; 0.025ms P50 latency

### 9. memU (NevaMind-AI/memU)
- URL: https://github.com/NevaMind-AI/memU
- Stars: 13,354
- Architecture: Memory-as-filesystem (folders=categories, files=memories)
- Key Feature: 24/7 proactive agents; ~1/10 token cost

### 10. Memori (MemoriLabs/Memori)
- URL: https://github.com/MemoriLabs/Memori | https://memorilabs.ai
- Stars: 13,295
- Architecture: Agent-native; LLM/datastore/framework agnostic
- Key Feature: Memory from what agents do, not just what they say

### 11. Cognee (topoteretes/cognee)
- URL: https://github.com/topoteretes/cognee | https://cognee.ai
- Stars: 15,537
- Architecture: Knowledge engine - vector search + graph DB + cognitive science
- Key Feature: 6 lines of code; ontology grounding; multimodal

### 12. Hindsight (vectorize-io/hindsight)
- URL: https://github.com/vectorize-io/hindsight
- Stars: 9,338
- Architecture: SOTA on LongMemEval; multi-provider LLM
- Key Feature: Agent memory that learns; 2-line integration

### 13. MemOS (MemTensor/MemOS)
- URL: https://github.com/MemTensor/MemOS
- Stars: 8,388
- Architecture: Memory OS with persistent skill memory
- Key Feature: +43.70% accuracy vs OpenAI Memory; multi-agent sharing

### 14. DeepLake (activeloopai/deeplake)
- URL: https://github.com/activeloopai/deeplake
- Stars: 9,084
- Architecture: Serverless postgres + multimodal vector store
- Key Feature: AI Data Runtime for Agents

### 15. ByteRover (campfirein/byterover-cli)
- URL: https://github.com/campfirein/byterover-cli
- Stars: 4,533
- Architecture: Context tree with git-like version control
- Key Feature: 96.1% LoCoMo; 22+ AI coding agent integrations

### 16. Zep (getzep/zep)
- URL: https://www.getzep.com
- Stars: 4,432
- Type: Commercial (SOC2 Type 2 / HIPAA compliant)
- Architecture: Temporal knowledge graph; <200ms latency

### 17. MemMachine (MemMachine/MemMachine)
- URL: https://github.com/MemMachine/MemMachine
- Stars: 4,122
- Architecture: Episodic (graph), Profile (SQL), Working memory
- Key Feature: 3 memory types; survives restarts/model changes

### 18. EverMind/EverOS (EverMind-AI/EverOS)
- URL: https://github.com/EverMind-AI/EverOS
- Stars: 4,011
- Architecture: HyperMem (hypergraph) + EverCore (self-organizing)
- Key Feature: Self-evolving agents; biological imprinting inspired

### 19. OpenMemory (CaviraOSS/OpenMemory)
- URL: https://github.com/CaviraOSS/OpenMemory
- Stars: 3,947
- Architecture: Cognitive memory engine; explainable traces
- Key Feature: Sources from GitHub/Notion/Google Drive; VS Code extension

### 20. HippoRAG (OSU-NLP-Group/HippoRAG)
- URL: https://github.com/OSU-NLP-Group/HippoRAG
- Stars: 3,362
- Architecture: Neurobiologically-inspired; knowledge graph + dense retrieval
- Key Feature: NeurIPS'24 paper; hippocampal memory indexing

### 21. SimpleMem (aiming-lab/SimpleMem)
- URL: https://github.com/aiming-lab/SimpleMem
- Stars: 3,233
- Architecture: Semantic lossless compression; multimodal
- Key Feature: Text + image + audio + video memory

### 22. Acontext (memodb-io/Acontext)
- URL: https://github.com/memodb-io/Acontext
- Stars: 3,310
- Architecture: Agent skills as memory layer

### 23. Basic Memory (basicmachines-co/basic-memory)
- URL: https://github.com/basicmachines-co/basic-memory
- Stars: 2,870
- Architecture: Markdown-based knowledge graph; MCP protocol
- Key Feature: Local-first Markdown; schema system; Claude Desktop integration

### 24. Memobase (memodb-io/memobase)
- URL: https://github.com/memodb-io/memobase
- Stars: 2,681
- Architecture: User profile-based long-term memory

### 25. Memary (kingjulio8238/Memary)
- URL: https://github.com/kingjulio8238/Memary
- Stars: 2,577
- Architecture: Knowledge graph with human-like memory (Neo4j/FalkorDB)
- Key Feature: Emulates human memory; supports local LLMs (Ollama)

### 26. Honcho (plastic-labs/honcho)
- URL: https://github.com/plastic-labs/honcho
- Stars: 2,458
- Architecture: Persistent memory layer; Home Assistant integration

### 27. Kernel Memory (microsoft/kernel-memory)
- URL: https://github.com/microsoft/kernel-memory
- Stars: 2,145
- Type: Open source (MIT) - Research project
- Architecture: Memory solution for users/teams/apps (KM2 rewrite)

---

## TIER 3: SPECIALIZED / EMERGING (100-2,000 stars)

### 28. Nocturne Memory (Dataojitori/nocturne_memory)
- Stars: 968 | Visual rollback; MCP server; SQLite/PostgreSQL

### 29. Memoria (matrixorigin/Memoria)
- Stars: 199 | Git for memory - snapshot/branch/merge/rollback; MatrixOne DB

### 30. Memory Palace (AGI-is-going-to-arrive/Memory-Palace)
- Stars: 274 | Long-term memory OS for AI agents

### 31. MoltBrain (nhevers/MoltBrain)
- Stars: 247 | Long-term memory for OpenClaw agents

### 32. ContextKeep (mordang7/ContextKeep)
- Stars: 148 | Infinite long-term memory MCP server

### 33. Agent-MemoryForge (hellangleZ/Agent-MemoryForge)
- Stars: 139 | 7-layer intelligent memory system

### 34. AgentKeeper (Thinklanceai/agentkeeper)
- Stars: 115 | Cross-model memory continuity

### 35. ClawMem (yoloshii/ClawMem)
- Stars: 117 | On-device memory for AI agents

### 36. Vektori (vektori-ai/vektori)
- Stars: 97 | Three-layer sentence graph memory

### 37. Remnic (joshuaswarren/remnic)
- Stars: 55 | Local-first; markdown storage; QMD hybrid search

### 38. Soul (choihyunsus/soul)
- Stars: 63 | Persistent memory for multi-agent systems

### 39. StixDB (Pr0fe5s0r/StixDB)
- Stars: 62 | Self-organizing memory layer

### 40. Remind (sandst1/remind)
- Stars: 73 | Memory layer for AI agents

### 41. Mie (kraklabs/mie)
- Stars: 41 | Persistent memory graph (Go)

### 42. MemFuse (memfuse/memfuse)
- Stars: 23 | Lightning-fast open-source memory layer

### 43. Momo (momomemory/momo)
- Stars: 28 | Self-hostable in Rust, inspired by SuperMemory

### 44. MimiClaw (memovai/mimiclaw)
- Stars: 5,184 | Memory on $5 hardware chip

### 45. Wax (christopherkarani/Wax)
- Single-file memory; sub-millisecond RAG on Apple Silicon

---

## VECTOR DATABASES USED AS MEMORY BACKENDS

### 46. Chroma (chroma-core/chroma)
- Open source vector DB; popular memory backend

### 47. Qdrant
- Open source vector DB (Rust); high-performance

### 48. Weaviate (weaviate/weaviate)
- Stars: 16,012 | Vector + object storage; hybrid search

### 49. Pinecone
- Commercial managed vector DB; serverless

### 50. Vespa (vespa-engine/vespa)
- Stars: 6,874 | AI + Data platform

---

## FRAMEWORK MEMORY MODULES

### 51. LangChain Memory
- ConversationBuffer, Summary, KG, Entity, VectorStore-backed types

### 52. Semantic Kernel (microsoft/semantic-kernel)
- Stars: 27,713 | Memory plugins included

### 53. Haystack (deepset-ai/haystack)
- Stars: 24,845 | AI orchestration with memory components

### 54. AGiXT (Josh-XT/AGiXT)
- Stars: 3,171 | Agent automation with memory management

---

## COMPARISON MATRIX

| Provider | OSS | Graph | Consolidation | External LLM | Benchmark | Cloud |
|----------|-----|-------|---------------|--------------|-----------|-------|
| Mem0 | Y | N | Y | Y | +26% | Y |
| MemPalace | Y | Y | N | Opt | 96.6% | N |
| Letta | Y | N | Y | Y | Y | Y |
| Supermemory | Y | N | Y | Y | #1 x3 | Y |
| Cognee | Y | Y | Y | Y | N | N |
| Memvid | Y | N | N | Part | +35% | N |
| Memori | Y | N | Y | Y | Y | Y |
| memU | Y | Y | Y | Y | N | N |
| MemOS | Y | N | Y | Y | +43% | Y |
| Hindsight | Y | N | Y | Y | SOTA | Y |
| OpenViking | Y | Y | Y | Y | N | N |
| Graphiti | Y | Y | Y | Y | N | Via Zep |
| Zep | N | Y | Y | Y | N | Y |
| ByteRover | Y | Y | Y | Y | 96.1% | Y |
| HippoRAG | Y | Y | Y | Y | Y | N |
| OpenMemory | Y | N | Y | Y | N | N |
| EverMind | Y | Y | Y | Y | Y | N |
| MemMachine | Y | Y | Y | Y | N | Y |

---

## KEY TRENDS (April 2026)

1. Benchmark Wars: LongMemEval, LoCoMo, ConvoMem are standard benchmarks
2. Graph > Vector: Temporal knowledge graphs replacing pure vector search
3. MCP Integration: Nearly every provider supports Model Context Protocol
4. Proactive Memory: Moving from reactive recall to 24/7 intent-aware systems
5. Token Economics: 70-90% token savings claimed by injecting relevant context
6. Multi-Agent Memory: Cross-agent memory sharing is emerging
7. Local-First: Many providers emphasize zero external API calls
8. Version Control: Git concepts applied to memory management

---

Report generated: April 16, 2026
Total providers catalogued: 54
Dedicated memory systems: 45
