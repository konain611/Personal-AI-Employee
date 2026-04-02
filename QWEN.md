# Personal AI Employee Project

## Project Overview

This is a **hackathon project** for building a "Digital FTE" (Full-Time Equivalent) - an autonomous AI employee that manages personal and business affairs 24/7. The project uses **Qwen Code** as the reasoning engine and **Obsidian** (local Markdown) as the management dashboard.

**Tagline:** *Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.*

### Architecture & Tech Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **The Brain** | Qwen Code | Reasoning engine for decision-making |
| **The Memory/GUI** | Obsidian | Local Markdown dashboard for data management |
| **The Senses (Watchers)** | Python scripts | Monitor Gmail, WhatsApp, filesystems to trigger AI |
| **The Hands (MCP)** | Model Context Protocol servers | External actions (emails, payments, social media) |
| **Browser Automation** | Playwright MCP | Web browsing, form submission, scraping |

### Key Concepts

1. **Watcher Pattern**: Lightweight Python scripts run continuously, monitoring inputs and creating actionable `.md` files in `/Needs_Action` folders
2. **Ralph Wiggum Loop**: A Stop hook pattern that keeps Claude iterating until multi-step tasks are complete
3. **Human-in-the-Loop (HITL)**: Sensitive actions require approval via file movement (`/Pending_Approval` → `/Approved`)
4. **Business Handover**: Autonomous auditing that generates "Monday Morning CEO Briefing" reports

## Directory Structure

```
Personal-AI-Employee/
├── .qwen/skills/           # Qwen Code skills (e.g., browsing-with-playwright)
├── .gitattributes          # Git text file normalization
├── skills-lock.json        # Skills dependency lock file
├── QWEN.md                 # This file - project context
└── Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md  # Main documentation
```

### Expected Vault Structure (to be created)

```
AI_Employee_Vault/
├── Dashboard.md            # Real-time summary
├── Company_Handbook.md     # Rules of engagement
├── Business_Goals.md       # Q1/Q2 objectives and metrics
├── Inbox/                  # Raw incoming items
├── Needs_Action/           # Items requiring processing
│   ├── email/
│   ├── whatsapp/
│   └── file_drop/
├── In_Progress/            # Currently being worked on
├── Pending_Approval/       # Awaiting human approval
├── Approved/               # Approved actions ready for execution
├── Done/                   # Completed tasks
├── Plans/                  # Claude-generated plans
├── Briefings/              # CEO briefing reports
└── Accounting/
    └── Current_Month.md    # Transaction logs
```

## Building and Running

### Prerequisites

| Component | Version | Purpose |
|-----------|---------|---------|
| Claude Code | Active subscription | Primary reasoning engine |
| Obsidian | v1.10.6+ | Knowledge base & dashboard |
| Python | 3.13+ | Sentinel scripts & orchestration |
| Node.js | v24+ LTS | MCP servers & automation |
| GitHub Desktop | Latest | Version control |

### Hardware Requirements

- **Minimum**: 8GB RAM, 4-core CPU, 20GB free disk space
- **Recommended**: 16GB RAM, 8-core CPU, SSD storage
- **For always-on**: Dedicated mini-PC or cloud VM

### Setup Commands

```bash
# 1. Create Obsidian vault
mkdir AI_Employee_Vault
cd AI_Employee_Vault
mkdir Inbox Needs_Action In_Progress Pending_Approval Approved Done Plans Briefings Accounting

# 2. Verify Qwen Code
qwen --version

# 3. Set up Python environment (using uv)
uv init
uv add watchdog google-api-python-client playwright

# 4. Install Playwright browsers
playwright install

# 5. Start Playwright MCP server
bash .qwen/skills/browsing-with-playwright/scripts/start-server.sh

# 6. Verify Playwright MCP
python .qwen/skills/browsing-with-playwright/scripts/verify.py
```

### Running Watchers

```bash
# Gmail Watcher (background)
python watchers/gmail_watcher.py &

# WhatsApp Watcher (background)
python watchers/whatsapp_watcher.py &

# Filesystem Watcher (background)
python watchers/filesystem_watcher.py &
```

### Starting Qwen Code Loop

```bash
# Start Qwen Code for autonomous task completion
qwen "Process all files in /Needs_Action, move to /Done when complete"
```

## Development Conventions

### Coding Style

- **Python**: Follow PEP 8, use type hints
- **Markdown**: Use YAML frontmatter for metadata
- **File Naming**: `snake_case.py` for scripts, `YYYY-MM-DD_Description.md` for notes

### Testing Practices

- Watcher scripts should have verification scripts (e.g., `verify.py`)
- Test MCP server connectivity before running workflows
- Use logging for all watcher operations

### Agent Skills

All AI functionality should be implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). Use the `skills-lock.json` to track installed skills.

### Git Workflow

- Use GitHub Desktop for version control
- Commit frequently with descriptive messages
- Keep secrets out of version control (`.env`, tokens, sessions)

## Hackathon Tiers

| Tier | Time | Deliverables |
|------|------|--------------|
| **Bronze** | 8-12 hours | Obsidian vault, 1 watcher, basic Claude integration |
| **Silver** | 20-30 hours | 2+ watchers, MCP server, HITL workflow, scheduling |
| **Gold** | 40+ hours | Full integration, Odoo accounting, social media, Ralph Wiggum loop |
| **Platinum** | 60+ hours | Cloud deployment, 24/7 operation, A2A upgrade |

## Key Files

| File | Purpose |
|------|---------|
| `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md` | Main hackathon documentation with architecture blueprints |
| `skills-lock.json` | Tracks installed Qwen Code skills |
| `.qwen/skills/browsing-with-playwright/SKILL.md` | Playwright MCP usage guide |
| `.qwen/skills/browsing-with-playwright/scripts/` | Server lifecycle scripts |

## Useful Commands

```bash
# Stop Playwright MCP server
bash .qwen/skills/browsing-with-playwright/scripts/stop-server.sh

# Check server status
pgrep -f "@playwright/mcp"

# MCP client call example
python .qwen/skills/browsing-with-playwright/scripts/mcp-client.py call \
  -u http://localhost:8808 \
  -t browser_snapshot \
  -p '{}'
```

## Resources

- **Wednesday Research Meeting**: Weekly meetings at 10:00 PM PKT on Zoom
- **Zoom**: [https://us06web.zoom.us/j/87188707642](https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1)
- **YouTube**: [https://www.youtube.com/@panaversity](https://www.youtube.com/@panaversity)
