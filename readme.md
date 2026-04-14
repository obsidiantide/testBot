# Git Commit Bot

Automated bot for generating commits with random changes and optional push to remote.

## Usage

Run the bot to create commits:
```bash
python commit_bot.py
```

## Configuration

Edit `commit_bot.py` to customize:
- `delay`: Delay between commits in seconds (default: 3)
- `enable_push`: Enable push to remote repository (default: False)
- `push_every`: Push every N commits (default: 10)
- `commit_messages`: List of commit message templates
- `file_templates`: File content templates

Example:
```python
bot = CommitBot(repo_path, delay=3, enable_push=True, push_every=5)
```

## Features

- Creates random changes in files (readme.md, config.json, utils.py)
- Generates different commit messages
- Configurable delay between commits
- Automatic timestamp in commit messages
- Optional push to remote repository
- Pushes every N commits or on stop
# Auto-generated at 2026-04-14 12:38:21.239075
# Auto-generated at 2026-04-14 12:38:45.966748
# Auto-generated at 2026-04-14 12:39:14.417216
# Auto-generated at 2026-04-14 12:39:20.206340
# Auto-generated at 2026-04-14 12:39:22.052571