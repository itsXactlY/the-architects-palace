# PULSE Free Public APIs & Data Sources - Research Compilation
# Compiled: April 2026
# For: PULSE multi-source research engine expansion

================================================================================
1. FREE SEARCH APIs (No Auth or Generous Free Tier)
================================================================================

[Brave Search API]
  URL: https://brave.com/search/api/
  Provides: Web search results with titles, URLs, descriptions
  Auth: API key (free)
  Rate Limits: 2,000 queries/month, 1 query/sec
  PULSE Value: HIGH - Already in PULSE. Primary web search.

[DuckDuckGo Instant Answer API]
  URL: https://api.duckduckgo.com/?q=QUERY&format=json
  Provides: Instant answers, abstracts, related topics
  Auth: None
  Rate Limits: Generous (be respectful)
  PULSE Value: MEDIUM - Quick facts and definitions

[Wikipedia API (MediaWiki)]
  URL: https://en.wikipedia.org/w/api.php
  Provides: Article search, content, summaries, links
  Auth: None
  Rate Limits: No hard limit, respect User-Agent
  PULSE Value: HIGH - Encyclopedic knowledge base

[Wikidata SPARQL]
  URL: https://query.wikidata.org/sparql
  Provides: Structured knowledge base, entity relationships
  Auth: None
  Rate Limits: Reasonable use, cache results
  PULSE Value: HIGH - Structured factual data

[Internet Archive Wayback Machine CDX API]
  URL: https://web.archive.org/cdx/search/cdx?url=URL&output=json
  Provides: Historical snapshots of web pages
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Historical context, deleted content

[SearXNG (Self-Hosted Meta-Search)]
  URL: https://github.com/searxng/searxng
  Provides: Meta-search engine aggregating 70+ search engines
  Auth: None (self-hosted)
  Rate Limits: Unlimited (your own server)
  PULSE Value: VERY HIGH - Game-changer: run your own meta-search

================================================================================
2. FREE SOCIAL MEDIA APIs / Data Sources
================================================================================

[Reddit (Public JSON)]
  URL: https://www.reddit.com/r/SUBREDDIT/HOT.json
  Provides: Posts, comments, scores, user data
  Auth: None (public JSON)
  Rate Limits: ~60 req/min
  PULSE Value: HIGH - Already in PULSE

[Hacker News (Algolia API)]
  URL: https://hn.algolia.com/api/
  Provides: Full search of HN stories, comments, users
  Auth: None
  Rate Limits: ~10,000 requests/hour
  PULSE Value: HIGH - Already in PULSE

[Lobsters]
  URL: https://lobste.rs/hottest.json
  Provides: Tech link aggregation (stories, comments, scores, tags)
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Already in PULSE

[Lemmy (Federated Reddit Alternative)]
  URL: https://HOST/api/v3/post/list
  Provides: Posts, comments, communities across federated instances
  Auth: None for reading
  Rate Limits: Varies by instance
  PULSE Value: MEDIUM - Growing fediverse community

[Mastodon (Federated Microblogging)]
  URL: https://INSTANCE/api/v1/timelines/public
  Provides: Public timeline posts, hashtags, user info
  Auth: None for public data
  Rate Limits: 300 req/5 min per IP
  PULSE Value: MEDIUM - Large fediverse, trending topics

[Bluesky (AT Protocol)]
  URL: https://public.api.bsky.app/xrpc/
  Provides: Posts, feeds, user profiles via AT Protocol
  Auth: None for public data
  Rate Limits: ~30 req/min unauthenticated
  PULSE Value: HIGH - Growing fast, fully open API

[4chan (Read-Only)]
  URL: https://a.4cdn.org/BOARD/catalog.json
  Provides: Threads, posts, images from 4chan boards
  Auth: None
  Rate Limits: ~1 req/10 sec per board
  PULSE Value: LOW-MEDIUM - Cultural pulse

