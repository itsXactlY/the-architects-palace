# AI MODEL WAR DEEP DIVE — April 18, 2026

## 1. GEMMA 4 — ARCHITECTURE & BENCHMARKS

### Model Family (4 variants)
- **31B Dense** — Flagship, maximized quality. Runs unquantized at 16-bit on a single 80GB H100. At 4-bit fits on 24GB GPUs (RTX 4090, RX 7900 XTX).
- **26B-A4B MoE** — 128 experts + 1 shared expert, activates only 8 experts (3.8B params) per token. Sweet spot for local inference.
- **E4B (8B total, 4.5B effective)** — Per-Layer Embeddings (PLE) for edge/mobile. Supports audio input.
- **E2B (5.1B total, 2.3B effective)** — Smallest, runs on Raspberry Pi / smartphones.

### Key Architecture Details
- **MoE Architecture (26B-A4B)**: 128 experts, only 3.8B active params per token. Effective quality ~10B dense equivalent.
- **256K context window** on 31B and 26B-A4B models
- **128K context** on E2B/E4B edge models
- **Native function/tool calling** built-in
- **Multimodal**: Vision input on all variants, audio input on E2B/E4B
- **Apache 2.0 license** (major upgrade from restrictive Gemma license)
- **"Advanced reasoning"** with configurable thinking modes
- **140+ language support**

### Benchmark Scores
- **31B Dense**: 85.2% MMLU Pro, 89.2% AIME 2026, Elo ~1451
- **26B-A4B MoE**: 82.6% MMLU Pro, 88.3% AIME 2026, Elo ~1441
- The 26B-A4B achieves competitive Elo with models having 10-40x more total parameters (Qwen 3.5 397B-A17B ~1450 Elo, GLM-5 ~1457 Elo, Kimi-K2.5 ~1457 Elo with 1000B+ params)

### Real-World Performance
- M4 Pro MacBook Pro 48GB: **51 tokens/sec** with Gemma 4 26B-A4B Q4_K_M
- TTFT: 1.5 seconds
- Model fits in 17.99 GB (Q4_K_M quantization)
- 48K context window with 2 parallel requests supported

### Community Reception
- 1812 pts / 474 comments HN ("Google releases Gemma 4 open models")
- 406 pts / 103 comments ("Running Gemma 4 locally with LM Studio")
- 295 pts / 186 comments ("Google Gemma 4 Runs Natively on iPhone")

---

## 2. CLAUDE CODE LEAK — FULL DETAILS

