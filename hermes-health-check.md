# Hermes System Health Check
**Timestamp:** $(date)

## System Resources
- **Disk Usage:** 374G used / 432G total (88% used)
- **Memory Usage:** 10Gi used / 31Gi total (32%)
- **Load Average:** 1min: 0.44, 5min: 1.59, 15min: 2.19

## Service Status
- **Hermes Agent:** Running (PID: 2757)
- **Ollama:** Running (PID: 259412) - Responsive
- **Hermes Gateway:** Status unclear (inactive per systemctl, but process visible)

## Notes
- Disk usage at 88% - consider cleanup if trending upward
- Memory and CPU usage within normal ranges
- All core services (agent, ollama) operational
- Gateway may need investigation if messaging functions impaired

---
*Automated report from Hermes Agent*