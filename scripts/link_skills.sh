#!/usr/bin/env bash
# Link vendored and personal skills into .claude/ so Claude Code loads them.
# Re-run after updating vendor/ or adding a skill to my-skills/.
# A skill in my-skills/ replaces a vendored one with the same name.
set -euo pipefail
cd "$(dirname "$0")/.."
V=vendor/data-analytics-skills
mkdir -p .claude/skills .claude/commands .claude/agents
find .claude/skills .claude/commands -type l -delete
for d in "$V"/0*/*/ my-skills/*/; do
  [ -f "$d/SKILL.md" ] && ln -sfn "../../${d%/}" ".claude/skills/$(basename "$d")"
done
for f in "$V"/commands/*.md; do ln -sfn "../../$f" ".claude/commands/$(basename "$f")"; done
# The agent refers to its own plugin folder, so it is copied with that path filled in.
sed "s#\${CLAUDE_PLUGIN_ROOT}#$V#g" "$V/agents/analysis-reviewer.md" > .claude/agents/analysis-reviewer.md
echo "Linked $(find .claude/skills -type l | wc -l | tr -d ' ') skills, $(find .claude/commands -type l | wc -l | tr -d ' ') commands, 1 agent"
