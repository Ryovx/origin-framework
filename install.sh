#!/bin/sh
# ORIGIN Framework installer.
#
# One line, from anywhere:
#   sh -c "$(curl -fsSL https://raw.githubusercontent.com/Ryovx/origin-framework/main/install.sh)"
#
# It looks for the coding agents installed on this machine, says which ones it
# found, asks whether to install for every agent or for one project, asks for the
# project path when that is the answer, copies the skill and the instruction
# files, and prints where each file landed.
#
# Flags, for unattended use:
#   --all              install for every agent, in your home directory
#   --project DIR      install for one project, at DIR
#   -y, --yes          accept the defaults and ask nothing
#   -h, --help         print this text
#
# Environment:
#   ORIGIN_SOURCE      install from a local checkout instead of downloading
#   ORIGIN_NO_COLOR    do not use color
set -eu

REPO="Ryovx/origin-framework"
BRANCH="main"
VERSION_FALLBACK="2.8.0"

MODE=""
PROJECT=""
ASSUME_YES=0

if [ -t 1 ] && [ -z "${ORIGIN_NO_COLOR:-}" ]; then
  BOLD=$(printf '\033[1m')
  DIM=$(printf '\033[2m')
  GREEN=$(printf '\033[32m')
  RESET=$(printf '\033[0m')
else
  BOLD=""
  DIM=""
  GREEN=""
  RESET=""
fi

say() { printf '%s\n' "$*"; }
step() { printf '%s%s%s\n' "$BOLD" "$*" "$RESET"; }
ok() { printf '  %sok%s     %s\n' "$GREEN" "$RESET" "$*"; }
skip() { printf '  %sskip%s   %s\n' "$DIM" "$RESET" "$*"; }
die() {
  printf 'error: %s\n' "$*" >&2
  exit 1
}

usage() {
  if [ -f "$0" ] && [ -r "$0" ]; then
    awk 'NR > 1 && /^set -eu$/ { exit } NR > 1 { sub(/^# ?/, ""); print }' "$0"
  else
    printf '%s\n' "ORIGIN Framework installer. Flags: --all, --project DIR, -y, -h."
  fi
}

# `sh -c "$(curl ...)" --all` puts the first flag in $0, so take it back.
case "${0:-}" in
  -*) set -- "$0" "$@" ;;
esac

while [ $# -gt 0 ]; do
  case "$1" in
    --all)
      MODE="all"
      ;;
    --project)
      shift
      [ $# -gt 0 ] || die "--project needs a directory"
      MODE="project"
      PROJECT=$1
      ;;
    --project=*)
      MODE="project"
      PROJECT=${1#*=}
      ;;
    -y|--yes)
      ASSUME_YES=1
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      die "unknown argument: $1 (try --help)"
      ;;
  esac
  shift
done

# Ask a question and print only the answer on stdout, so it can be captured.
# The question goes to the terminal when there is one, so a pipe into this
# script still answers it, and stdin otherwise.
ask() {
  _ask_prompt=$1
  _ask_default=$2
  _ask_reply=""
  if ( printf '%s ' "$_ask_prompt" >/dev/tty ) 2>/dev/null; then
    IFS= read -r _ask_reply </dev/tty 2>/dev/null || _ask_reply=""
  else
    printf '%s ' "$_ask_prompt" >&2
    IFS= read -r _ask_reply || _ask_reply=""
  fi
  if [ -z "$_ask_reply" ]; then
    _ask_reply=$_ask_default
  fi
  printf '%s\n' "$_ask_reply"
}

SRC=""
TMP=""

cleanup() {
  if [ -n "$TMP" ] && [ -d "$TMP" ]; then
    rm -rf "$TMP"
  fi
}
trap cleanup EXIT HUP INT TERM

fetch() {
  if [ -n "${ORIGIN_SOURCE:-}" ]; then
    [ -d "$ORIGIN_SOURCE/skill/origin" ] || die "$ORIGIN_SOURCE does not hold skill/origin"
    SRC=$ORIGIN_SOURCE
    return 0
  fi
  command -v tar >/dev/null 2>&1 || die "tar is required"
  TMP=$(mktemp -d 2>/dev/null || mktemp -d -t origin) || die "cannot create a temporary directory"
  URL="https://github.com/$REPO/archive/refs/heads/$BRANCH.tar.gz"
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL "$URL" -o "$TMP/src.tar.gz" || die "cannot download $URL"
  elif command -v wget >/dev/null 2>&1; then
    wget -qO "$TMP/src.tar.gz" "$URL" || die "cannot download $URL"
  else
    die "curl or wget is required"
  fi
  tar -xzf "$TMP/src.tar.gz" -C "$TMP" || die "cannot unpack the archive"
  SRC=$(find "$TMP" -maxdepth 1 -type d -name 'origin-framework-*' 2>/dev/null | head -n 1)
  if [ -z "$SRC" ] || [ ! -d "$SRC/skill/origin" ]; then
    die "the downloaded archive does not contain skill/origin"
  fi
}

