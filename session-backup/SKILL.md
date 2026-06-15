---
name: session-backup
description: Export Codex chat sessions to clean Markdown files, commit to git, and push to GitHub for backup. Use when the user says "备份会话", "导出会话", "备份到GitHub", "push sessions", or "保存会话记录".
---

# Session Backup

Export all Codex chat sessions (and archived sessions) to clean Markdown files, then commit them to the workspace git repository.

## Workflow

1. Run the export script: `python3 ~/.codex/skills/session-backup/scripts/export_sessions.py`
2. After export, stage and commit all session Markdown files in the workspace:
   ```
   cd ~/Documents/test_chat
   git add 会话记录*.md
   git commit -m "备份: 导出会话记录 $(date +%Y-%m-%d)"
   ```
3. Push is NOT possible from inside Codex's sandbox (network blocked). Remind the user to push from their terminal:
   ```
   cd ~/Documents/test_chat && git push
   ```

## Output Format

Each session becomes a Markdown file named `会话记录_YYYY-MM-DD_标题摘要.md` with:
- Session date and first-message title in header
- Each turn labeled: **👤 用户** / **🤖 Codex**
- Clean UTF-8, no garbled text

## Git Repository

- Repo: `~/Documents/test_chat` (already initialized)
- Remote: `git@github.com:wdianjun/codex-sessions.git` (private)
- Only session Markdown files are tracked

## Post-Commit Auto-Push

To make git push automatic in the terminal (outside Codex sandbox), the repo has a post-commit hook. When the user runs `git commit` in their terminal (with proxy active), `git push` runs automatically.