[Dev.to API]
  URL: https://dev.to/api/
  Provides: Developer blog articles, comments, tags
  Auth: None (optional key for higher limits)
  Rate Limits: 30 req/min
  PULSE Value: MEDIUM - Developer community content

[Stack Exchange API]
  URL: https://api.stackexchange.com/2.3/
  Provides: Q&A from StackOverflow (170+ sites)
  Auth: Key (free, optional)
  Rate Limits: 300/day without key, 10,000 with
  PULSE Value: HIGH - Developer Q&A with scores

[Product Hunt API]
  URL: https://api.producthunt.com/v2/api/graphql
  Provides: New product launches, votes, comments
  Auth: OAuth (free account)
  Rate Limits: Generous
  PULSE Value: MEDIUM - Tech product launches

[Discord Bot API]
  URL: https://discord.com/developers/docs/intro
  Provides: Server messages, channels (for bots you run)
  Auth: Bot token (free)
  Rate Limits: Varies by endpoint
  PULSE Value: LOW - Requires joining servers

================================================================================
3. FREE ACADEMIC / RESEARCH APIs
================================================================================

[arXiv (Atom API)]
  URL: https://export.arxiv.org/api/query?search_query=QUERY
  Provides: Research paper metadata, abstracts, authors, PDFs
  Auth: None
  Rate Limits: ~1 req/3 sec recommended
  PULSE Value: HIGH - Already in PULSE. Core academic source.

[OpenAlex]
  URL: https://api.openalex.org/works?search=QUERY
  Provides: 250M+ scholarly works, authors, institutions, citations
  Auth: None (polite pool with mailto:email)
  Rate Limits: 100k/day, 10/sec with polite pool
  PULSE Value: VERY HIGH - Massive open academic database

[Semantic Scholar]
  URL: https://api.semanticscholar.org/graph/v1/paper/search
  Provides: Papers, citations, abstracts, TLDR summaries
  Auth: None (free key recommended)
  Rate Limits: 100 without key, 1 req/sec with
  PULSE Value: HIGH - AI-focused, citation graphs, TLDRs

[PubMed / NCBI E-utilities]
  URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  Provides: Biomedical literature, abstracts, full text
  Auth: None (key for higher rates)
  Rate Limits: 3 req/sec without, 10/sec with free key
  PULSE Value: HIGH - Medical/biomedical research

[CORE (Open Access Research)]
  URL: https://api.core.ac.uk/v3/search/works?q=QUERY
  Provides: Full-text open access research papers
  Auth: API key (free registration)
  Rate Limits: Varies
  PULSE Value: HIGH - Full-text access to open research

[CrossRef]
  URL: https://api.crossref.org/works?query=QUERY
  Provides: DOI metadata for 140M+ scholarly works
  Auth: None (polite pool with mailto:)
  Rate Limits: ~50/sec with polite pool
  PULSE Value: HIGH - Comprehensive paper metadata

[DBLP]
  URL: https://dblp.org/search/publ/api?q=QUERY&format=json
  Provides: CS publication metadata, authors, venues
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - CS publications specifically

[SHARE (Open Research)]
  URL: https://share.osf.io/api/v2/search/
  Provides: Research activity data across institutions
  Auth: None
  Rate Limits: Reasonable
  PULSE Value: MEDIUM - Aggregated research metadata

[Kaggle API]
  URL: https://www.kaggle.com/docs/api
  Provides: Datasets, notebooks, competitions
  Auth: API key (free account)
  Rate Limits: Varies
  PULSE Value: MEDIUM - ML/AI dataset discovery

[NASA ADS]
  URL: https://api.adsabs.harvard.edu/v1/search/query
  Provides: Astronomy/astrophysics papers, citations
  Auth: Free API key (OAuth)
  Rate Limits: 5000 requests/day
  PULSE Value: MEDIUM - Astrophysics niche

