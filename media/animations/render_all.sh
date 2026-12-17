#!/usr/bin/env bash
# Render every create_*.py animation in this folder.
#
# Usage:
#   ./render_all.sh                       # GIFs into this folder
#   ./render_all.sh --format mp4          # MP4s
#   ./render_all.sh --format both         # GIF and MP4
#   ./render_all.sh --outdir /some/dir -j 8
#
# Options:
#   --format {gif,mp4,both}  output format (default: gif)
#   --outdir DIR             output directory (default: this folder)
#   -j, --jobs N             scripts to run in parallel (default: 4)
#   --python EXE             Python interpreter (default: python, else python3)
#   --fps N                  frame rate for every script (default: each script's own)
#   --dpi N                  resolution for every script (default: each script's own)
#
# Exits non-zero if any render fails; each failure's log is kept in
# <outdir>/logs/.
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
format=gif
outdir="$here"
jobs=4
python="$(command -v python || command -v python3 || echo python)"
extra=()

usage() { sed -n '2,19p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }

while [[ $# -gt 0 ]]; do
    case "$1" in
        --format)  format="${2:?--format needs a value}"; shift 2 ;;
        --outdir)  outdir="${2:?--outdir needs a value}"; shift 2 ;;
        -j|--jobs) jobs="${2:?--jobs needs a value}"; shift 2 ;;
        --python)  python="${2:?--python needs a value}"; shift 2 ;;
        --fps|--dpi)
            [[ "${2:-}" =~ ^[1-9][0-9]*$ ]] || { echo "$1 must be a positive integer" >&2; exit 2; }
            extra+=("$1" "$2"); shift 2 ;;
        -h|--help) usage; exit 0 ;;
        *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    esac
done

case "$format" in
    gif|mp4) formats=("$format") ;;
    both)    formats=(gif mp4) ;;
    *) echo "--format must be gif, mp4 or both" >&2; exit 2 ;;
esac
[[ "$jobs" =~ ^[1-9][0-9]*$ ]] || { echo "--jobs must be a positive integer" >&2; exit 2; }

mkdir -p "$outdir/logs"
outdir="$(cd "$outdir" && pwd)"
logdir="$outdir/logs"

shopt -s nullglob
scripts=("$here"/create_*.py)
(( ${#scripts[@]} )) || { echo "No create_*.py scripts in $here" >&2; exit 1; }

# One task per (script, format) pair, run with xargs -P.
tasks=()
for s in "${scripts[@]}"; do
    for f in "${formats[@]}"; do tasks+=("$s" "$f"); done
done

echo "Rendering ${#scripts[@]} script(s) as ${formats[*]} into $outdir ($jobs parallel)${extra[*]:+ with ${extra[*]}}"
start=$SECONDS
export python outdir logdir
export EXTRA_ARGS="${extra[*]:-}"
set +e
printf '%s\0' "${tasks[@]}" | xargs -0 -n 2 -P "$jobs" bash -c '
    script="$1"; fmt="$2"
    name="$(basename "$script" .py)"
    log="$logdir/$name.$fmt.log"
    if "$python" "$script" --format "$fmt" --outdir "$outdir" $EXTRA_ARGS >"$log" 2>&1; then
        echo "  ok    $name ($fmt)"
        rm -f "$log"
    else
        echo "  FAIL  $name ($fmt)  -> $log"
        exit 1
    fi
' _
status=$?
set -e

rmdir "$logdir" 2>/dev/null || true
echo "Done in $(( SECONDS - start ))s"
if (( status != 0 )); then
    echo "Some renders failed; see logs in $logdir" >&2
    exit 1
fi
