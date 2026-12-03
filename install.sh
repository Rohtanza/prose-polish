#!/usr/bin/env bash
# Install the Prose Polish skill for one or more AI coding agents.
#
#   ./install.sh                         user-level, every agent detected on this machine
#   ./install.sh claude cursor           user-level, only the agents named
#   ./install.sh --project . cursor      project-level, into the given directory
#
# Agents:  claude  cursor  codex  windsurf  copilot  agents (AGENTS.md)  all
#
# Works from a clone, or piped from curl (it then fetches the repo into a temp dir):
#   curl -fsSL https://raw.githubusercontent.com/Rohtanza/prose-polish/main/install.sh | bash
set -euo pipefail

REPO_URL="https://github.com/Rohtanza/prose-polish.git"
NAME="prose-polish"

say()  { printf '  %s\n' "$*"; }
die()  { printf 'error: %s\n' "$*" >&2; exit 1; }

# ---- locate the skill source -------------------------------------------------
SRC_ROOT=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "$(dirname "${BASH_SOURCE[0]}")/skills/$NAME/SKILL.md" ]; then
  SRC_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
else
  command -v git >/dev/null || die "git is required when running install.sh outside a clone"
  TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
  git clone --quiet --depth 1 "$REPO_URL" "$TMP/repo"
  SRC_ROOT="$TMP/repo"
fi
SKILL="$SRC_ROOT/skills/$NAME"
RULES="$SRC_ROOT/integrations"

copy_skill() {  # copy_skill <dest-parent-dir>
  mkdir -p "$1"
  rm -rf "${1:?}/$NAME"
  cp -R "$SKILL" "$1/$NAME"
  say "skill  -> $1/$NAME"
}

append_once() {  # append_once <file> <snippet-file>
  mkdir -p "$(dirname "$1")"
  if [ -f "$1" ] && grep -q "Prose Polish" "$1"; then
    say "exists -> $1 (left unchanged)"
  else
    { [ -s "$1" ] && printf '\n'; cat "$2"; } >> "$1"
    say "append -> $1"
  fi
}

# ---- argument parsing ---------------------------------------------------------
PROJECT=""
AGENTS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --project) PROJECT="${2:-}"; [ -n "$PROJECT" ] || die "--project needs a directory"; shift 2 ;;
    -h|--help) sed -n '2,13p' "$0" 2>/dev/null || true; exit 0 ;;
    all) AGENTS=(claude cursor codex windsurf copilot agents); shift ;;
    claude|cursor|codex|windsurf|copilot|agents) AGENTS+=("$1"); shift ;;
    *) die "unknown argument: $1" ;;
  esac
done

# ---- user-level install -------------------------------------------------------
if [ -z "$PROJECT" ]; then
  if [ ${#AGENTS[@]} -eq 0 ]; then
    [ -d "$HOME/.claude" ] && AGENTS+=(claude)
    [ -d "$HOME/.cursor" ] && AGENTS+=(cursor)
    [ -d "$HOME/.codex" ]  && AGENTS+=(codex)
    [ ${#AGENTS[@]} -eq 0 ] && AGENTS=(claude)
  fi
  echo "Installing $NAME (user-level): ${AGENTS[*]}"
  for a in "${AGENTS[@]}"; do
    case "$a" in
      claude) copy_skill "$HOME/.claude/skills" ;;
      cursor) copy_skill "$HOME/.cursor/skills" ;;
      codex)  copy_skill "$HOME/.codex/skills" ;;
      windsurf|copilot|agents)
        say "$a has no user-level skills folder; run: ./install.sh --project <dir> $a" ;;
    esac
  done
  echo "Done. Restart your agent, then ask it to \"polish this draft\"."
  exit 0
fi

# ---- project-level install ----------------------------------------------------
[ -d "$PROJECT" ] || die "no such directory: $PROJECT"
PROJECT="$(cd "$PROJECT" && pwd)"
[ ${#AGENTS[@]} -eq 0 ] && AGENTS=(claude cursor agents)
echo "Installing $NAME into $PROJECT: ${AGENTS[*]}"

needs_shared=0
for a in "${AGENTS[@]}"; do
  case "$a" in
    claude) copy_skill "$PROJECT/.claude/skills" ;;
    cursor) copy_skill "$PROJECT/.cursor/skills"
            needs_shared=1
            mkdir -p "$PROJECT/.cursor/rules"
            cp "$RULES/cursor/$NAME.mdc" "$PROJECT/.cursor/rules/$NAME.mdc"
            say "rule   -> $PROJECT/.cursor/rules/$NAME.mdc" ;;
    codex)  copy_skill "$PROJECT/.codex/skills" ;;
    windsurf) needs_shared=1
            mkdir -p "$PROJECT/.windsurf/rules"
            cp "$RULES/windsurf/$NAME.md" "$PROJECT/.windsurf/rules/$NAME.md"
            say "rule   -> $PROJECT/.windsurf/rules/$NAME.md" ;;
    copilot) needs_shared=1
            mkdir -p "$PROJECT/.github/instructions"
            cp "$RULES/copilot/$NAME.instructions.md" "$PROJECT/.github/instructions/$NAME.instructions.md"
            say "rule   -> $PROJECT/.github/instructions/$NAME.instructions.md" ;;
    agents) needs_shared=1
            append_once "$PROJECT/AGENTS.md" "$RULES/AGENTS.snippet.md" ;;
  esac
done

# Rule files point at .agents/skills/prose-polish, a tool-neutral copy.
[ "$needs_shared" -eq 1 ] && copy_skill "$PROJECT/.agents/skills"
echo "Done."
