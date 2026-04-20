# PULSE Deep arXiv Research — Erweiterungs-Roadmap

> **Datum:** 2026-04-17
> **Method:** 3 Wellen arXiv API Search (22 Queries, ~93 Papers), Semantic Scholar Citations
> **Fokus:** Wie kann PULSE v0.0.3 (10 Quellen, 9.370 LoC, stdlib-only) systematisch erweitert werden?

---

## Zusammenfassung

PULSE hat heute: **10 Quellen, 5-Signal Scoring, WRRF, 3-Pass Dedup, Self-Learning Source Weights, Neural Memory Integration.**

Die arXiv-Recherche zeigt **7 konkrete Erweiterungsfelder**, jedes mit fundierter akademischer Grundlage.

---

## 1. INTELLIGENTER QUERY PLANNER (LLM-basiert)

### Was wir haben
- Heuristischer Planner + optionaler LLM Planner (Ollama/OpenRouter)
- Intent Detection (prediction, comparison, person_research, etc.)

### Was die Forschung sagt

**SelRoute** [2604.02431] — Query-Type-Aware Routing for Long-Term Conversational Memory Retrieval
- Kernidee: Unterschiedliche Query-Typen brauchen unterschiedliche Retrieval-Strategien
- Routing-Entscheidung VOR dem Retrieval spart 60-80% Latenz
- **PULSE-Transfer:** Query-Typen (breaking news, academic deep-dive, prediction market scan) sollten EIGENE Retrieval-Pfade haben, nicht einen universalen.

**SubSearch** [2604.07415] — Intermediate Rewards for Unsupervised Guided Reasoning in Complex Retrieval
- Komplexe Queries profitieren von Zwischenschritt-Belohnungen
- Multi-step Reasoning über Retrieved Content mit Reward-Signalen
- **PULSE-Transfer:** Bei `--depth deep` Queries in Sub-Queries aufteilen, Zwischenergebnisse bewerten, dann synthetisieren.

**Probe-then-Plan** [2603.15262] — Environment-Aware Planning for Industrial E-commerce Search
- "Blindness-Latency Dilemma": Zu früh planen = blind, zu spät planen = langsam
- Lösung: Erst probe (schnelle Quellen checken), dann plan (strategisch suchen)
- **PULSE-Transfer:** Schnelle Quellen (HN, Reddit API) zuerst abfragen, deren Ergebnisse den Search-Plan für langsamere Quellen (ArXiv, YouTube Transcripts) leiten lassen.

### Konkrete Implementierung: `lib/query_router.py`

```python
class QueryRouter:
    """Route queries to optimal source subsets based on type + probe results."""

    ROUTES = {
        'breaking_news': ['reddit', 'hackernews', 'news', 'rss'],
        'academic_deep': ['arxiv', 'semantic_scholar', 'openalex', 'github'],
        'prediction': ['polymarket', 'metaculus', 'manifold', 'reddit'],
        'technical_comparison': ['github', 'arxiv', 'hackernews', 'stackoverflow'],
        'sentiment_pulse': ['reddit', 'bluesky', 'lobsters', 'news'],
    }

    def route(self, query, probe_results=None):
        # 1. Classify query type
        # 2. Probe fast sources first
        # 3. Adjust route based on probe signal strength
        # 4. Return ordered source list with depth budget
```

---

## 2. PREDICTION MARKET SIGNAL EXTRACTION

### Was wir haben
- Polymarket scraper via public API
- Enhanced Polymarket Deep Scan (keyword matching, category presets)

### Was die Forschung sagt

**PolySwarm** [2604.03888] — Multi-Agent LLM Framework for Prediction Market Trading
- Multi-Agent System analysiert Märkte parallel: News-Agent, Sentiment-Agent, Technical-Agent
- Latenz-Arbitrage: Schnellere Informationsverarbeitung = bessere Prognosen
- **PULSE-Transfer:** Statt einfacher Keyword-Matching: Multi-Agent Analysis für Polymarket-Märkte.
  - Agent 1: Scan market descriptions for sentiment shift
  - Agent 2: Cross-reference with Reddit/HN discussions
  - Agent 3: Check news coverage volume
  - Combine signals into confidence score

**ParlayMarket** [2603.22596] — Automated Market Making for Parlay-style Joint Contracts
- Korrelationen zwischen verbundenen Märkten erkennen
- Joint probability estimation across related markets
- **PULSE-Transfer:** Finde Korrelationen zwischen Polymarket-Märkten (z.B. "Trump wins 2026" ↔ "Tariff policy changes") und gewichte sie gemeinsam.

### Konkrete Implementierung: Verbesserung von `polymarket_deep_scan.py`

