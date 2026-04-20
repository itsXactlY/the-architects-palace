# Discord Backup Server - Quick Setup Reference

## Server Overview
- **Name:** backup
- **Purpose:** Disaster recovery documentation and infrastructure monitoring
- **Home Channel:** ops-control-room (Discord home)

## Key Channels for Operations

### Admin & Control
- `admin-control` - Primary admin command center (CURRENT LOCATION)
- `admin-approvals` - Administrative approvals
- `admin-audit-log` - Audit trail
- `admin-bot-debug` - Bot debugging
- `admin-config` - Admin configuration

### Operations
- `ops-control-room` - **Discord home channel** - Main ops hub
- `ops-status` - System status monitoring
- `ops-incidents` - Incident management
- `ops-jobs` - Job tracking

### Trading
- `trading-command` - Trading command center
- `trading-analysis` - Market analysis
- `trading-war-room` - Live trading ops

### Research
- `research-requests` - Research task requests
- `research-output` - Research results

### Development (**IMPORTANT**)
- `dev-control-room` - **WHERE REPORTS SHOULD BE MADE**
- `dev-debugging` - Development debugging
- `dev-code-review` - Code reviews
- `dev-deployments` - Deployment coordination

### Feeds & Monitoring
- `feed-system-health` - System health
- `feed-market-data` - Market data
- `feed-cron-reports` - Cron job logs
- `feed-agent-events` - Agent activity

## Hermes Configuration
Add to `~/.hermes/config.yaml`:
```yaml
discord:
  require_mention: true
  free_response_channels:
    - '1485339913430896883'   # admin-control
    - '1485339988215337192'   # ops-control-room (home)
    - '1485340062387404910'   # trading-command
    - '1485340085628178462'   # trading-analysis
    - '1485340182851883058'   # research-requests
    - '1485340236316807278'   # dev-control-room (reports here)
    - '1485340273524478123'   # dev-debugging
  auto_thread: false
```

## Reporting Protocol
✅ **All reports and updates go to: dev-control-room**

## Channel Count: ~50 channels organized by function:
- Admin (5)
- Operations (6) 
- Trading (8)
- Research (4)
- Development (6)
- Feeds (6)
- Logging (4)
- Security/Info (4)
- News (4)
- Trading Pairs (3)
- Education (1)
- Trading Communities (20+)

## File Locations
- Full documentation: `~/discord-backup.md`
- Channel directory: `~/.hermes/channel_directory.json`
- Hermes config: `~/.hermes/config.yaml`

*For full details, see discord-backup.md*