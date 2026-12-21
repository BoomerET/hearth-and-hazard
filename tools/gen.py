"""Generate the Hearth and Hazard Foundry module source (JSON).

Usage: python3 gen.py <module folder>
Inn data lives in inns.py (1-10) and inns_<group>.py (11-100).
"""
import json, random, sys
from html import escape as esc
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import inns, inns_city, inns_road, inns_wild, inns_dungeon, inns_exotic

MOD, PACK = "hearth-and-hazard", "inns"
OUT = Path(sys.argv[1])
rng = random.Random(5078)
CH = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def rid(): return "".join(rng.choice(CH) for _ in range(16))

GROUPS = [  # (name, folder color, roll-table icon)
    ("Town and City", "#6b4a2b", "icons/svg/house.svg"),
    ("Road and River", "#4b5e3a", "icons/svg/wing.svg"),
    ("Wilderness", "#2f5a3e", "icons/svg/oak.svg"),
    ("Dungeon-Side", "#5a2f2f", "icons/svg/door-exit.svg"),
    ("Strange and Exotic", "#4a3a6b", "icons/svg/mystery-man.svg"),
]
# Groups for the first ten inns (they predate the groups).
FIRST_TEN = ["Dungeon-Side", "Road and River", "Town and City", "Road and River", "Town and City",
             "Dungeon-Side", "Wilderness", "Town and City", "Road and River", "Town and City"]

def uuid(eid, name): return f"@UUID[Compendium.{MOD}.{PACK}.JournalEntry.{eid}]{{{name}}}"

def page(entry_id, name, html):
    pid = rid()
    return {"_id": pid, "_key": f"!journal.pages!{entry_id}.{pid}", "name": name, "type": "text",
            "title": {"show": False, "level": 1}, "text": {"format": 1, "content": html},
            "sort": 0, "ownership": {"default": -1}, "flags": {}}

def entry(name, html, folder, sort, eid):
    return {"_id": eid, "_key": f"!journal!{eid}", "name": name, "folder": folder, "sort": sort,
            "ownership": {"default": 0}, "flags": {}, "pages": [page(eid, name, html)]}

def folder(name, sort, color, fid):
    return {"_id": fid, "_key": f"!folders!{fid}", "name": name, "type": "JournalEntry",
            "folder": None, "sort": sort, "sorting": "m", "color": color, "flags": {}}

def inn_html(n, d, group):
    rows = "".join(f"<tr><td>{esc(s)}</td><td>{esc(p)}</td></tr>" for s, p in d["services"])
    reacts = "".join(f"<li>{esc(r)}</li>" for r in d["reactions"])
    return f"""<div class="hh-inn">
<header class="hh-header"><span class="hh-num">No. {n} \u00b7 {esc(group)}</span><h1>{esc(d['name'])}</h1>
<p class="hh-tagline">{esc(d['tagline'])}</p>
<p class="hh-meta"><span>Where: {esc(d['where'])}</span><span>Price tier: {esc(d['tier'])}</span><span>Best for: {esc(d['best'])}</span></p></header>
<p class="hh-desc">{esc(d['desc'])}</p>
<div class="hh-statblock"><h2>Host</h2>
<p><strong>{esc(d['host'])}</strong>, {esc(d['host_role'])}.</p>
<p><em>Traits:</em> {esc(d['traits'])}.</p>
<p><em>Skills:</em> {esc(d['skills'])}.</p></div>
<h2>Services and prices</h2>
<table class="hh-prices"><thead><tr><th>Service</th><th>Price</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Reactions</h2><ul class="hh-reactions">{reacts}</ul>
<div class="hh-box hh-rumor"><h3>House rumor</h3><p>{esc(d['rumor'])}</p></div>
<div class="hh-box hh-hook"><h3>Hook</h3><p>{esc(d['hook'])}</p></div>
<section class="secret hh-secret" id="secret-{rid()}"><h3>Secret (GM only)</h3><p>{esc(d['secret'])}</p></section>
</div>"""

