import sys, re, subprocess, glob
# usage: s5map.py <pdf> <first> <last>  -> page of each question number 1-13 (text layer; locate only)
pdf, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
found = {}
started = False
for p in range(a, b + 1):
    t = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-layout', pdf, '-'], capture_output=True, text=True).stdout
    for line in t.splitlines():
        if not started:
            started = bool(re.search(r'SECTION\s*[-–]?\s*A\b|VALUE POINTS', line)); continue
        m = re.match(r'^\s{0,16}(?:Q\.?\s*|Question\s*)?(\d{1,2})\s*[.)]\s+\S', line)
        if m:
            n = int(m.group(1))
            if 1 <= n <= 13 and n not in found and (not found or n > max(found)):
                found[n] = p
print('page map (text layer, locate only): ' + ' · '.join(f'Q{n} p{found[n]}' for n in sorted(found)))
print(f'- question numbers located by the page-map script: {len(found)} of 13')
