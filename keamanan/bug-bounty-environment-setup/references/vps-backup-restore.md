# VPS Backup & Restore for Bug Bounty Environment

When migrating VPS or rebuilding after data loss, these are the critical components to backup and restore.

## What to Backup

| Component | Location | Priority |
|-----------|----------|----------|
| Hermes config | `/root/.hermes/config.yaml` | ✅ CRITICAL |
| Hermes skills | `/root/.hermes/skills/` | ✅ CRITICAL |
| Hermes memory | `/root/.hermes/profiles/default/memories/` | ✅ CRITICAL |
| Hermes sessions | `/root/.hermes/profiles/default/sessions/` | ✅ CRITICAL |
| 9Router database | `/root/.9router/` (entire dir) | ✅ CRITICAL |
| Wallet files | `/root/wallets.txt` | ✅ CRITICAL |
| .bashrc (env vars) | `/root/.bashrc` | ✅ CRITICAL |
| .env files | Any `*/.env` under `/root` | ✅ CRITICAL |
| PM2 config | `ecosystem.config.js` | ⚠️ If using PM2 |
| Crontab | `crontab -l` | ⚠️ If using cron |

## What NOT to Backup (reinstall instead)

- Go runtime → reinstall from go.dev
- Recon tools (subfinder, nuclei, etc) → `go install` from fresh
- Foundry binaries → re-download from GitHub releases
- Slither → `pip install slither-analyzer`
- Node.js/npm → reinstall via system package manager
- 9Router npm package → `npm install -g 9router`
- Hermes binary → re-run installer

## Backup Script

```bash
#!/bin/bash
# File: /root/backup_hermes.sh
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/root/hermes-backup-$DATE"
mkdir -p "$BACKUP_DIR"

cp /root/.hermes/config.yaml "$BACKUP_DIR/config.yaml"
cp -r /root/.hermes/skills "$BACKUP_DIR/skills" 2>/dev/null || true
cp -r /root/.hermes/profiles "$BACKUP_DIR/profiles" 2>/dev/null || true
cp -r /root/.9router "$BACKUP_DIR/9router" 2>/dev/null || true
cp /root/wallets.txt "$BACKUP_DIR/wallets.txt" 2>/dev/null || true
cp /root/.bashrc "$BACKUP_DIR/bashrc"
crontab -l > "$BACKUP_DIR/crontab.txt" 2>/dev/null || true
find /root -name ".env" -maxdepth 3 -exec cp {} "$BACKUP_DIR/.env.backup" \; 2>/dev/null || true

tar -czf "$BACKUP_DIR.tar.gz" -C /root "hermes-backup-$DATE"
rm -rf "$BACKUP_DIR"
echo "Backup: $BACKUP_DIR.tar.gz ($(du -sh "$BACKUP_DIR.tar.gz" | cut -f1))"
```

## Restore on New VPS

```bash
# 1. Transfer backup
scp hermes-backup-*.tar.gz root@NEW_VPS_IP:/root/

# 2. Extract
tar -xzf hermes-backup-*.tar.gz -C /root/

# 3. Restore files
BACKUP_DIR=$(ls -d /root/hermes-backup-* | head -1)
cp "$BACKUP_DIR/config.yaml" /root/.hermes/config.yaml
cp "$BACKUP_DIR/bashrc" /root/.bashrc
source /root/.bashrc
cp -r "$BACKUP_DIR/skills" /root/.hermes/skills 2>/dev/null || true
cp -r "$BACKUP_DIR/9router" /root/.9router 2>/dev/null || true
cp "$BACKUP_DIR/wallets.txt" /root/wallets.txt 2>/dev/null || true

# 4. Reinstall toolchain (see SKILL.md main instructions)
# 5. Reinstall 9Router: npm install -g 9router
# 6. Start 9Router: 9router --host 0.0.0.0 --port 20128
```

## Pitfalls

- **`.bashrc` env vars are critical**: API keys, Go PATH, proxy settings all live in `.bashrc`. Without it, tools won't find their dependencies and providers won't authenticate.
- **9Router DB is portable**: The `~/.9router/` directory contains machine-id, jwt-secret, DB, and auth. Copying the entire directory to a new VPS preserves all provider configs and API keys.
- **machine-id mismatch**: If 9Router auth fails after restore, check that `~/.9router/machine-id` matches what's referenced in the `apiKeys` table of `data.sqlite`. If the new VPS generates a new machine-id, update the DB row.
- **Skills are curator-managed**: Do NOT restore `/root/.hermes/skills/` if the new VPS already has a fresh Hermes install with up-to-date skills — may overwrite newer versions.
- **Hermes binary version mismatch**: If the new VPS has a different Hermes version, config.yaml schema may differ. Run `hermes config check` after restore.