HOWTO = """<div class="hh-inn">
<header class="hh-header"><h1>Hearth and Hazard</h1>
<p class="hh-tagline">100 inns, taverns and lodgings for GURPS Fourth Edition, Dungeon Fantasy style.</p></header>
<p class="hh-desc">Each entry gives the heroes a place to sleep, a host to deal with, a rumor to chase and trouble to fall into.  Everything uses Basic Set rules and assumes a world where adventurers are common, dungeons are nearby, and coin talks.</p>
<h2>How the book is organized</h2>
<p>The 100 inns are split into five groups of 20, each in its own folder: Town and City, Road and River, Wilderness, Dungeon-Side, and Strange and Exotic.  Each group has a 1d20 roll table in the Hearth and Hazard: Roll Tables compendium, and the Quick-Pick Table lists every inn with its roll.</p>
<h2>Entry format</h2>
<p>Every inn lists its look and feel, the host (key traits and skill levels), services and prices, reaction modifiers, a house rumor, a hook, and a secret.  Secrets sit in Foundry secret blocks: players never see them, and the GM can reveal one with a click.  Several inns refer to each other by number, so a campaign can link them.</p>
<h2>Prices</h2>
<p>Costs are in $ and sit roughly in line with a Status 0 cost of living in a TL3 town.  Adjust by up to 50% for remote or wealthy places.</p>
<table class="hh-prices"><thead><tr><th>Service</th><th>Typical price</th></tr></thead><tbody>
<tr><td>Floor space in the common room</td><td>$5</td></tr>
<tr><td>Bed in a shared room</td><td>$10</td></tr>
<tr><td>Private room</td><td>$25</td></tr>
<tr><td>Fine suite</td><td>$100 and up</td></tr>
<tr><td>Simple meal / hearty meal with drink</td><td>$3 / $8</td></tr>
<tr><td>Mug of ale</td><td>$1</td></tr>
<tr><td>Stabling, per mount per night</td><td>$5</td></tr></tbody></table>
<h2>Running the evening</h2>
<ul class="hh-reactions">
<li>Roll a reaction for the host when the party arrives, applying the entry's modifiers.</li>
<li>Allow one Carousing roll per hero per evening ($10 to $20 in drinks).  Success gives the house rumor.  Critical success gives the secret.  Failure by 5 or more starts the hook, or a brawl.</li>
<li>Streetwise works instead of Carousing in rough places.  Savoir-Faire (High Society) works instead in fine ones.</li>
<li>Strange and Exotic inns often charge in favors, memories or stories.  Treat those prices as hooks of their own.</li></ul>
</div>"""

