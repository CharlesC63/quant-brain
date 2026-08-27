import re, os, difflib

UP = "/sessions/amazing-modest-archimedes/mnt/uploads"
handoff = open(os.path.join(UP, "ThinkOrSwim_Studies_HANDOFF.md"), encoding="utf-8", errors="replace").read()
blocks = re.findall(r"```thinkscript\n(.*?)```", handoff, re.S)

file_map = [
    ("OptionsUltra_v10_1_RegimeDetector.ts", 0),
    ("SectorMomentum_3_10_v4.ts", 1),
    ("SP_Aggregate_TICK.ts", 2),
    ("NASDAQ_Aggregate_TICK.ts", 3),
    ("MAG7_Pressure.ts", 4),
    ("Manual_Gamma_Levels.ts", 5),
    ("Expected_Move_VIX1D.ts", 6),
    ("VWAP_Sigma_Bands.ts", 7),
    ("PriorDay_Overnight_Levels.ts", 8),
]

def strip_comments(txt):
    out = []
    for ln in txt.splitlines():
        # remove comment: # to end of line, but careful — thinkscript has no # inside strings normally
        # remove strings first to protect
        s = ln
        # naive: find # not inside quotes
        res = []
        inq = False
        for ch in s:
            if ch == '"': inq = not inq
            if ch == '#' and not inq:
                break
            res.append(ch)
        out.append(''.join(res))
    return out

def tokens(txt):
    lines = strip_comments(txt)
    joined = ' '.join(lines)
    joined = re.sub(r'\s+', ' ', joined)
    # split into statements on ; and { } for readable diff
    stmts = re.split(r'(?<=[;{}])', joined)
    return [s.strip() for s in stmts if s.strip()]

print("=== SEMANTIC DIFF (comments/whitespace stripped) ===")
codes = {}
for fname, idx in file_map:
    f = tokens(open(os.path.join(UP, fname), encoding="utf-8", errors="replace").read())
    b = tokens(blocks[idx])
    codes[fname] = open(os.path.join(UP, fname), encoding="utf-8", errors="replace").read()
    if f == b:
        print(f"{fname}: CODE IDENTICAL to handoff")
    else:
        diff = [d for d in difflib.unified_diff(f, b, fromfile=fname, tofile="handoff", lineterm="") if d.startswith(('+','-')) and not d.startswith(('+++','---'))]
        print(f"{fname}: {len(diff)} semantic differences:")
        for d in diff[:40]: print("   ", d)

# ---------- STATIC SCANS ----------
print("\n\n=== STATIC SCANS ===")
VALID_NUMFMT = {"DOLLAR","TWO_DECIMAL_PLACES","THREE_DECIMAL_PLACES"}

for fname, idx in file_map:
    src = codes[fname]
    lines = src.splitlines()
    nocomment = strip_comments(src)
    body = '\n'.join(nocomment)
    print(f"\n--- {fname} ---")

    # 1. identifier declarations, handle script blocks separately
    # find script blocks and their spans
    script_spans = []
    for m in re.finditer(r'\bscript\s+(\w+)\s*\{', body):
        depth = 1; i = m.end()
        while i < len(body) and depth:
            if body[i] == '{': depth += 1
            elif body[i] == '}': depth -= 1
            i += 1
        script_spans.append((m.start(), i, m.group(1)))
    def in_script(pos):
        return any(a <= pos < b for a,b,_ in script_spans)

    decls = {}  # lower -> list of (kind, name)
    for m in re.finditer(r'\b(def|plot|input|script)\s+(\w+)', body):
        kind, name = m.group(1), m.group(2)
        scope = 'script' if in_script(m.start()) and kind != 'script' else 'global'
        decls.setdefault((scope, name.lower()), []).append((kind, name))
    # collisions within same scope
    coll = {k:v for k,v in decls.items() if len(v) > 1 and len(set(x[0] for x in v))>=1 and len(v)>1}
    real_coll = {}
    for (scope,lname), v in decls.items():
        if len(v) > 1:
            real_coll[(scope,lname)] = v
    if real_coll:
        for k,v in real_coll.items(): print(f"  COLLISION [{k[0]}]: {v}")
    else:
        print("  identifier collisions: none")

    # 2. NumberFormat
    bad = [c for c in re.findall(r'NumberFormat\.(\w+)', body) if c not in VALID_NUMFMT]
    print(f"  NumberFormat: {'BAD: '+str(set(bad)) if bad else 'all valid'}")

    # 3. recursive defs without CompoundValue: def X = ... X[1] ... without CompoundValue
    recs = []
    for m in re.finditer(r'def\s+(\w+)\s*=\s*([^;]+);', body):
        name, expr = m.group(1), m.group(2)
        if re.search(r'\b'+re.escape(name)+r'\s*\[', expr, re.I) and 'CompoundValue' not in expr:
            recs.append(name)
    print(f"  unseeded recursive defs: {recs if recs else 'none'}")

    # 4. reserved-ish words used as identifiers
    reserved_risk = {'vol','cap','price','dev','h','l','na','eps','er','sc'}
    used = [n for (sc_,n),v in decls.items() if n in reserved_risk]
    # 5. plots referencing GetValue/fold with variable index — skip

    # 6. check every plot gated by barOK/isData or constant
    plots = re.findall(r'plot\s+(\w+)\s*=\s*([^;]+);', body)
    ungated = [p for p,e in plots if not re.search(r'\b(barOK|isData|IsNaN\(close\)|!IsNaN)\b', e) and 'if' in e or (('if' not in e))]
    # simpler: report plots whose expr lacks any NaN-gating token
    ungated = [p for p,e in plots if not re.search(r'barOK|isData|IsNaN', e)]
    print(f"  plots without NaN gate: {ungated if ungated else 'none'}")

    # 7. functions used — spot check for typos against a whitelist of known builtins
    funcs = set(re.findall(r'\b([A-Za-z_]\w*)\s*\(', body))
    known = {'close','open','high','low','volume','Average','MovingAverage','ExpAverage','StDev','Max','Min','AbsValue',
             'Power','Sqrt','Sqr','Log','GetValue','CompoundValue','IsNaN','GetDay','GetWeek','GetMonth','GetAggregationPeriod',
             'SecondsFromTime','SecondsTillTime','AddLabel','AddChartBubble','AddCloud','Alert','AsText','CreateColor',
             'DefineGlobalColor','GlobalColor','SetDefaultColor','SetStyle','SetLineWeight','HideBubble','HideTitle',
             'SetPaintingStrategy','AssignValueColor','SetHiding','fold','if','nameZ','nameDir','nameOK','Sum','TotalSum','Crosses'}
    unknown = {f for f in funcs if f not in known}
    if unknown: print(f"  unrecognized function calls (verify): {sorted(unknown)}")
