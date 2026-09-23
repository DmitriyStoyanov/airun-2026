#!/usr/bin/env bash
# Validate SVG files against curriculum diagram style rules.
# Usage: validate-svg.sh <file1.svg> [file2.svg ...]
# Exit 0 = all pass, 1 = at least one failure.

set -euo pipefail

if [ $# -eq 0 ]; then
  echo "Usage: validate-svg.sh <file1.svg> [file2.svg ...]"
  exit 1
fi

FAIL=0
WARN=0

red()    { printf '\033[31m%s\033[0m\n' "$1"; }
yellow() { printf '\033[33m%s\033[0m\n' "$1"; }
green()  { printf '\033[32m%s\033[0m\n' "$1"; }

for svg in "$@"; do
  if [ ! -f "$svg" ]; then
    red "FAIL: $svg — file not found"
    FAIL=$((FAIL + 1))
    continue
  fi

  errors=""
  warnings=""

  # Run all checks via python3 for reliable XML parsing
  result=$(python3 -c "
import sys
import xml.etree.ElementTree as ET

path = sys.argv[1]
errors = []
warnings = []

# Check 1: Valid XML with <svg> root
try:
    tree = ET.parse(path)
    root = tree.getroot()
except ET.ParseError as e:
    errors.append(f'invalid XML: {e}')
    # Print errors and exit early
    for e in errors:
        print(f'ERROR:{e}')
    sys.exit(0)

# Strip namespace for easier checking
ns = '{http://www.w3.org/2000/svg}'
if root.tag == f'{ns}svg':
    tag = 'svg'
    has_xmlns = True
elif root.tag == 'svg':
    tag = 'svg'
    has_xmlns = False
else:
    tag = root.tag.replace(ns, '')
    has_xmlns = ns in root.tag
    errors.append(f'root element is <{tag}>, expected <svg>')

# Check xmlns (ElementTree absorbs xmlns into the tag as a namespace prefix)
if not has_xmlns:
    errors.append('missing xmlns=\"http://www.w3.org/2000/svg\" on <svg>')

# Check 2: Has viewBox
if not root.get('viewBox'):
    errors.append('missing viewBox attribute on <svg>')

# Check 3: Has system-ui font
font = root.get('font-family', '')
has_font_on_root = 'system-ui' in font

# Also check if text elements have it
text_tag = f'{ns}text' if has_xmlns else 'text'
text_elements = list(root.iter(text_tag))

has_font_anywhere = has_font_on_root
if not has_font_on_root:
    for t in text_elements:
        if 'system-ui' in t.get('font-family', ''):
            has_font_anywhere = True
            break

if not has_font_anywhere:
    errors.append('no system-ui in font-family (not on <svg> or any <text>)')

# Check 4: Has at least one <text> element
if len(text_elements) == 0:
    errors.append('no <text> elements found (accessibility requirement)')

# Check 5: No external references
image_tag = f'{ns}image' if has_xmlns else 'image'
for img in root.iter(image_tag):
    errors.append('contains <image> element (external resource)')
    break

for elem in root.iter():
    href = elem.get('href', '') or elem.get('{http://www.w3.org/1999/xlink}href', '')
    if href and (href.startswith('http://') or href.startswith('https://')):
        errors.append(f'external href found: {href[:60]}')
        break

# Check 6: File size
import os
size_kb = os.path.getsize(path) / 1024
if size_kb > 15:
    warnings.append(f'file is {size_kb:.1f}KB (>15KB may indicate excessive complexity)')

# Check 7: Background rect as first child
children = list(root)
has_bg_rect = False
defs_tag = f'{ns}defs' if has_xmlns else 'defs'
rect_tag = f'{ns}rect' if has_xmlns else 'rect'
for child in children:
    if child.tag == defs_tag:
        continue  # skip defs, look for first visual element
    if child.tag == rect_tag:
        if child.get('fill') and child.get('rx'):
            has_bg_rect = True
    break  # only check first non-defs child

if not has_bg_rect:
    warnings.append('first visual child is not a background <rect> with fill and rx')

# Output
for e in errors:
    print(f'ERROR:{e}')
for w in warnings:
    print(f'WARN:{w}')
" "$svg" 2>&1)

  has_error=0
  has_warn=0

  while IFS= read -r line; do
    if [[ "$line" == ERROR:* ]]; then
      red "  FAIL: ${line#ERROR:}"
      has_error=1
    elif [[ "$line" == WARN:* ]]; then
      yellow "  WARN: ${line#WARN:}"
      has_warn=1
    fi
  done <<< "$result"

  if [ $has_error -eq 1 ]; then
    red "FAIL: $svg"
    FAIL=$((FAIL + 1))
  elif [ $has_warn -eq 1 ]; then
    yellow "WARN: $svg"
    WARN=$((WARN + 1))
  else
    green "PASS: $svg"
  fi
done

echo ""
echo "Results: $# file(s) checked, $FAIL failed, $WARN warnings"

if [ $FAIL -gt 0 ]; then
  exit 1
fi
exit 0