================================================================================
4. FREE NEWS / RSS Aggregation Sources
================================================================================

[NewsAPI.org]
  URL: https://newsapi.org/v2/everything?q=QUERY
  Provides: Headlines from 150K+ sources
  Auth: API key (free)
  Rate Limits: 100 req/day, 24-hour delay
  PULSE Value: HIGH - Already in PULSE

[The Guardian Open Platform]
  URL: https://content.guardianapis.com/search?q=QUERY&api-key=KEY
  Provides: Full Guardian content, articles, tags
  Auth: API key (free)
  Rate Limits: 12 calls/sec, 5000/day
  PULSE Value: MEDIUM - High-quality journalism

[New York Times APIs]
  URL: https://developer.nytimes.com/apis
  Provides: Article search, top stories, archive
  Auth: API key (free)
  Rate Limits: 500 req/day, 5 req/min
  PULSE Value: MEDIUM - Prestigious news source

[Currents API]
  URL: https://currentsapi.services/api/search
  Provides: Latest news from various sources
  Auth: API key (free)
  Rate Limits: 600 req/day
  PULSE Value: MEDIUM - Global news

[GNews API]
  URL: https://gnews.io/api/v4/search?q=QUERY
  Provides: News from Google News sources
  Auth: API key (free)
  Rate Limits: 100 req/day
  PULSE Value: MEDIUM - Google News results

[MarketAux]
  URL: https://api.marketaux.com/v1/news/all
  Provides: Stock market news with sentiment
  Auth: API key (free)
  Rate Limits: 100 req/month
  PULSE Value: MEDIUM - Financial news + sentiment

[Inshorts News API]
  URL: https://github.com/cyberboysumanjay/Inshorts-News-API
  Provides: News summaries
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Quick news summaries

[RSS/Atom Feeds (Direct)]
  Provides: Any site RSS/Atom feed
  Auth: None
  Rate Limits: Varies by site
  PULSE Value: VERY HIGH - Universal content aggregation
  Key feeds to add:
    - TechCrunch: https://techcrunch.com/feed/
    - ArsTechnica: https://feeds.arstechnica.com/arstechnica/index
    - The Verge: https://www.theverge.com/rss/index.xml
    - Wired: https://www.wired.com/feed/rss
    - MIT Tech Review: https://www.technologyreview.com/feed/
    - Nature: https://www.nature.com/nature.rss
    - Science: https://www.science.org/action/showFeed?type=etoc&feed=rss
    - Phys.org: https://phys.org/rss-feed/
    - Slashdot: https://slashdot.org/slashdot.rss
    - GitHub Blog: https://github.blog/feed/
    - OpenAI Blog: https://openai.com/blog/rss.xml
    - DeepMind Blog: https://deepmind.google/blog/rss.xml
    - Google AI Blog: https://blog.google/technology/ai/rss/

================================================================================
5. FREE PREDICTION MARKET APIs
================================================================================

[Polymarket (Gamma API)]
  URL: https://gamma-api.polymarket.com/markets
  Provides: Market data, prices, volumes, outcomes
  Auth: None
  Rate Limits: Generous
  PULSE Value: HIGH - Already in PULSE

[Manifold Markets]
  URL: https://api.manifold.markets/v0/markets
  Provides: Play-money prediction markets, 1M+ markets
  Auth: None
  Rate Limits: 1000 req/day
  PULSE Value: HIGH - Huge market coverage, no auth

[Metaculus]
  URL: https://www.metaculus.com/api/posts/
  Provides: Forecast questions, community predictions
  Auth: None for public data
  Rate Limits: Reasonable
  PULSE Value: HIGH - Expert forecasting community

[Kalshi]
  URL: https://trading-api.kalshi.com/trade-api/v2/
  Provides: Regulated prediction market data
  Auth: API key (free registration)
  Rate Limits: Varies
  PULSE Value: MEDIUM - Real-money, regulated