```python
class PolymarketAnalyzer:
    """Multi-signal analysis for prediction markets."""

    def analyze_market(self, market, cross_sources):
        # 1. Sentiment from news/social (PULSE already has sources)
        # 2. Volume anomaly detection (sudden spikes = new info)
        # 3. Cross-market correlation (related events)
        # 4. Recency-weighted signal aggregation
        return enriched_market_with_confidence
```

---

## 3. DEDUPLICATION UPGRADE (GPU-beschleunigt)

### Was wir haben
- 3-Pass Dedup: URL exact → Content hash → Cosine similarity
- Pure Python, CPU-only

### Was die Forschung sagt

**FED** [2501.01046] — Fast and Efficient Dataset Deduplication with GPU Acceleration
- MinHash/LSH auf GPU: 10-50x schneller als CPU
- Für PULSE relevant wenn Ergebnisse > 1000 Items
- **PULSE-Transfer:** Optional GPU-Dedup wenn CUDA verfügbar, sonst Fallback auf aktuelle CPU-Methode. FED's Bucket-Sizing-Strategie kann auch auf CPU angewendet werden.

**AQR-HNSW** [2602.21600] — Accelerating ANN Search via Density-aware Quantization
- HNSW + Product Quantization = schnelle Ähnlichkeitssuche
- **PULSE-Transfer:** Für PULSE's Cosine Similarity Dedup Phase 3: HNSW-Index statt O(n²) Pairwise-Vergleich. Bei 500+ Ergebnissen wird das relevant.

### Konkrete Implementierung: Verbesserung von `lib/dedupe.py`

```python
class EnhancedDeduplicator:
    """3-pass dedup with optional acceleration."""

    def dedup(self, results, threshold=0.85):
        # Pass 1: URL exact match (unchanged)
        # Pass 2: Content hash (unchanged)
        # Pass 3: HNSW-accelerated cosine similarity
        #   - If GPU available: use FED-style bucket approach
        #   - Else: use sorted nearest-neighbor cutoff (O(n log n) vs O(n²))
```

---

## 4. ENGAGEMENT SCORING ERWEITERUNG

### Was wir haben
- 5-Signal Scoring: Local Relevance (30%), Freshness (20%), Engagement (25%), Velocity (10%), Source Quality (15%)
- Platform-spezifische Metriken (upvotes, points, views, stars)

### Was die Forschung sagt

**Retentive Relevance** [2510.07621] — Capturing Long-Term User Value in Recommendation Systems
- Klicks und Likes sind noisy und kurzfristig
- Retentive Relevance misst: Kommt der User WIEDER, weil der Content gut war?
- **PULSE-Transfer:** Tracke welche Quellen/topics zu wiederholten Suchen führen. Source Quality Weight sollte nicht nur Baseline sein, sondern "Retentive Value" — hat diese Quelle bei ähnlichen Themen schon mal gute Ergebnisse geliefert?

**Bonsai** [2509.10776] — Intentional and Personalized Social Media Feeds
- Engagement-Maximierung ≠ User-Value
- Nutzer wollen Kontrolle über Feed-Prioritäten
- **PULSE-Transfer:** User-Configurable Source Weights. Statt feste 15% Source Quality: User kann sagen "bei politischen Themen: Polymarket 40%, News 30%, Reddit 20%, Rest 10%".

### Konkrete Implementierung: Erweiterung von `lib/score.py`

```python
class EnhancedScorer:
    """7-signal scoring with retentive relevance."""

    WEIGHTS = {
        'local_relevance': 0.25,      # Reduced from 0.30
        'freshness': 0.15,             # Reduced from 0.20
        'engagement': 0.20,            # Reduced from 0.25
        'velocity': 0.10,              # Unchanged
        'source_quality': 0.10,        # Reduced from 0.15
        'retentive_value': 0.10,       # NEW: did this source help before?
        'cross_source_confirmation': 0.10,  # NEW: same story from multiple sources = higher trust
    }
```

---

## 5. RECURSIVE/ITERATIVE RETRIEVAL

### Was wir haben
- Single-pass: Query → Sources → Score → Render
- `--depth deep` erweitert Query, aber kein Multi-Step Retrieval

### Was die Forschung sagt

**SubSearch** [2604.07415] — Intermediate Rewards for Unsupervised Guided Reasoning
- Komplexe Fragen brauchen mehrere Retrieval-Schritte
- Jeder Schritt hat ein Reward-Signal (relevante Info gefunden?)
- **PULSE-Transfer:** Für `--depth deep`:
  1. Erste Runde: Top-K Ergebnisse holen
  2. Analyse: Welche Sub-Aspekte fehlen?
  3. Zweite Runde: Gezielte Queries für fehlende Aspekte
  4. Bis Coverage-Schwelle erreicht oder Budget erschöpft

