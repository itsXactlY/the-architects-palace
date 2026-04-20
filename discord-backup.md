# Discord Backup Server Documentation

## Overview
This document describes the structure and purpose of the backup Discord server used for disaster recovery and infrastructure monitoring. The server serves as a 1:1 replica/documentation of the primary Discord infrastructure for use in disaster recovery scenarios.

**Server Name:** `backup`

**Purpose:** Disaster recovery documentation, infrastructure monitoring, and backup communication channels for DayZ server management, BTQuant HFT infrastructure, and related development projects.

## Channel Structure

### 👑 Administrative Control
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| 👑discussion | 1199102469817520233 | General administrative discussions | |
| admin-control | 1485339913430896883 | **Primary admin command center** - Current location | Free response enabled |
| admin-approvals | 1485339927821422643 | Administrative approvals and permissions | |
| admin-audit-log | 1485339939901014296 | Audit trail for admin actions | |
| admin-bot-debug | 1485339957466759362 | Bot debugging and development | |
| admin-config | 1485339969944813751 | Administrative configuration discussions | |

### ⚙️ Operations Control
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| ops-control-room | 1485339988215337192 | **Discord home channel** - Main operations hub | Free response enabled, Home channel |
| ops-status | 1485340006318084157 | System status updates and monitoring | |
| ops-incidents | 1485340016577220749 | Incident reporting and management | |
| ops-approvals | 1485340034671312937 | Operational approvals workflow | |
| ops-daily-briefing | 1485340051100405873 | Daily operations summaries | |
| ops-jobs | 1485340043097935916 | Job tracking and scheduling | |

### 💰 Trading & Finance
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| trading-command | 1485340062387404910 | Trading command center | Free response enabled |
| trading-signals | 1485340073900773406 | Trading signals and alerts | |
| trading-analysis | 1485340085628178462 | Market analysis and research | Free response enabled |
| trading-risk | 1485340108054855781 | Risk management discussions | |
| trading-news | 1485340116988854433 | Financial news and updates | |
| trading-results | 1485340126337962096 | Trading results and performance | |
| trading-backtests | 1485340135494123784 | Backtesting strategy discussions | |
| trading-war-room | 1485340154968146105 | Live trading operations | Free response enabled |

### 🔬 Research & Analysis
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| research-requests | 1485340182851883058 | Research task requests | Free response enabled |
| research-output | 1485340192234799124 | Research results and findings | |
| research-watchers | 1485340205383680021 | Research monitoring and watchlists | |
| research-summaries | 1485340217639698523 | Research summary reports | |

### 💻 Development
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| dev-control-room | 1485340236316807278 | **Development control center** - Reports should be made here | Free response enabled |
| dev-agent-jobs | 1485340245523300444 | Development agent job tracking | |
| dev-code-review | 1485340258345418762 | Code review discussions | |
| dev-debugging | 1485340273524478123 | Development debugging | Free response enabled |
| dev-deployments | 1485340283683082252 | Deployment coordination | |
| dev-test-runs | 1485340294676353224 | Test execution and results | |
| dev-planning | 1485340312879759533 | Development planning and roadmap | |

### 📊 Feeds & Monitoring
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| feed-system-health | 1485340312879759533 | System health monitoring | |
| feed-market-data | 1485340368412348426 | Market data feeds | |
| feed-external-alerts | 1485340382907863317 | External system alerts | |
| feed-cron-reports | 1485340395188654304 | Cron job reports and logs | |
| feed-ingest-log | 1485340408350248982 | Data ingestion logs | |
| feed-agent-events | 1485340427660955659 | Agent activity and event logs | |

### 🔧 Special Purpose Channels
| Channel Name | ID | Purpose | Notes |
|--------------|----|---------|-------|
| 👑discussion | 1199102469817520233 | Administrative discussions | |


## Configuration Reference

### Hermes Configuration (`~/.hermes/config.yaml`)
```yaml
discord:
  require_mention: true
  free_response_channels:
    - '1485339913430896883'   # admin-control (current)
    - '1485339988215337192'   # ops-control-room (Discord home)
    - '1485340062387404910'   # trading-command
    - '1485340085628178462'   # trading-analysis
    - '1485340182851883058'   # research-requests
    - '1485340236316807278'   # dev-control-room
    - '1485340273524478123'   # dev-debugging
  auto_thread: false
```

### Channel Directory
Stored in: `~/.hermes/channel_directory.json`
- Last updated: 2026-03-23T20:07:25.383713
- Contains all channel mappings for the backup server

## Usage Guidelines

### Reporting Procedure
As per user preferences, all reports and operational updates should be made in the **dev-control-room** channel (ID: 1485340236316807278).

### Free Response Channels
The following channels allow the Hermes agent to respond without being mentioned:
- admin-control (current channel)
- ops-control-room (Discord home)
- trading-command
- trading-analysis
- trading-war-room
- dev-control-room
- dev-debugging
- research-requests

### Disaster Recovery Purpose
This server serves as:
1. **Documentation replica** of primary Discord infrastructure
2. **Backup communication channel** during primary server outages
3. **Infrastructure monitoring hub** for DayZ servers and BTQuant systems
4. **Development coordination center** for modding and HFT projects
5. **Archival system** for logs, reports, and operational history

## Setup Instructions for `/discord_setup`

When setting up this backup server in a new environment:

1. **Create the Discord server** named "backup"
2. **Create all channels** listed above with exact names and IDs
3. **Configure Hermes** with the free_response_channels list
4. **Set ops-control-room** as the Discord home channel
5. **Ensure proper permissions** for bot access and message sending
6. **Configure logging channels** to receive appropriate system logs
7. **Set up integrations** with monitoring systems (DayZ, BTQuant, etc.)

## Maintenance Notes
- Channel IDs are specific to this backup server instance
- Regular backups of channel configurations should be maintained
- Monitor logging channels for system health indicators
- Keep development channels active for project coordination
- Ensure trading communities remain engaged for market intelligence

---
*Documentation generated from Hermes channel directory and configuration files*
*Last updated: 2026-03-23 based on live server structure*