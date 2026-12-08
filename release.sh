#!/usr/bin/env bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 1
SDK="${YSP_SDK_TARGET:-26.3.01}"
case "${1:-}" in 26.2.01|26.3.01) SDK="$1";shift;;esac
case "$SDK" in 26.2.01|26.3.01) ;; *) echo 'Unsupported SDK' >&2;exit 1;;esac
exec bash "$ROOT/$SDK/release.sh" "$@"