**Don't Retrieve, Navigate** [2604.14572] — Distilling Enterprise Knowledge into Navigable Agent Skills
- RAG behandelt Modelle als passive Konsumenten
- Besser: Agent navigiert den Korpus, weiß was er schon hat
- **PULSE-Transfer:** PULSE merkt sich: "Für Topic X habe ich schon Reddit+HN Ergebnisse, aber keine akademische Perspektive" → gezielt ArXiv nachsuchen.

### Konkrete Implementierung: `lib/iterative_retrieval.py`

```python
class IterativeRetriever:
    """Multi-step retrieval with coverage tracking."""

    def retrieve_deep(self, query, max_rounds=3):
        results = []
        coverage = CoverageTracker()

        for round_num in range(max_rounds):
            # 1. Identify gaps in current coverage
            gaps = coverage.identify_gaps(results, query)

            if not gaps:
                break  # Sufficient coverage

            # 2. Targeted retrieval for gaps
            gap_results = self.targeted_retrieve(gaps)

            # 3. Merge and re-score
            results = self.merge_and_rescore(results, gap_results)
            coverage.update(results)

        return results
```

---

## 6. CONCEPT DRIFT & TREND DETECTION

### Was wir haben
- Freshness Score (20% Gewicht)
- Fixed lookback window (default 30 Tage)

### Was die Forschung sagt

**Drift-Aware Online Dynamic Learning** [2604.09358] — Nonstationary Multivariate Time Series
- Concept Drift Detection: Verteilung ändert sich über Zeit
- Adaptive Fenstergrößen statt fester Lookback
- **PULSE-Transfer:** Statt fester `--lookback 30`: Auto-detect ob ein Topic gerade "hot" ist → kürzeres Fenster für Trending Topics, längeres für etablierte Themen.

**Multi-Agent Analysis for Market Trend Prediction** [2510.08268] — Cryptocurrency Markets
- 24/7 Märkte brauchen Real-Time Signal Processing
- Multi-Agent kombiniert News, Social, Technical signals
- **PULSE-Transfer:** Für "breaking" Topics: Real-Time Mode mit 5-Minuten-Polling statt einmaligem Fetch.

### Konkrete Implementierung: Erweiterung von `lib/score.py`

```python
class AdaptiveLookback:
    """Dynamically adjust lookback based on topic velocity."""

    def get_lookback(self, topic, cache):
        # Check recent result density for this topic
        recent_density = cache.result_density(topic, days=7)

        if recent_density > 100:  # Hot topic
            return 7   # Short window, freshest results
        elif recent_density > 20:  # Active topic
            return 14
        else:  # Established/slow topic
            return 30  # Default
```

---

## 7. MULTI-AGENT RESEARCH PIPELINE

### Was wir haben
- Single-agent: Ein PULSE-Lauf = ein Query-Durchlauf
- Keine Parallelisierung über Agenten

### Was die Forschung sagt

**HLER** [2603.07444] — Human-in-the-Loop Economic Research via Multi-Agent Pipelines
- Agents spezialisieren sich: Data Collector, Analyzer, Synthesizer, Critic
- Human-in-the-Loop für Quality Gates
- **PULSE-Transfer:** PULSE Crew für Deep Research:
  - Agent 1: Sammelt rohe Ergebnisse aus allen Quellen
  - Agent 2: Filtert und scored (aktueller PULSE)
  - Agent 3: Synthetisiert zu einer kohärenten Analyse
  - Agent 4: Critique — was fehlt? Welche Quellen fehlen?

**ARISE** [2511.17689] — Agentic Rubric-Guided Iterative Survey Engine
- Rubrik-basierte Qualitätssicherung
- Iterative Verbesserung bis Quality-Rubrik erfüllt
- **PULSE-Transfer:** Output-Qualität messen gegen eine Coverage-Rubrik:
  - "Habe ich alle relevanten Perspektiven abgedeckt?"
  - "Gibt es Widersprüche zwischen Quellen?"
  - "Welche Stimme fehlt?"

**SCP** [2512.24189] — Science Context Protocol for Global Autonomous Agents
- Standard für Agent-zu-Agent Wissensaustausch
- **PULSE-Transfer:** PULSE Ergebnisse als strukturierte JSON exportieren (`--emit=json` existiert schon), damit andere Agenten sie weiterverarbeiten können.

### Konkrete Implementierung: `lib/research_crew.py`