[PredictIt]
  URL: https://www.predictit.org/api/marketdata/all/
  Provides: Political prediction markets
  Auth: None
  Rate Limits: Reasonable
  PULSE Value: LOW-MEDIUM - Political predictions

================================================================================
6. FREE DEVELOPER / CODE APIs
================================================================================

[GitHub REST API]
  URL: https://api.github.com/
  Provides: Repos, code search, users, issues, PRs
  Auth: None (60/hr) or token (5000/hr)
  Rate Limits: 60/hr unauth, 5000/hr with token
  PULSE Value: VERY HIGH - Already in PULSE

[GitLab API]
  URL: https://gitlab.com/api/v4/projects?search=QUERY
  Provides: Repos, issues, merge requests
  Auth: None for public projects
  Rate Limits: 600 req/min
  PULSE Value: MEDIUM - Alternative code hosting

[PyPI API]
  URL: https://pypi.org/pypi/PACKAGE/json
  Provides: Python package metadata, versions
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Python ecosystem

[npm Registry]
  URL: https://registry.npmjs.org/PACKAGE/latest
  Provides: Node.js package metadata
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - JavaScript ecosystem

[Crates.io API]
  URL: https://crates.io/api/v1/crates?q=QUERY
  Provides: Rust package registry
  Auth: None (User-Agent required)
  Rate Limits: 1 req/sec
  PULSE Value: LOW-MEDIUM - Rust ecosystem

[Docker Hub API]
  URL: https://hub.docker.com/v2/search/repositories/?query=QUERY
  Provides: Container image search
  Auth: None for search
  Rate Limits: Reasonable
  PULSE Value: MEDIUM - Container/deployment trends

================================================================================
7. FREE GOVERNMENT / OPEN DATA APIs
================================================================================

[US Data.gov]
  URL: https://api.data.gov/
  Provides: US government datasets
  Auth: API key (free)
  Rate Limits: 1000 req/hour
  PULSE Value: MEDIUM - Government data

[Census.gov API]
  URL: https://api.census.gov/data/
  Provides: US demographic, economic data
  Auth: API key (free)
  Rate Limits: 500 req/day
  PULSE Value: MEDIUM - Demographics

[FRED (Federal Reserve Economic Data)]
  URL: https://api.stlouisfed.org/fred/series/search
  Provides: US economic time series
  Auth: API key (free)
  Rate Limits: 120 req/min
  PULSE Value: MEDIUM - Economic indicators

[Federal Register API]
  URL: https://www.federalregister.gov/api/v1/documents.json
  Provides: US regulations, executive orders
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Policy tracking

[USGS Earthquake API]
  URL: https://earthquake.usgs.gov/fdsnws/event/1/
  Provides: Real-time earthquake data
  Auth: None
  Rate Limits: Generous
  PULSE Value: LOW-MEDIUM - Disaster data

[NASA APIs]
  URL: https://api.nasa.gov/
  Provides: Astronomy, Mars photos, asteroids
  Auth: Key (free/DEMO_KEY)
  Rate Limits: 1000 req/hour
  PULSE Value: LOW-MEDIUM - Space science

[World Bank API]
  URL: https://api.worldbank.org/v2/
  Provides: Global development indicators
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Global economics

[FBI Wanted API]
  URL: https://api.fbi.gov/wanted/v1/list
  Provides: FBI wanted persons
  Auth: None
  Rate Limits: Reasonable
  PULSE Value: LOW - Safety data

================================================================================
8. OTHER VALUABLE DATA SOURCES
================================================================================

[CoinGecko]
  URL: https://api.coingecko.com/api/v3/
  Provides: Crypto prices, market cap, social data
  Auth: None
  Rate Limits: 10-30 req/min
  PULSE Value: MEDIUM - Crypto + social signals

[Internet Archive]
  URL: https://archive.org/advancedsearch.php
  Provides: Books, videos, audio, software archive
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Historical archive

