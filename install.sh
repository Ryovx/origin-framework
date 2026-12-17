#!/bin/sh
set -eu

REPO="Ryovx/origin-framework"
VERSION="2.9.0"
TAG="v2.9.0"
MANIFEST_SHA256="a68acd83296b20df1ffadb0fc39a6e62cf2ec7d747340e8cb8a549cee98a648c"

MODE=""
PROJECT=""
ASSUME_YES=0
QUIET=0

say() {
  [ "$QUIET" = 1 ] || printf '%s\n' "$*"
}

die() {
  printf 'error: %s\n' "$*" >&2
  exit 1
}

usage() {
  cat <<'TEXT'
ORIGIN Framework installer

  sh install.sh                 install, asking where
  sh install.sh --all           every agent, in the home directory
  sh install.sh --project DIR   one project
  sh install.sh --yes           take the defaults
  sh install.sh --quiet         print nothing but errors
  sh install.sh --version       print the version this installer carries

Environment:
  ORIGIN_SOURCE=DIR   install from a local checkout instead of the release
TEXT
}

case "${0:-}" in
  -*) set -- "$0" "$@" ;;
esac

while [ $# -gt 0 ]; do
  case "$1" in
    --all) MODE="all" ;;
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
    -y|--yes) ASSUME_YES=1 ;;
    -q|--quiet) QUIET=1 ;;
    -v|--version)
      printf '%s\n' "$VERSION"
      exit 0
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *) die "unknown argument: $1" ;;
  esac
  shift
done

ask() {
  _prompt=$1
  _default=$2
  _reply=""
  if ( printf '%s ' "$_prompt" >/dev/tty ) 2>/dev/null; then
    IFS= read -r _reply </dev/tty 2>/dev/null || _reply=""
  else
    printf '%s ' "$_prompt" >&2
    IFS= read -r _reply || _reply=""
  fi
  [ -n "$_reply" ] || _reply=$_default
  printf '%s\n' "$_reply"
}

sha256() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | cut -d' ' -f1
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | cut -d' ' -f1
  elif command -v openssl >/dev/null 2>&1; then
    openssl dgst -sha256 "$1" | sed 's/.*= //'
  else
    die "a SHA-256 tool is required: sha256sum, shasum or openssl"
  fi
}

fetch() {
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL "$1" -o "$2"
  elif command -v wget >/dev/null 2>&1; then
    wget -qO "$2" "$1"
  else
    die "curl or wget is required"
  fi
}

