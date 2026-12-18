"""ARA 1782 Paralympic Sports Guide — core logic (pure, testable)."""

# name, season, setting, classification note, equipment
SPORTS=[
 ("Para athletics","summer","track","T/F classes by impairment and event","racing wheelchair, prosthetic blade, guide runner"),
 ("Para swimming","summer","pool","S/SB/SM classes by stroke impact","tapper for blind swimmers, starting platform"),
 ("Wheelchair basketball","summer","court","player points 1.0-4.5, team cap on court","sports wheelchair, standard hoop height"),
 ("Goalball","summer","court","B1-B3 visual classes, all wear eyeshades","ball with bells, tactile court lines"),
 ("Boccia","summer","court","BC1-BC4, ramp allowed in BC3","soft leather balls, ramp, pointer"),
 ("Para judo","summer","court","J1/J2 visual classes by weight","tatami, judogi with tactile grip marks"),
 ("Wheelchair rugby","summer","court","0.5-3.5 points, mixed teams","reinforced rugby wheelchair, gloves"),
 ("Sitting volleyball","summer","court","VS1/VS2, seated contact rule","lower net, smaller court"),
 ("Para cycling","summer","track","C/H/T/B classes incl. tandem pilots","handcycle, tricycle, tandem bicycle"),
 ("Para alpine skiing","winter","snow","standing, sitting and vision classes","sit-ski, outriggers, guide skier"),
 ("Para ice hockey","winter","ice","lower-limb impairment, mixed teams","sled, two sticks with picks"),
 ("Wheelchair tennis","summer","court","open and quad divisions","tennis wheelchair, two bounces allowed"),
]
DEMO={"query":"","season":"all","setting":"all"}
def compute(data):
    q=str(data.get("query","")).strip().lower(); season=str(data.get("season","all")); setting=str(data.get("setting","all"))
    if season not in ("all","summer","winter"): raise ValueError("season must be all|summer|winter")
    if setting not in ("all","court","pool","track","field","snow","ice"): raise ValueError("invalid setting")
    rows=[s for s in SPORTS if (season=="all" or s[1]==season) and (setting=="all" or s[2]==setting)
          and (not q or q in (s[0]+" "+s[3]+" "+s[4]).lower())]
    settings=sorted({s[2] for s in rows})
    bars=[]
    for st in ("court","pool","track","field","snow","ice"):
        c=sum(1 for s in rows if s[2]==st)
        if c: bars.append({"k":st,"pct":round(c/max(len(rows),1)*100),"v":str(c)})
    notes=["fair","official"] if rows else ["empty"]
    return {"stats":[{"k":"matches","v":str(len(rows))},
                     {"k":"summer","v":str(sum(1 for s in rows if s[1]=="summer"))},
                     {"k":"winter","v":str(sum(1 for s in rows if s[1]=="winter"))},
                     {"k":"settings","v":str(len(settings))}],
            "bars":bars,
            "items":[{"title":s[0],"sub":s[3]+" · "+s[4],"tag":s[1]+"/"+s[2]} for s in rows],
            "notes":notes}

LABELS = {"matches": "Sports found", "summer": "Summer", "winter": "Winter", "settings": "Settings covered", "court": "Court", "pool": "Pool", "track": "Track", "field": "Field", "snow": "Snow", "ice": "Ice", "fair": "Classification groups athletes by how impairment affects the sport — fairness, not labels.", "official": "Official classes come from IPC/federation classifiers, never from this guide.", "empty": "No sport matches — clear the search or widen the filters."}
SLOGANS = {"en": "Classification, equipment and settings — a respectful first map of Paralympic sport.", "pt": "Classificação, equipamentos e cenários — um primeiro mapa respeitoso do esporte paralímpico.", "es": "Clasificación, equipamiento y escenarios: un primer mapa respetuoso del deporte paralímpico."}
def grafico_svg():
    r = compute(DEMO); W = 880; row_h = 44; H = 96 + len(r["bars"]) * row_h
    esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#171106"/>',
           f'<text x="36" y="46" font-size="26" font-weight="800" fill="#fffbeb">ARA 1782 — Paralympic Sports Guide</text>']
    for i, b in enumerate(r["bars"]):
        y = 76 + i * row_h; w = max(4, min(100, b["pct"])) / 100 * 480
        lab = b["v"] if "·" in b["v"] else LABELS.get(b["k"], b["k"]) + " · " + b["v"]
        out.append(f'<text x="36" y="{y+20}" font-size="16" fill="#d9c08a">{esc(lab)}</text>')
        out.append(f'<rect x="36" y="{y+26}" width="480" height="12" rx="6" fill="#ffffff22"/>')
        out.append(f'<rect x="36" y="{y+26}" width="{w:.1f}" height="12" rx="6" fill="#fbbf24"/>')
        out.append(f'<text x="532" y="{y+38}" font-size="16" font-weight="700" fill="#fbbf24">{b["pct"]}%</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
