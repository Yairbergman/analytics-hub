# Vendored: nimrodfisher/data-analytics-skills

- **Source:** https://github.com/nimrodfisher/data-analytics-skills
- **License:** MIT (see `data-analytics-skills/LICENSE`, Copyright (c) 2026 Nimrod Fisher)
- **Pinned commit:** `edf0420f40fb7f5889f846e93740d8cfea813ccf`
- **Commit date:** 2026-12-13 04:01 (Asia/Jerusalem) / 09:01 (+07:00)
- **Commit:** "Merge pull request #7 from nimrodfisher/claude/gracious-bell-nhis39"
- **Vendored on:** 2026-12-19

Contents at this commit: 26 skills in 6 category folders, 8 commands, 1 agent, hooks (incl. the SQL guardrail), 1 output style. 205 files total.

This folder is an unmodified snapshot. **Do not edit files inside `data-analytics-skills/`**, so future updates stay conflict-free. Put your own skills and overrides in `../my-skills/`.

## Pull future updates

Run from the repo root (`analytics-hub/`):

```bash
# 1. Fetch the latest upstream into a temp folder (outside the repo)
rm -rf /tmp/nimrod-skills
git clone --depth 1 https://github.com/nimrodfisher/data-analytics-skills.git /tmp/nimrod-skills
NEW_SHA=$(git -C /tmp/nimrod-skills rev-parse HEAD)
NEW_DATE=$(git -C /tmp/nimrod-skills log -1 --format=%cI)

# 2. Replace ONLY vendor/data-analytics-skills/ (my-skills/ is never touched)
rm -rf vendor/data-analytics-skills
mkdir -p vendor/data-analytics-skills
cp -a /tmp/nimrod-skills/. vendor/data-analytics-skills/
rm -rf vendor/data-analytics-skills/.git
rm -rf /tmp/nimrod-skills

# 3. Review the diff and update the pinned commit above
git status --short vendor/
git diff --stat -- vendor/
echo "Update vendor/UPSTREAM.md: pinned commit $NEW_SHA ($NEW_DATE)"

# 4. Relink the skills, validate, then commit
./scripts/link_skills.sh
python3 vendor/data-analytics-skills/validate_skills.py || true
git add vendor/ .claude/
git commit -m "Update vendored data-analytics-skills to ${NEW_SHA:0:7}"
```

After updating, skim the upstream `CHANGELOG.md` for renamed or merged skills that your `my-skills/` might reference.