detect() {
  _any=0
  for _row in \
    "Claude Code|claude|$HOME/.claude" \
    "Codex|codex|$HOME/.codex" \
    "Cursor|cursor|$HOME/.cursor" \
    "GitHub Copilot|copilot|$HOME/.copilot" \
    "Gemini CLI|gemini|$HOME/.gemini" \
    "Google Antigravity|antigravity|$HOME/.gemini/antigravity" \
    "JetBrains AI Assistant|idea|$HOME/.config/JetBrains" \
    "DeepSeek Harness|dsh|$HOME/.dsh" \
    "opencode|opencode|$HOME/.config/opencode" \
    "Cline|cline|$HOME/.cline" \
    "Windsurf|windsurf|$HOME/.windsurf" \
    "Devin Desktop|devin|$HOME/.config/devin" \
    "Kiro|kiro|$HOME/.kiro" \
    "Roo Code|roo|$HOME/.roo" \
    "Zed|zed|$HOME/.config/zed" \
    "Qwen Code|qwen|$HOME/.qwen" \
    "Kilo Code|kilo|$HOME/.kilo" \
    "Warp|warp|$HOME/.warp" \
    "Amp|amp|$HOME/.config/amp"
  do
    _label=${_row%%|*}
    _rest=${_row#*|}
    _cmd=${_rest%%|*}
    _dir=${_rest#*|}
    if [ -e "$_dir" ] || command -v "$_cmd" >/dev/null 2>&1; then
      say "found  $_label"
      _any=1
    fi
  done
  if [ "$_any" = 0 ]; then
    say "found  none, the standard directories are written anyway"
  fi
}

verify() {
  _root=$1
  _manifest=$2
  [ -f "$_manifest" ] || die "the manifest is missing"
  [ "$(sha256 "$_manifest")" = "$MANIFEST_SHA256" ] || die "the manifest does not match this installer"
  _count=0
  while read -r _hash _path; do
    [ -n "${_hash:-}" ] || continue
    case "$_hash" in \#*) continue ;; esac
    _file="$_root/$_path"
    [ -f "$_file" ] || die "$_path is missing from the download"
    [ "$(sha256 "$_file")" = "$_hash" ] || die "$_path does not match the manifest"
    _count=$((_count + 1))
  done <"$_manifest"
  [ "$_count" -gt 0 ] || die "the manifest lists no files"
}

place() {
  _parent=$1
  _src=$2
  _tmp="$_parent/.origin.new.$$"
  _old="$_parent/.origin.old.$$"
  mkdir -p "$_parent" || die "cannot create $_parent"
  rm -rf "$_tmp"
  cp -R "$_src" "$_tmp" || die "cannot copy the skill into $_parent"
  if [ -e "$_parent/origin" ]; then
    mv "$_parent/origin" "$_old" || { rm -rf "$_tmp"; die "cannot move the existing install aside"; }
  fi
  if ! mv "$_tmp" "$_parent/origin"; then
    if [ -e "$_old" ]; then
      mv "$_old" "$_parent/origin"
    fi
    die "cannot replace $_parent/origin"
  fi
  rm -rf "$_old"
  say "wrote  $_parent/origin"
}

TMP=""
cleanup() {
  [ -z "$TMP" ] || rm -rf "$TMP"
}
trap cleanup EXIT HUP INT TERM

if [ -n "${ORIGIN_SOURCE:-}" ]; then
  SRC=$ORIGIN_SOURCE
  [ -d "$SRC/skill/origin" ] || die "$ORIGIN_SOURCE does not hold skill/origin"
  MANIFEST=$SRC/MANIFEST.sha256
else
  command -v tar >/dev/null 2>&1 || die "tar is required"
  TMP=$(mktemp -d 2>/dev/null || mktemp -d -t origin) || die "cannot create a temporary directory"
  fetch "https://github.com/$REPO/archive/refs/tags/$TAG.tar.gz" "$TMP/src.tar.gz" || die "cannot download the $TAG archive"
  tar -xzf "$TMP/src.tar.gz" -C "$TMP" || die "cannot unpack the archive"
  SRC=$(find "$TMP" -maxdepth 1 -type d -name "origin-framework-*" | head -n 1)
  [ -n "$SRC" ] && [ -d "$SRC/skill/origin" ] || die "the archive does not contain skill/origin"
  MANIFEST=$SRC/MANIFEST.sha256
fi

verify "$SRC/skill/origin" "$MANIFEST"

say "ORIGIN $VERSION"

if [ -z "$MODE" ]; then
  if [ "$ASSUME_YES" = 1 ]; then
    MODE="all"
  else
    detect
    say ""
    say "1  every agent, in the home directory"
    say "2  one project"
    _scope=$(ask "1 or 2 [1]:" "1")
    case "$_scope" in
      1|a|A|all) MODE="all" ;;
      2|p|P|project) MODE="project" ;;
      *) die "expected 1 or 2" ;;
    esac
  fi
fi

if [ "$MODE" = "all" ]; then
  place "$HOME/.agents/skills" "$SRC/skill/origin"
  place "$HOME/.claude/skills" "$SRC/skill/origin"
else
  if [ -z "$PROJECT" ]; then
    PROJECT=$(ask "Project path [$HOME]:" "$HOME")
  fi
  case "$PROJECT" in
    "~") PROJECT=$HOME ;;
    "~/"*) PROJECT=$HOME/${PROJECT#\~/} ;;
  esac
  [ -d "$PROJECT" ] || die "$PROJECT is not a directory"
  PROJECT=$(cd "$PROJECT" && pwd)
  place "$PROJECT/.agents/skills" "$SRC/skill/origin"
  place "$PROJECT/.claude/skills" "$SRC/skill/origin"
fi

say "done"
