# Personal AI Employee - Bronze Tier

> **Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.**

This is the **Bronze Tier** implementation of the Personal AI Employee hackathon. It provides the foundational layer for your autonomous AI employee.

## Bronze Tier Deliverables ✅

- [x] Obsidian vault with `Dashboard.md` and `Company_Handbook.md`
- [x] One working Watcher script (File System monitoring)
- [x] Qwen Code integration for reading/writing to the vault
- [x] Basic folder structure: `/Inbox`, `/Needs_Action`, `/Done`

## Quick Start

### Prerequisites

| Software | Version | Download |
|----------|---------|----------|
| Python | 3.13+ | [python.org](https://www.python.org/downloads/) |
| Obsidian | v1.10.6+ | [obsidian.md](https://obsidian.md/download) |
| Qwen Code | Latest | [Qwen Code](https://github.com/anthropics/qwen-code) |
| Git | Latest | [git-scm.com](https://git-scm.com/) |

### 1. Install Dependencies

```bash
# Using pip
pip install -r requirements.txt

# Or using uv (recommended)
uv sync
```

### 2. Open the Vault in Obsidian

1. Open Obsidian
2. Click "Open folder as vault"
3. Select the `AI_Employee_Vault` folder in this project
4. You should see `Dashboard.md`, `Company_Handbook.md`, and `Business_Goals.md`

### 3. Start the File System Watcher

```bash
# Navigate to the project directory
cd D:\GIAIC\Hackathon-0\Personal-AI-Employee

# Run the watcher (Windows)
python watchers\filesystem_watcher.py AI_Employee_Vault

# Or with uv
uv run python watchers\filesystem_watcher.py AI_Employee_Vault
```

The watcher will start monitoring the `AI_Employee_Vault/Inbox` folder.

### 4. Test the Watcher

1. **Drop a file** into the `AI_Employee_Vault/Inbox` folder
2. **Watch** as an action file is created in `AI_Employee_Vault/Needs_Action/`
3. **Open Obsidian** to see the new action file

Example:
```bash
# Create a test file
echo "This is a test document for processing" > AI_Employee_Vault/Inbox/test_document.txt
```

### 5. Use Qwen Code to Process Actions

```bash
# Start Qwen Code pointed at your vault
qwen "Check the Needs_Action folder in AI_Employee_Vault and process any pending items. Move completed items to the Done folder."
```

## Project Structure

```
Personal-AI-Employee/
├── AI_Employee_Vault/          # Obsidian vault (open this in Obsidian)
│   ├── Dashboard.md            # Real-time status dashboard
│   ├── Company_Handbook.md     # Rules and guidelines for AI
│   ├── Business_Goals.md       # Goals and metrics tracking
│   ├── Inbox/                  # Drop folder for new files
│   ├── Needs_Action/           # Action files created by watchers
│   ├── Done/                   # Completed tasks archive
│   ├── Plans/                  # AI-generated plans
│   ├── Briefings/              # CEO briefings
│   └── Accounting/             # Financial records
│
├── watchers/
│   ├── base_watcher.py         # Base class for all watchers
│   ├── filesystem_watcher.py   # File system monitor (Bronze Tier)
│   └── ...                     # More watchers in higher tiers
│
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Python project configuration
└── README.md                   # This file
```

## How It Works

### The Watcher Pattern

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Drop File in   │────▶│  FileSystem      │────▶│  Create .md     │
│  Inbox Folder   │     │  Watcher         │     │  Action File    │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Move to Done/  │◀────│  Qwen Code       │◀────│  Human Reviews  │
│  (Complete)     │     │  Processes       │     │  in Obsidian    │
└─────────────────┘     └──────────────────┘     └─────────────────┘
```

### File Flow

1. **Input**: Drop any file into `AI_Employee_Vault/Inbox/`
2. **Detection**: FileSystem Watcher detects the new file
3. **Action File Created**: A `.md` file with metadata is created in `Needs_Action/`
4. **Processing**: Claude Code reads the action file and processes it
5. **Completion**: File is moved to `Done/` when complete

## Usage Examples

### Example 1: Process a Document

1. Drop a PDF or text file into `Inbox/`
2. Watcher creates an action file in `Needs_Action/`
3. Ask Qwen Code to process it:

```bash
qwen "Read the new file in Needs_Action and summarize its contents. Add the summary to a new file in Plans/."
```

### Example 2: Daily Review

```bash
qwen "Review the Dashboard.md and Business_Goals.md files. Update the Dashboard with current counts of items in each folder. Suggest 3 priorities for today."
```

### Example 3: File Organization

```bash
qwen "Check the Done folder and organize files by type. Create an archive index in Accounting/ folder."
```

## Configuration

### Watcher Settings

Edit `watchers/filesystem_watcher.py` to customize:

```python
# Check interval (default: 5 seconds)
check_interval = 5

# Drop folder location (default: vault/Inbox)
drop_folder = "/custom/path"
```

### Logging

Logs are stored in the `logs/` folder:
- `FileSystemWatcher.log` - File watcher activity

## Troubleshooting

### Watcher doesn't start

```bash
# Check Python version
python --version  # Should be 3.13+

# Check dependencies
pip list | grep watchdog
```

### No action files created

1. Ensure the watcher is running (look for "✅ FileSystem Watcher is running...")
2. Check the `logs/FileSystemWatcher.log` for errors
3. Verify the `Inbox` folder path is correct

### Qwen Code errors

```bash
# Verify Qwen Code installation
qwen --version

# Check installation
which qwen  # On Unix/macOS
where qwen  # On Windows
```

## Next Steps (Silver Tier)

To upgrade to Silver Tier, add:

1. **Gmail Watcher** - Monitor email for important messages
2. **WhatsApp Watcher** - Track urgent messages
3. **MCP Server** - Enable external actions (sending emails)
4. **Human-in-the-Loop** - Approval workflow for sensitive actions
5. **Scheduling** - Cron jobs for automated tasks

## Resources

- **Main Documentation**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Obsidian Help**: [help.obsidian.md](https://help.obsidian.md/)
- **Qwen Code Docs**: [Qwen Code Documentation](https://github.com/anthropics/qwen-code)
- **Wednesday Research Meeting**: Zoom link in main documentation

## Support

For questions or issues:
1. Check the main documentation file
2. Review the `Company_Handbook.md` in your vault
3. Join the Wednesday Research Meeting

---

*Built for the Personal AI Employee Hackathon 0 - Building Autonomous FTEs in 2026*
