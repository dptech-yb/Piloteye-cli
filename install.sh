#!/bin/sh
set -eu

REPO="dptech-yb/Piloteye-cli"
INSTALL_ROOT="${DATACORE_INSTALL_ROOT:-$HOME/.local/share/datacore-cli}"
BIN_DIR="${DATACORE_BIN_DIR:-$HOME/.local/bin}"
VERSION="${DATACORE_VERSION:-latest}"
RUN_SETUP=1
ALLOW_FILE_CREDENTIAL=0
UNINSTALL=0

usage() {
  printf '%s\n' "Usage: install.sh [--version vX.Y.Z] [--no-setup] [--allow-file-credential] [--uninstall]"
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --version)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      VERSION="$2"
      shift 2
      ;;
    --no-setup) RUN_SETUP=0; shift ;;
    --allow-file-credential) ALLOW_FILE_CREDENTIAL=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; usage; exit 2 ;;
  esac
done

if [ "$UNINSTALL" -eq 1 ]; then
  if [ -f "$INSTALL_ROOT/uninstall.sh" ]; then
    exec sh "$INSTALL_ROOT/uninstall.sh"
  fi
  if [ ! -e "$INSTALL_ROOT" ]; then
    printf '%s\n' "Piloteye Data CLI is not installed."
    exit 0
  fi
  INSTALL_REAL="$(cd "$INSTALL_ROOT" 2>/dev/null && pwd -P)" || {
    printf '%s\n' "Refusing uninstall: install root is not a directory." >&2
    exit 1
  }
  HOME_REAL="$(cd "$HOME" 2>/dev/null && pwd -P)"
  case "$INSTALL_REAL" in
    /|"$HOME_REAL")
      printf 'Refusing uninstall from unsafe path: %s\n' "$INSTALL_REAL" >&2
      exit 1
      ;;
  esac
  if [ ! -f "$INSTALL_REAL/.datacore-cli-install" ] && [ ! -x "$INSTALL_REAL/venv/bin/datacore" ]; then
    printf 'Refusing uninstall: %s is not a Piloteye Data CLI installation.\n' "$INSTALL_REAL" >&2
    exit 1
  fi
  if [ -x "$INSTALL_REAL/venv/bin/datacore" ]; then
    "$INSTALL_REAL/venv/bin/datacore" auth logout >/dev/null 2>&1 || true
    "$INSTALL_REAL/venv/bin/datacore" skills uninstall --yes >/dev/null 2>&1 || {
      printf '%s\n' "Warning: Piloteye Data Skills could not be removed automatically." >&2
    }
  fi
  for name in piloteye-data pd pe piloteye datacore dc; do
    link="$BIN_DIR/$name"
    if [ -L "$link" ] && [ "$(readlink "$link")" = "$INSTALL_ROOT/venv/bin/$name" ]; then
      rm -f "$link"
    fi
  done
  rm -rf "$INSTALL_REAL"
  printf '%s\n' "Piloteye Data CLI and Piloteye Data Skills were removed."
  exit 0
fi

need() {
  command -v "$1" >/dev/null 2>&1 || {
    printf 'Required command not found: %s\n' "$1" >&2
    exit 1
  }
}

need curl

PYTHON=""
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1 && "$candidate" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then
    PYTHON="$candidate"
    break
  fi
done
if [ -z "$PYTHON" ]; then
  printf '%s\n' "Python 3.10 or newer is required: https://www.python.org/downloads/" >&2
  exit 1
fi

if [ "$VERSION" = "latest" ]; then
  VERSION="$(curl -fsSL "https://api.github.com/repos/$REPO/releases/latest" | sed -n 's/.*"tag_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n 1)"
fi
case "$VERSION" in
  v*) PACKAGE_VERSION="${VERSION#v}" ;;
  *) PACKAGE_VERSION="$VERSION"; VERSION="v$VERSION" ;;
esac
[ -n "$PACKAGE_VERSION" ] || { printf '%s\n' "Unable to resolve release version." >&2; exit 1; }

WHEEL="piloteye_data-${PACKAGE_VERSION}-py3-none-any.whl"
LEGACY_WHEEL="datacore_cli-${PACKAGE_VERSION}-py3-none-any.whl"
UNINSTALLER="uninstall.sh"
BASE="${DATACORE_RELEASE_BASE:-https://github.com/$REPO/releases/download/$VERSION}"
TMP="$(mktemp -d 2>/dev/null || mktemp -d -t datacore-cli)"
trap 'rm -rf "$TMP"' EXIT HUP INT TERM

printf 'Downloading Piloteye Data CLI %s...\n' "$VERSION"
curl -fL --retry 3 --retry-connrefused --retry-delay 1 -o "$TMP/SHA256SUMS" "$BASE/SHA256SUMS"
curl -fL --retry 3 --retry-connrefused --retry-delay 1 -o "$TMP/$UNINSTALLER" "$BASE/$UNINSTALLER"

# Retain the original pip distribution in existing environments. Old tags
# only shipped the datacore_cli wheel.
if ! awk -v f="$WHEEL" '$2 == f || $2 == "*" f {found=1} END {exit !found}' "$TMP/SHA256SUMS"; then
  WHEEL="$LEGACY_WHEEL"