def main():
    for sub in ("src/inns", "src/tables", "styles"):
        (OUT / sub).mkdir(parents=True, exist_ok=True)

    # ID order kept from v0.2 so the first ten inns keep their IDs.
    f_intro = folder("Start Here", 0, "#7a5c2e", rid())
    rid()  # old "Inns 1-10" folder id, retired
    all_inns = [(d, FIRST_TEN[i]) for i, d in enumerate(inns.INNS)]
    for m in (inns_city, inns_road, inns_wild, inns_dungeon, inns_exotic):
        all_inns += [(d, m.CAT) for d in m.INNS]
    assert len(all_inns) == 100
    inn_ids = [rid() for _ in all_inns]

    gfolders = {g: folder(g, (k + 1) * 100000, color, rid()) for k, (g, color, _) in enumerate(GROUPS)}
    docs = [f_intro, *gfolders.values()]

    by_group = {g: [] for g, _, _ in GROUPS}
    for n, ((d, g), eid) in enumerate(zip(all_inns, inn_ids), 1):
        docs.append(entry(f"{n:03d}. {d['name']}", inn_html(n, d, g), gfolders[g]["_id"], n * 1000, eid))
        by_group[g].append((n, d, eid))
    for g, items in by_group.items():
        assert len(items) == 20, (g, len(items))

    sections = ""
    for g, _, _ in GROUPS:
        rows = "".join(f"<tr><td>{r}</td><td>{n}</td><td>{uuid(eid, esc(d['name']))}</td>"
                       f"<td>{esc(d['tier'])}</td><td>{esc(d['best'])}</td></tr>"
                       for r, (n, d, eid) in enumerate(by_group[g], 1))
        sections += (f"<h2>{esc(g)}</h2><table class=\"hh-prices\"><thead><tr><th>1d20</th><th>No.</th><th>Inn</th>"
                     f"<th>Price tier</th><th>Best for</th></tr></thead><tbody>{rows}</tbody></table>")
    pick = f"""<div class="hh-inn"><header class="hh-header"><h1>Quick-Pick Table</h1>
<p class="hh-tagline">Roll 1d20 in the group that fits where the party is, or choose by price and purpose.  Click a name to open the inn.</p></header>
{sections}</div>"""
    docs.append(entry("How to Use", HOWTO, f_intro["_id"], 1000, rid()))
    docs.append(entry("Quick-Pick Table", pick, f_intro["_id"], 2000, rid()))

    for d in docs:
        kind = "folder" if d["_key"].startswith("!folders!") else "entry"
        safe = "".join(c if c.isalnum() else "_" for c in d["name"]).strip("_")
        (OUT / "src" / PACK / f"{kind}_{safe}_{d['_id']}.json").write_text(json.dumps(d, indent=2, ensure_ascii=False))

    # One 1d20 roll table per group.
    for k, (g, _, icon) in enumerate(GROUPS):
        tid = rid()
        results = []
        for r, (n, d, eid) in enumerate(by_group[g], 1):
            res = rid()
            results.append({"_id": res, "_key": f"!tables.results!{tid}.{res}", "type": "document", "name": d["name"],
                            "documentUuid": f"Compendium.{MOD}.{PACK}.JournalEntry.{eid}",
                            "description": f"<p>No. {n}.  {esc(d['tagline'])}</p>",
                            "img": icon, "weight": 1, "range": [r, r], "drawn": False, "flags": {}})
        table = {"_id": tid, "_key": f"!tables!{tid}", "name": f"Hearth and Hazard: {g}",
                 "img": "icons/svg/d20-grey.svg", "formula": "1d20",
                 "description": f"<p>Roll for a random {esc(g.lower())} inn.  Click the result to open its journal entry.</p>",
                 "replacement": True, "displayRoll": True, "folder": None, "sort": (k + 1) * 1000,
                 "ownership": {"default": 0}, "flags": {MOD: {"innTable": True}}, "results": results}
        safe = "".join(c if c.isalnum() else "_" for c in g)
        (OUT / "src" / "tables" / f"table_{safe}_{tid}.json").write_text(json.dumps(table, indent=2, ensure_ascii=False))

    module = {
        "id": MOD, "title": "Hearth and Hazard: Inns for GURPS",
        "description": "100 inns, taverns and lodgings for GURPS Fourth Edition, Dungeon Fantasy style, as a journal compendium with 1d20 roll tables.",
        "version": "1.1.0",
        "compatibility": {"minimum": "13", "verified": "14"},
        "authors": [{"name": "N5BA"}],
        "url": "https://github.com/BoomerET/hearth-and-hazard",
        "manifest": "https://github.com/BoomerET/hearth-and-hazard/releases/latest/download/module.json",
        "download": "https://github.com/BoomerET/hearth-and-hazard/releases/download/v1.1.0/hearth-and-hazard.zip",
        "styles": ["styles/hearth.css"],
        "esmodules": ["scripts/hearth.js"],
        "packs": [{"name": PACK, "label": "Hearth and Hazard: Inns", "path": f"packs/{PACK}",
                   "type": "JournalEntry", "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}},
                  {"name": "tables", "label": "Hearth and Hazard: Roll Tables", "path": "packs/tables",
                   "type": "RollTable", "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}}],
        "packFolders": [{"name": "Hearth and Hazard", "sorting": "m", "color": "#4a3520", "packs": [PACK, "tables"]}],
    }
    (OUT / "module.json").write_text(json.dumps(module, indent=2))

main()
