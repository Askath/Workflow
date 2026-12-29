#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export HOME="$tmp/home"
unset CODEX_HOME
p="$tmp/test project"
s="$p/.agents/skills"
mkdir -p "$p"
printf '[dependencies]\naxum = "0.8"\n' > "$p/Cargo.toml"
just setup "$p"
test -f "$s/axum-development/references/handler-and-middleware.md"
test ! -e "$s/frontend-design"
echo "test" > "$p/AGENTS.md"
touch "$p/justfile"
just doctor "$p"
just setup "$p" | grep 'current clean-code'
echo custom >> "$s/clean-code/SKILL.md"
if just update-skills "$p" > "$tmp/conflict" 2>&1; then exit 1; fi
grep -q custom "$s/clean-code/SKILL.md"
mkdir -p "$HOME/.codex/skills" "$tmp/web"
mv "$s/commit" "$HOME/.codex/skills/"
echo '{"dependencies":{"@angular/core":"1","electron":"2","@playwright/test":"3"}}' > "$tmp/web/package.json"
just install-skills "$tmp/web"
for name in angular-file-structure electron-apps playwright-best-practices frontend-design; do
  test -f "$tmp/web/.agents/skills/$name/SKILL.md"
done
test ! -e "$tmp/web/.agents/skills/commit"
grep -q 'conflict clean-code' "$tmp/conflict"
grep -qx test "$p/AGENTS.md"
cp -R "$HOME/.codex/skills/commit" "$tmp/web/.agents/skills/"
if just doctor "$tmp/web" > "$tmp/report" 2>&1; then exit 1; fi
grep -q 'duplicate commit' "$tmp/report"
test ! -e "$tmp/web/AGENTS.md"

# Simulate a new upstream revision in a separate Workflow checkout.
mkdir "$tmp/workflow"
cp -R scripts skills justfile "$tmp/workflow/"
echo revision >> "$tmp/workflow/skills/frontend/frontend-design/SKILL.md"
(cd "$tmp/workflow" && just update-skills "$tmp/web" > "$tmp/update" 2>&1) || grep -q 'duplicate commit' "$tmp/update"
grep -q 'updated frontend-design' "$tmp/update"
grep -qx revision "$tmp/web/.agents/skills/frontend-design/SKILL.md"
