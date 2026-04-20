# Hermes Agent Self-Improvement Audit — 2026-04-09

## EXECUTIVE SUMMARY
6 parallel subagents analyzed skills, memory, behavior, tools, MemPalace, and communication.
**32 issues found, 3 fixed immediately, 29 require user decision or ongoing work.**

---

## ISSUES FIXED (during this audit)
1. ✅ MEMORY.md consolidated (2,100 → 1,738 chars, 17% reduction)
2. ✅ Duplicate skill deleted (flawless-ui-ux-backend-design-principles_ was identical copy)
3. ✅ Self-improvement skill created for future audits

---

## CRITICAL ISSUES (need user action)

### Config Drift
- `reasoning_effort: xhigh` on non-reasoning model (mimo-v2-pro) — should be `medium` or removed
- `timezone: ''` — empty, breaks cron scheduling
- `system_prompt` conflicts with `personality: architect`
- 25 custom_providers, many with empty API keys (dead weight)
- Compression threshold jumped 0.5→0.72, protect_last_n 20→5 (too aggressive)

### Broken Tools (100% or ~96% failure rate)
- **vision_analyze**: 3/3 failures (auth misconfigured, credits exhausted)
- **MCP mempalace tools**: 24/25 failures (server connection issues)
- **Local model** (gemma-4-26B): kept retrying for 12+ hours while down — no circuit breaker

### Cron Never Executes
- Both jobs (haus-suche, mempalace-compress) show `last_run_at: null`
- Scheduler needs gateway tick every 60s — no systemd timer or daemon mode

---

## HIGH PRIORITY IMPROVEMENTS

### Skills (22 local, 77 bundled)
- 15+ DayZ skills = 68% of local skills (domain bloat)
- dayz-enforce-script-syntax overlaps enforce-script-syntax (merge needed)
- dayz-mod-ui-dev parent is 307 lines (trim to overview)
- btquant-maintenance-routine has hardcoded /home/alca/ paths
- Only 27% of skills have full metadata

### Memory
- USER.md at 96% capacity (1,325/1,375 chars)
- Missing: timezone, OS preference, shell, coding conventions
- Haus-Suche criteria duplicated in both MEMORY.md and USER.md

### Tool Usage
- terminal + read_file = 77% of all calls
- search_files available but grep used instead
- session_search — zero calls observed
- delegate_task — zero calls observed
- execute_code — never used
- PTY mode not used for interactive commands

### MemPalace
- All 19 KG entities have type="unknown", properties="{}"
- Two separate KG databases (external 18 triples, internal 15 triples)
- Missing critical facts: Chihuahua-Rudel, Haus-Suche, Copy-Trading, IP blacklisting
- 40+ of 72 embeddings are raw conversation noise
- No temporal bounds on any KG triple
- Everything flat in "palace/general" — wings/rooms not used

### Communication
- Inconsistent verbosity (7-token to 709-token oscillation)
- Heavy markdown in CLI (won't render)
- User speaks German but agent always responds in English
- Zero MemPalace citations despite protocol requiring it
- Same answers duplicated across sessions

---

## RECOMMENDATIONS (prioritized)

1. Fix vision_analyze auth + MCP mempalace connection
2. Add circuit breaker for dead providers
3. Ensure cron jobs execute (systemd timer or daemon)
4. Merge overlapping DayZ skills
5. Rebuild MemPalace KG with proper entity types
6. Prune dead custom_providers from config
7. Set timezone in config
8. Use session_search and delegate_task more
9. Consolidate MemPalace wings/rooms
10. Add MemPalace citation protocol to agent behavior