# Print one line per agent found. Each row is: label|command|config directory.
detect() {
  _detect_any=0
  for _row in \
    "Claude Code|claude|$HOME/.claude" \
    "Codex|codex|$HOME/.codex" \
    "Cursor|cursor|$HOME/.cursor" \
    "Gemini CLI|gemini|$HOME/.gemini/settings.json" \
    "GitHub Copilot|copilot|$HOME/.copilot" \
    "Windsurf|windsurf|$HOME/.windsurf" \
    "Cline|cline|$HOME/.cline" \
    "Zed|zed|$HOME/.config/zed" \
    "Amp|amp|$HOME/.config/amp" \
    "opencode|opencode|$HOME/.config/opencode" \
    "goose|goose|$HOME/.config/goose" \
    "Antigravity|agy|$HOME/.gemini/antigravity-cli"
  do
    _label=${_row%%|*}
    _rest=${_row#*|}
    _cmd=${_rest%%|*}
    _dir=${_rest#*|}
    _hit=0
    if [ -n "$_dir" ] && [ -e "$_dir" ]; then
      _hit=1
    elif command -v "$_cmd" >/dev/null 2>&1; then
      _hit=1
    fi
    if [ "$_hit" = 1 ]; then
      say "  found  $_label"
      _detect_any=1
    fi
  done
  if [ "$_detect_any" = 0 ]; then
    say "  none of the known agents were found on this machine."
    say "  The skill and the instruction files are installed anyway, so the"
    say "  next agent you install can read them."
  fi
}

install_skill() {
  _root=$1
  mkdir -p "$_root" || die "cannot create $_root"
  rm -rf "$_root/origin"
  cp -R "$SRC/skill/origin" "$_root/origin" || die "cannot copy the skill to $_root"
  ok "$_root/origin"
}

install_file() {
  _from=$1
  _to=$2
  if [ -e "$_to" ]; then
    skip "$_to already exists, left unchanged"
    return 0
  fi
  cp "$_from" "$_to" || die "cannot write $_to"
  ok "$_to"
}

version() {
  if [ -f "$SRC/VERSION" ]; then
    tr -d '\r\n' <"$SRC/VERSION"
  else
    printf '%s' "$VERSION_FALLBACK"
  fi
}

say ""
say "${BOLD}ORIGIN Framework${RESET}  ${DIM}six stages for AI agents${RESET}"
say ""

step "Looking for agents"
detect
say ""

if [ -z "$MODE" ]; then
  if [ "$ASSUME_YES" = 1 ]; then
    MODE="all"
  else
    say "Install for:"
    say "  [a] every agent, in your home directory"
    say "  [p] one project"
    _scope=$(ask "Answer a or p [a]:" "a")
    case "$_scope" in
      a|A|all|All|ALL) MODE="all" ;;
      p|P|project|Project) MODE="project" ;;
      *) die "expected a or p" ;;
    esac
  fi
fi

if [ "$MODE" = "project" ] && [ -z "$PROJECT" ]; then
  say ""
  say "Which project? Give the path to the directory that holds it."
  PROJECT=$(ask "Project path [$HOME]:" "$HOME")
fi

fetch
say ""
step "Installing version $(version)"

if [ "$MODE" = "all" ]; then
  install_skill "$HOME/.agents/skills"
  install_skill "$HOME/.claude/skills"
else
  case "$PROJECT" in
    "~") PROJECT=$HOME ;;
    "~/"*) PROJECT=$HOME/${PROJECT#\~/} ;;
  esac
  [ -d "$PROJECT" ] || die "$PROJECT is not a directory"
  PROJECT=$(cd "$PROJECT" && pwd)
  install_skill "$PROJECT/.agents/skills"
  install_skill "$PROJECT/.claude/skills"
  install_file "$SRC/AGENTS.md" "$PROJECT/AGENTS.md"
  install_file "$SRC/CLAUDE.md" "$PROJECT/CLAUDE.md"
  install_file "$SRC/GEMINI.md" "$PROJECT/GEMINI.md"
fi

say ""
step "Done"
if [ "$MODE" = "all" ]; then
  say "  The skill is installed for every agent that reads a skills directory:"
  say "  Codex, Cursor, Gemini CLI, Antigravity, GitHub Copilot, opencode, goose and"
  say "  Amp read ~/.agents/skills, and Claude Code reads ~/.claude/skills."
else
  say "  The skill and the instruction files are installed in $PROJECT."
  say "  Commit AGENTS.md, CLAUDE.md and GEMINI.md so everyone on the project"
  say "  gets the same instructions."
fi
say ""
say "  Start: open your agent and type /origin, or ask it to use the origin skill."
say ""