elif [ -x "$INSTALL_ROOT/venv/bin/python" ] &&
  "$INSTALL_ROOT/venv/bin/python" -c 'from importlib.metadata import version; version("datacore-cli")' 2>/dev/null; then
  WHEEL="$LEGACY_WHEEL"
fi
EXPECTED="$(awk -v file="$WHEEL" '$2 == file || $2 == "*" file {print $1}' "$TMP/SHA256SUMS" | head -n 1)"
[ -n "$EXPECTED" ] || { printf '%s\n' "Release checksum entry is missing." >&2; exit 1; }
curl -fL --retry 3 --retry-connrefused --retry-delay 1 -o "$TMP/$WHEEL" "$BASE/$WHEEL"
if command -v sha256sum >/dev/null 2>&1; then
  ACTUAL="$(sha256sum "$TMP/$WHEEL" | awk '{print $1}')"
else
  need shasum
  ACTUAL="$(shasum -a 256 "$TMP/$WHEEL" | awk '{print $1}')"
fi
[ "$ACTUAL" = "$EXPECTED" ] || { printf '%s\n' "SHA256 verification failed; refusing installation." >&2; exit 1; }

UNINSTALLER_EXPECTED="$(awk -v file="$UNINSTALLER" '$2 == file || $2 == "*" file {print $1}' "$TMP/SHA256SUMS" | head -n 1)"
[ -n "$UNINSTALLER_EXPECTED" ] || { printf '%s\n' "Uninstaller checksum entry is missing." >&2; exit 1; }
if command -v sha256sum >/dev/null 2>&1; then
  UNINSTALLER_ACTUAL="$(sha256sum "$TMP/$UNINSTALLER" | awk '{print $1}')"
else
  UNINSTALLER_ACTUAL="$(shasum -a 256 "$TMP/$UNINSTALLER" | awk '{print $1}')"
fi
[ "$UNINSTALLER_ACTUAL" = "$UNINSTALLER_EXPECTED" ] || { printf '%s\n' "Uninstaller SHA256 verification failed; refusing installation." >&2; exit 1; }

mkdir -p "$INSTALL_ROOT" "$BIN_DIR"
if [ ! -x "$INSTALL_ROOT/venv/bin/python" ]; then
  "$PYTHON" -m venv "$INSTALL_ROOT/venv"
fi
"$INSTALL_ROOT/venv/bin/python" -m pip install --disable-pip-version-check --upgrade "$TMP/$WHEEL"
printf '%s\n' "$PACKAGE_VERSION" > "$INSTALL_ROOT/.datacore-cli-install"
cp "$TMP/$UNINSTALLER" "$INSTALL_ROOT/uninstall.sh"
chmod 755 "$INSTALL_ROOT/uninstall.sh"
for name in piloteye-data pd pe piloteye datacore dc; do
  target="$INSTALL_ROOT/venv/bin/$name"
  link="$BIN_DIR/$name"
  [ -x "$target" ] || continue
  if [ -L "$link" ] && [ "$(readlink "$link")" = "$target" ]; then
    continue
  fi
  if [ -e "$link" ] || [ -L "$link" ] || command -v "$name" >/dev/null 2>&1; then
    printf 'Kept existing command %s. Use %s instead.\n' "$name" "$target" >&2
    continue
  fi
  ln -s "$target" "$link"
done

case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *)
    if [ "$BIN_DIR" = "$HOME/.local/bin" ]; then
      PROFILE="$HOME/.profile"
      [ "${SHELL:-}" = "/bin/zsh" ] && PROFILE="$HOME/.zprofile"
      # shellcheck disable=SC2016 # Persist a literal expression for future shells.
      LINE='export PATH="$HOME/.local/bin:$PATH"'
      if [ ! -f "$PROFILE" ] || ! grep -F "$LINE" "$PROFILE" >/dev/null 2>&1; then
        printf '\n%s\n' "$LINE" >> "$PROFILE"
        printf '%s\n' "$PROFILE" > "$INSTALL_ROOT/.datacore-cli-profile"
      fi
    fi
    export PATH="$BIN_DIR:$PATH"
    printf 'Added %s to PATH for this installation session.\n' "$BIN_DIR"
    ;;
esac

printf 'Installed Piloteye Data CLI %s.\n' "$PACKAGE_VERSION"

if [ "$RUN_SETUP" -eq 1 ]; then
  if [ "$ALLOW_FILE_CREDENTIAL" -eq 1 ]; then
    "$INSTALL_ROOT/venv/bin/datacore" setup --allow-file-credential
  else
    "$INSTALL_ROOT/venv/bin/datacore" setup
  fi
else
  "$INSTALL_ROOT/venv/bin/datacore" skills install --force
  setup_cli="$INSTALL_ROOT/venv/bin/piloteye-data"
  [ -x "$setup_cli" ] || setup_cli="$INSTALL_ROOT/venv/bin/datacore"
  printf 'To authorize this device, run "%s" setup.\n' "$setup_cli"
fi