### How It Happened
- Anthropic shipped a .map (source map) file alongside Claude Code npm package
- Discovered by Chaofan Shou, March 31, 2026
- Package pulled but widely mirrored before removal
- Second accidental exposure in a week (model spec leak preceded it)
- Possible cause: Bun bug (oven-sh/bun#28001) — source maps served in production mode

### Major Revelations

#### Anti-Distillation: Fake Tool Injection
- `ANTI_DISTILLATION_CC` flag in claude.ts sends `anti_distillation: ['fake_tools']`
- Server silently injects decoy tool definitions into system prompt
- PURPOSE: Poison training data for competitors recording API traffic
- **EASILY BYPASSED**: MITM proxy or `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` env var

#### Undercover Mode (undercover.ts)
- Strips all Anthropic internal references in non-internal repos
- **Line 15: "There is NO force-OFF. This guards against model codename leaks."**
- Can force ON with `CLAUDE_CODE_UNDERCOVER=1` but never OFF
- **IMPLICATION**: AI-authored commits from Anthropic employees in OSS have NO indication AI wrote them

#### Frustration Detection (userPromptKeywords.ts)
- Regex detecting user profanity/frustration (wtf|ffs|omfg|shit(ty|tiest)? etc.)
- Faster and cheaper than inference call for sentiment analysis

#### Native Client Attestation (system.ts)
- API requests include `cch=00000` placeholder, Bun's native HTTP stack overwrites with hash
- Server validates hash to confirm real Claude Code binary
- **Basically DRM for API calls** — technical enforcement behind OpenCode legal fight
- Only works in official Bun binary; can be disabled via env var

#### KAIROS: Unreleased Autonomous Agent Mode
- `/dream` skill for "nightly memory distillation"
- Background daemon workers, GitHub webhook subscriptions, cron every 5 min
- **Biggest product roadmap leak** — always-on background agent

#### Other
- 250K wasted API calls/day from auto-compact failures (fixed with MAX_CONSECUTIVE_AUTOCOMPACT_FAILURES=3)
- April Fools: Tamagotchi-style companion system (18 species, rarity tiers, 1% shiny chance)
- print.ts: 5,594 lines with a single 3,167-line function, 12 levels of nesting

---

## 3. RECENT MAJOR MODEL RELEASES

- **Google Gemma 4** (Apr 2, 2026): Apache 2.0, 4 variants, MoE 26B-A4B + 31B dense
- **Qwen 3.5** (Feb-Mar 2026): Small and Medium series, 397B-A17B MoE at ~1450 Elo
- **OpenAI GPT-OSS** (Aug 2025): 20B and 120B open models, first since 2019
- **Mistral Speech** (Mar 26, 2026): Open-source speech generation model
- **GLM-5 / GLM-4.7 Flash**: GLM-5 ~1457 Elo, GLM-4.7 30B MoE for local inference
- **Kimi-K2.5**: ~1457 Elo but needs 1000B+ params (scale approach)
- **Flint** (Apr 16, 2026): 30B fine-tuned for less repetition (community model)

---

## 4. 128GB MINI PC TREND & LOCAL LLM HARDWARE

- **Bosman M5**: 128GB RAM, Ryzen AI MAX+, $1,699 — undercuts all competitors
- **GMKTec EVO-X2**: 128GB variant, beating delayed NVIDIA DGX Spark
- **Apple M4 Max 128GB**: Runs models at laptop wattages, offline
- **Consumer GPU sweet spot**: RTX 4090 (24GB) runs Gemma 4 31B at 4-bit
- **llama.cpp**: Now supports unified system RAM offloading on Linux
- **Anubis OSS**: Building open dataset of real-world LLM performance on Apple Silicon

---

## 5. QUANTIZATION BREAKTHROUGHS

- **Tq-KV (TurboQuant for KV)**: Rust implementation for GGUF models — new attention cache quantization
- **GGUF format** remains dominant for local inference
- **MLX quantization** gaining ground for Apple Silicon
- **Q4_K_M** sweet spot: Gemma 4 26B-A4B = 17.99 GB with good quality
- llama.cpp unified RAM offloading extends model reach on limited VRAM

---

## 6. HARDWARE: BLACKWELL vs AMD MI300X vs APPLE M4 ULTRA

- **NVIDIA RTX PRO 6000 Blackwell**: Top inference performance, enterprise pricing. RTX 5060 Ti bringing Blackwell to consumer price points.
- **AMD MI300X**: 192GB HBM3 — largest memory in single accelerator. Best value for pure inference but ROCm lags CUDA.
- **Apple M4 Ultra**: Expected 192GB+ unified memory. Best power efficiency. Software ecosystem (MLX, llama.cpp) maturing.
- **DGX Spark delayed**: Opening window for mini PC competitors.

---

## 7. OPEN SOURCE vs CLOSED SOURCE MOMENTUM

### Open Source Winning
1. Gemma 4 (Apache 2.0) — Google's most permissive open release
2. GPT-OSS — OpenAI's first open models since 2019
3. Qwen 3.5 — Alibaba's aggressive open releases
4. Chinese model onslaught (Moonshot AI, Alibaba, Z.AI) rivaling GPT-5/Claude

### The Apache 2.0 Shift
- Gemma 4's license change is most significant — enterprises can deploy without fear
- Broader industry shift toward permissive open-source licensing

### Closed Source Still Leads on Frontier
- Claude, GPT-5, Gemini still at absolute top for complex reasoning
- But gap closing fast — Gemma 4 31B Elo ~1451 competitive for many tasks
- MoE architectures letting smaller open models punch above weight

---

## 8. THE STATE OF THE AI MODEL WAR

**OPEN SOURCE is the clear winner of the moment:**
1. Gemma 4's MoE efficiency + Apache 2.0 license
2. Chinese model pressure (Qwen 3.5, GLM-5)
3. 128GB mini PCs making local inference practical
4. MoE architectures: 26B models competing with 400B+ dense models

**Claude Code leak** reveals impressive products AND anti-competitive technical measures (anti-distillation, client attestation, undercover mode). KAIROS autonomous agent is the biggest roadmap leak.

**Hardware democratization**: $1,699 mini PCs, Apple M4 laptops at 51 tok/s, llama.cpp RAM offloading — capable local AI no longer just for enthusiasts.

**MoE revolution** is the defining architectural trend. Gemma 4 26B-A4B, Qwen 3.5 35B-A3B, GLM 4.7 Flash all use MoE for dramatically better quality-per-FLOP.