[Microlink.io]
  URL: https://api.microlink.io/?url=URL
  Provides: URL metadata extraction
  Auth: None (free tier)
  Rate Limits: 50 req/day
  PULSE Value: HIGH - Link metadata enrichment

[Open Library]
  URL: https://openlibrary.org/search.json?q=QUERY
  Provides: Book metadata, covers
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Book discovery

[WallstreetBets Sentiment]
  URL: https://dashboard.nbshare.io/apps/reddit/api/v1/stocks/
  Provides: WSB stock mentions and sentiment
  Auth: None
  Rate Limits: Generous
  PULSE Value: MEDIUM - Retail investor sentiment

[Open Sanctions]
  URL: https://api.opensanctions.org/search?q=QUERY
  Provides: Sanctions, watchlists data
  Auth: None
  Rate Limits: Generous
  PULSE Value: LOW - Due diligence

[Nobel Prize API]
  URL: https://api.nobelprize.org/2.1/nobelPrizes
  Provides: Nobel laureate data
  Auth: None
  Rate Limits: Generous
  PULSE Value: LOW - Awards data

[Teleport API]
  URL: https://api.teleport.org/api/
  Provides: City quality of life, salaries
  Auth: None
  Rate Limits: Generous
  PULSE Value: LOW - Quality of life

================================================================================
TOP PRIORITY ADDITIONS FOR PULSE
================================================================================

TIER 1 - Immediate High-Value Adds:
  1. OpenAlex - Massive academic database, free, no auth
  2. Semantic Scholar - AI papers with TLDR summaries
  3. Manifold Markets - 1M+ prediction markets, free
  4. Metaculus - Expert forecasting community
  5. Bluesky - Growing social network, open API
  6. Stack Exchange API - 170+ Q&A sites with scores
  7. Lemmy - Federated Reddit alternative
  8. Dev.to - Developer blog content
  9. Microlink.io - URL metadata enrichment
  10. PubMed/NCBI - Biomedical literature

TIER 2 - Strong Adds:
  11. Mastodon - Federated microblogging
  12. CrossRef - Academic paper metadata
  13. GitLab API - Alternative code hosting
  14. SearXNG (self-hosted) - Meta-search aggregation
  15. RSS Feed expansion - 50+ tech/science feeds
  16. FRED - Economic data
  17. CoinGecko - Crypto + social signals
  18. WallstreetBets sentiment API
  19. Federal Register - US policy
  20. World Bank API - Global economics

TIER 3 - Nice to Have:
  21. DBLP - CS bibliography
  22. CORE - Open access papers
  23. Kaggle - ML dataset discovery
  24. Docker Hub - Container trends
  25. GNews - Google News results
  26. Guardian API - Quality journalism
  27. NYT API - Prestigious news
  28. Spaceflight News - Space industry
  29. Nobel Prize API - Awards data
  30. Wikipedia API - Encyclopedic knowledge

================================================================================
INTEGRATION NOTES
================================================================================

No-Auth JSON APIs (easiest to integrate):
  Reddit JSON, HN Algolia, Polymarket, Manifold, Metaculus,
  arXiv, OpenAlex, Lobsters, Lemmy, Bluesky, Mastodon,
  CrossRef, DBLP, Wikipedia, Wikidata, Stack Exchange,
  Microlink, Federal Register, World Bank, CoinGecko

Free API Key Required (easy registration):
  Brave Search, NewsAPI, Semantic Scholar, Guardian, NYT,
  GNews, Currents, MarketAux, CORE, PubMed, FRED, Census

Self-Hosted (unlimited):
  SearXNG - Meta-search aggregating 70+ sources

Rate Limiting Strategy:
  - Implement per-source request queues
  - Cache aggressively with TTL
  - Rotate between sources for same data type
  - Exponential backoff on 429 responses
  - Apply for free API keys where available