```python
class ResearchCrew:
    """Multi-agent deep research pipeline."""

    def deep_research(self, query):
        # Agent 1: Broad collection (all sources, --depth default)
        raw_results = self.collector.gather(query)

        # Agent 2: Gap analysis
        gaps = self.analyzer.find_gaps(raw_results, query)

        # Agent 3: Targeted deep-dive on gaps
        gap_results = self.specialist.fill_gaps(gaps)

        # Agent 4: Synthesis + critique
        report = self.synthesizer.merge_critique(raw_results, gap_results)

        return report
```

---

## 8. NEUE QUELLEN (aus der Forschung abgeleitet)

### Quellen die fehlen aber akademisch belegt wertvoll sind:

| Quelle | Warum | Referenz |
|--------|-------|----------|
| **Semantic Scholar** | Akademische Paper + Citation-Netzwerk | PULSE hat ArXiv, aber nicht Citation-basierte Relevanz |
| **OpenAlex** | Open Academic Graph, 250M+ Werke | [2603.16974] Multi-Modal Knowledge Graphs |
| **StackExchange** | Technische Q&A, Experten-Signal | Direkt relevant für technical_comparison Queries |
| **Bluesky (AT Protocol)** | Dezentraler Twitter-Ersatz, wachsend | [extended sources existiert schon] |
| **Manifold Markets** | Play-money prediction markets | Kombiniert mit Polymarket für Volumen-Vergleich |
| **Metaculus** | Wissenschaftliche Vorhersagen | Höhere Qualität als Polymarket für akademische Topics |
| **Dev.to** | Developer Blog Posts | Niedrig-Schwelle Technical Content |
| **Lemmy** | Dezentraler Reddit-Ersatz | Alternative Community-Perspektive |

---

## PRIORISIERTE ROADMAP

### Phase 1: Quick Wins (1-2 Tage)
1. **Query Router** (`lib/query_router.py`) — Route queries to optimal source subsets
2. **Adaptive Lookback** — Dynamic window based on topic velocity
3. **Cross-Source Confirmation Bonus** — Same story from 3+ sources = higher trust score

### Phase 2: Core Erweiterungen (3-5 Tage)
4. **Iterative Retrieval** — Multi-step `--depth deep` with gap analysis
5. **Retentive Relevance** — Track source performance over time
6. **Prediction Market Enrichment** — Multi-signal Polymarket analysis

### Phase 3: Advanced (5-7 Tage)
7. **Multi-Agent Research Crew** — Specialized agents for deep research
8. **HNSW-accelerated Dedup** — O(n log n) instead of O(n²) for large result sets
9. **Coverage Rubric** — Automated quality assessment of research output

### Phase 4: Ecosystem (laufend)
10. **Activate Extended Sources** — Bluesky, Dev.to, Lemmy, Manifold, Metaculus, OpenAlex, Semantic Scholar, StackExchange
11. **Cross-Source Knowledge Graph** — Entity linking across sources
12. **PULSE ↔ Neural Memory Deep Integration** — Research results auto-store in Neural Memory

---

## QUELLENVERZEICHNIS (Top Papers)

| ID | Title | Relevance |
|----|-------|-----------|
| 2604.02431 | SelRoute: Query-Type-Aware Routing | Query Planner |
| 2604.07415 | SubSearch: Intermediate Rewards | Iterative Retrieval |
| 2604.03888 | PolySwarm: Multi-Agent Prediction Markets | Polymarket Enhancement |
| 2604.14572 | Don't Retrieve, Navigate | Agent-Skill-based RAG |
| 2603.20034 | CoverageBench: Information Coverage | Quality Measurement |
| 2504.18375 | Bandit on the Hunt: Dynamic Crawling | Source Selection |
| 2501.01046 | FED: Fast Deduplication | Dedup Performance |
| 2510.07621 | Retentive Relevance | Engagement Scoring |
| 2603.15262 | Probe-then-Plan | Search Planning |
| 2603.27910 | GAAMA: Graph Augmented Memory | Memory Integration |
| 2604.09358 | Drift-Aware Online Learning | Trend Detection |
| 2603.07444 | HLER: Multi-Agent Research | Research Crew |
| 2511.17689 | ARISE: Agentic Survey Engine | Quality Rubrics |
| 2604.05859 | When Do We Need LLMs for Bandits | Bandit Selection |
| 2602.08067 | LLM Bandits for Streaming Recs | Adaptive Source Weights |
| 2602.21600 | AQR-HNSW: Accelerated ANN | Similarity Search |
| 2603.23989 | CoCR-RAG: Context Reconstruction | Result Synthesis |

---

*Generiert durch 3-Welle arXiv Deep Research, ~93 Papers analysiert.*
*PULSE v0.0.3 + Neural Memory (4173 Memories) + Hermes Agent.*
