import re, difflib, os, sys, json

UP = "/sessions/amazing-modest-archimedes/mnt/uploads"
handoff = open(os.path.join(UP, "ThinkOrSwim_Studies_HANDOFF.md"), encoding="utf-8", errors="replace").read()

# extract thinkscript blocks in order
blocks = re.findall(r"```thinkscript\n(.*?)```", handoff, re.S)
print(f"handoff embedded blocks: {len(blocks)}")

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

def norm(txt):
    lines = []
    for ln in txt.splitlines():
        ln = ln.rstrip()
        lines.append(ln)
    # drop leading/trailing empties
    while lines and not lines[0].strip(): lines.pop(0)
    while lines and not lines[-1].strip(): lines.pop()
    return lines

print("\n=== DIFF: uploaded file vs handoff block ===")
for fname, idx in file_map:
    f = norm(open(os.path.join(UP, fname), encoding="utf-8", errors="replace").read())
    b = norm(blocks[idx])
    diff = list(difflib.unified_diff(f, b, fromfile=fname, tofile=f"handoff[{idx}]", lineterm=""))
    if not diff:
        print(f"{fname}: IDENTICAL")
    else:
        # count real changed lines
        changed = [d for d in diff if d.startswith(('+','-')) and not d.startswith(('+++','---'))]
        print(f"{fname}: {len(changed)} differing lines")
        for d in diff[:80]:
            print("   ", d)
