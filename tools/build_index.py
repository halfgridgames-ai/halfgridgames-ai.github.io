#!/usr/bin/env python3
"""Builds ../index.html from the GAMES list below.

To move a game to "Out now": give it real store links in `play` / `ios`
(leave a store as None to show a dashed "coming soon to" button), set
status="live", then run:  python3 tools/build_index.py
Images live in img/g/<id>-icon.webp, <id>-hero.webp (live games), <id>-1.webp ...
Every store button gets data-goatcounter-click="<id>-google-play|app-store".
"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAY = "https://play.google.com/store/apps/details?id="

# moods: chill, brainy, cats, action
GAMES = [
  dict(id="studs-up", name="Studs Up", sub="Red Card Football", status="live", accent="#7BE34A", shots=3,
       moods="action", genre="Arcade football",
       desc="Crazy arcade football with no rules. Slide tackle anyone, flatten the ref, beat wild animal teams or play a friend 1v1 online.",
       play=PLAY + "com.studsup.game", ios="https://apps.apple.com/app/id6829033071"),
  dict(id="marble-mayhem", name="Marble Mayhem", sub="Downhill Dash", status="live", accent="#B57CFF", shots=3,
       moods="action", genre="3D marble racing",
       desc="Roll, bump and boost your marble down 41 wild downhill tracks. Grand Prix cups, survival rounds and a daily race to win.",
       play=PLAY + "com.halfgridgames.marblemayhem", ios="https://apps.apple.com/app/id6829033430"),
  dict(id="knot-wizard", name="Knot Wizard", sub="Untangle Puzzle", status="live", accent="#F4B740", shots=3,
       moods="chill brainy", genre="Rope puzzle",
       desc="A relaxing rope puzzle. Drag the pins until no rope crosses and find the secret pictures hidden in the knots.",
       play=PLAY + "com.halfgridgames.knotwizard", ios="https://apps.apple.com/app/id6829033479"),
  dict(id="nest-rows", name="Nest Rows", sub="Owl Logic Puzzle", status="Launching soon", accent="#FF8A3D",
       moods="brainy", desc="Seat every owl on the right branch, one clue at a time. No owls touching!"),
  dict(id="pop-pile", name="Pop Pile", sub="Toy Blast Puzzle", status="live", accent="#FF6FB5", shots=2,
       moods="cats action", genre="Toy blast puzzle",
       desc="Pop matching toys, watch the whole pile tumble and free the kittens from their bubbles.",
       play=PLAY + "com.halfgridgames.poppile", ios=None),
  dict(id="cushion-cats", name="Cushion Cats", sub="Café Puzzle", status="live", accent="#FF9E7A", shots=2,
       moods="cats brainy", genre="Café logic puzzle",
       desc="Every cat has a mood and every mood is a rule. Find the seat where each cat is happy.",
       play=PLAY + "com.halfgridgames.cushioncats", ios=None),
  dict(id="if-it-fits", name="If It Fits", sub="Cat Box Puzzle", status="live", accent="#6CC6F0", shots=2,
       moods="cats brainy", genre="Cat box puzzle",
       desc="If it fits, it sits! Squish every soft, chonky cat into a box until the room is clear.",
       play=PLAY + "com.halfgridgames.ifitfits", ios=None),
  dict(id="clockwork-unwind", name="Clockwork Unwind", sub="3D Puzzle", status="live", accent="#E0A33A", shots=2,
       moods="chill brainy", genre="3D gear puzzle",
       desc="Take apart golden clockwork machines piece by piece and find the treasure inside.",
       play=PLAY + "com.halfgridgames.clockworkunwind", ios=None),
  dict(id="sandcastle-sweep", name="Sandcastle Sweep", sub="Sand Puzzle", status="live", accent="#FFC94A", shots=2,
       moods="chill", genre="Sand puzzle",
       desc="Scoop colourful sand sculptures grain by grain and dig out the gold hidden inside.",
       play=PLAY + "com.halfgridgames.sandcastlesweep", ios=None),
  dict(id="tea-garden-tiles", name="Tea Garden Tiles", sub="Calm Match", status="In testing", accent="#8FD18B",
       moods="chill brainy", desc="Match pairs of painted tiles and grow a peaceful tea garden, one board at a time."),
  dict(id="sand-jars", name="Sand Jars", sub="Sand Sort Puzzle", status="In testing", accent="#E58BD8",
       moods="chill", desc="Pour real falling sand, sort every colour and fill souvenir bottles with sand art."),
  dict(id="frost-swipe", name="Frost Swipe", sub="Scrape & Reveal", status="In testing", accent="#9FDFFF",
       moods="chill", desc="Scrape frozen windows clear in five swipes and reveal the cosy scene behind."),
  dict(id="ferry-jam", name="Ferry Jam", sub="Car Park Puzzle", status="In testing", accent="#FF5F5F",
       moods="brainy", desc="Slide the cars out of the jam so the little red car catches the ferry. 200 harbour levels."),
  dict(id="sheep-shift", name="Sheep Shift", sub="Herding Game", status="In testing", accent="#A8E05F",
       moods="action", desc="Swipe the sheepdog, pen the flock and beat nightfall across meadows, cliffs and snow."),
  dict(id="carousel-sort", name="Carousel Sort", sub="Plush Puzzle", status="In testing", accent="#FF7B9C",
       moods="chill brainy", desc="Send plush animals round the carousel and hop each one off at its own booth. 100 levels at the fair."),
  dict(id="tidy-burrows", name="Tidy Burrows", sub="Cosy Sort", status="In testing", accent="#C9955B",
       moods="chill", desc="Tidy messy woodland burrows and pack every teacup, sock and teddy into the right basket."),
  dict(id="lock-loop", name="Lock Loop", sub="Vault Puzzle", status="In the workshop", accent="#E8B44C",
       moods="brainy", desc="Turn the rings, line up every notch and crack 100 locks to free the key."),
]

E = html.escape
GP_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.6c-.3.3-.5.8-.5 1.4v16c0 .6.2 1.1.5 1.4L13.3 12 4 2.6Zm10.4 10.5 2.6 2.6-10.6 6.1 8-8.7Zm0-2.2-8-8.7L17 8.3l-2.6 2.6Zm3.9 4 2.8-1.6c.8-.5.8-1.9 0-2.4l-2.8-1.6-2.8 2.8 2.8 2.8Z"/></svg>'
AS_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.8.9-.8 0-2-.9-3.3-.9-1.7 0-3.3 1-4.1 2.5-1.8 3.1-.5 7.6 1.3 10.1.8 1.2 1.8 2.6 3.1 2.5 1.3-.1 1.7-.8 3.2-.8s1.9.8 3.3.8c1.4 0 2.2-1.2 3-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.6-1-2.6-4ZM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1 .1 2.1-.6 2.8-1.4Z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M8 5.5v13a1 1 0 0 0 1.5.9l10.4-6.5a1 1 0 0 0 0-1.8L9.5 4.6A1 1 0 0 0 8 5.5Z"/></svg>'

# studio mark for the hero grid tile (same as the nav logo)
MARK_SVG = '<svg viewBox="0 0 712 712"><rect x="10" y="10" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="198" y="10" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="386" y="10" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><path d="M702 42V116Q702 138 680 138H596L702 20Z" fill="#2EC4B6"/><rect x="574" y="10" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="10" y="198" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="198" y="198" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><path d="M514 230V304Q514 326 492 326H408L514 208Z" fill="#2EC4B6"/><rect x="386" y="198" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="564" y="188" width="148" height="148" rx="32" fill="#FF6F59"/><rect x="10" y="386" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><path d="M326 418V492Q326 514 304 514H220L326 396Z" fill="#2EC4B6"/><rect x="198" y="386" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="376" y="376" width="148" height="148" rx="32" fill="#FF6F59"/><rect x="564" y="376" width="148" height="148" rx="32" fill="#2EC4B6"/><path d="M138 606V680Q138 702 116 702H32L138 584Z" fill="#2EC4B6"/><rect x="10" y="574" width="128" height="128" rx="22" fill="none" stroke="#7A808A" stroke-width="20"/><rect x="188" y="564" width="148" height="148" rx="32" fill="#FF6F59"/><rect x="376" y="564" width="148" height="148" rx="32" fill="#2EC4B6"/><rect x="564" y="564" width="148" height="148" rx="32" fill="#FF6F59"/></svg>'


def full(g):
    return f'{g["name"]}: {g["sub"]}'


def store_btn(g, store):
    url = g["play"] if store == "gp" else g["ios"]
    label = "Google Play" if store == "gp" else "App Store"
    svg = GP_SVG if store == "gp" else AS_SVG
    cls = "btn gp" if store == "gp" else "btn ios"
    slug = "google-play" if store == "gp" else "app-store"
    if not url:
        return (f'<span class="{cls} soonbtn" data-store="{store}" aria-disabled="true">{svg}'
                f'<span><small>COMING SOON TO</small>{label}</span></span>')
    top = "GET IT ON" if store == "gp" else "DOWNLOAD ON THE"
    return (f'<a class="{cls}" data-store="{store}" href="{E(url)}" data-goatcounter-click="{g["id"]}-{slug}" '
            f'data-goatcounter-title="{E(g["name"])}: {label}">{svg}<span><small>{top}</small>{label}</span></a>')


def shot_h(gid, i):
    from PIL import Image
    with Image.open(ROOT / "img" / "g" / f"{gid}-{i}.webp") as im:
        return round(im.height * 300 / im.width)


def live_card(g):
    shots = "".join(
        f'<img src="img/g/{g["id"]}-{i}.webp" alt="{E(g["name"])} screenshot {i}" width="300" height="{shot_h(g["id"], i)}" loading="lazy">'
        for i in range(1, g["shots"] + 1))
    web = ""
    if g.get("web"):
        web = (f'<a class="btn web" href="{E(g["web"])}" data-goatcounter-click="{g["id"]}-web" '
               f'data-goatcounter-title="{E(g["name"])}: Play in browser">{PLAY_SVG}<span><small>NO DOWNLOAD</small>Play in your browser</span></a>')
    return f'''
<article class="live" id="{g["id"]}" data-moods="{g["moods"]}" style="--ac:{g["accent"]}">
  <div class="live-main">
    <div class="banner"><img src="img/g/{g["id"]}-hero.webp" alt="" width="800" height="391" loading="lazy"></div>
    <div class="live-head">
      <img class="icon" src="img/g/{g["id"]}-icon.webp" alt="{E(g["name"])} icon" width="96" height="96">
      <div><h3>{E(g["name"])}</h3><p class="sub">{E(g["sub"])}</p></div>
    </div>
    <p class="chips"><span>Free</span><span>{E(g["genre"])}</span><span>{" + ".join(x for x, u in (("iPhone", g["ios"]), ("Android", g["play"])) if u)}</span></p>
    <p class="desc">{E(g["desc"])}</p>
    <div class="btns">{store_btn(g, "gp")}{store_btn(g, "ios")}{web}</div>
  </div>
  <div class="shots" tabindex="0" aria-label="{E(g["name"])} screenshots">{shots}</div>
</article>'''


def soon_card(g):
    return f'''
<article class="soon" id="{g["id"]}" data-moods="{g["moods"]}" style="--ac:{g["accent"]}">
  <img class="peek" src="img/g/{g["id"]}-1.webp" alt="{E(g["name"])} screenshot" width="300" height="533" loading="lazy">
  <div class="soon-body">
    <img class="icon" src="img/g/{g["id"]}-icon.webp" alt="{E(g["name"])} icon" width="64" height="64" loading="lazy">
    <h3>{E(g["name"])}<span>{E(g["sub"])}</span></h3>
    <p>{E(g["desc"])}</p>
    <span class="pill">{E(g["status"])}</span>
  </div>
</article>'''


def grid_cell(g, i):
    live = g["status"] == "live"
    return (f'<a class="cell{" on" if live else ""}" href="#{g["id"]}" style="--i:{i};--ac:{g["accent"]}" '
            f'aria-label="{E(full(g))}"><img src="img/g/{g["id"]}-icon.webp" alt="" width="128" height="128">'
            f'{"<b>OUT NOW</b>" if live else ""}</a>')


def build():
    live = [g for g in GAMES if g["status"] == "live"]
    soon = [g for g in GAMES if g["status"] != "live"]
    # hero grid: 4 wide; games + logo + 'more' tile, padded with teal brand tiles (half teal, coral) like the studio mark
    cells = [grid_cell(g, i) for i, g in enumerate(GAMES)]
    cells.insert(5, '<span class="cell logo-cell" style="--i:5" aria-hidden="true">' + MARK_SVG + '</span>')
    cells.insert(10, '<a class="cell more" style="--i:10" href="#coming-soon"><span><i>+</i>more on the way</span></a>')
    # pad to a full row of 4 with plain studio-teal tiles, like the mark's filled squares
    while len(cells) % 4:
        cells.append(f'<span class="cell brand-cell" style="--i:{len(cells)}" aria-hidden="true"></span>')
    tpl = (ROOT / "tools" / "index.template.html").read_text().replace("GP_SVG", GP_SVG).replace("AS_SVG", AS_SVG)
    out = (tpl.replace("{{GRID}}", "\n".join(cells))
              .replace("{{LIVE}}", "".join(live_card(g) for g in live))
              .replace("{{SOON}}", "".join(soon_card(g) for g in soon))
              .replace("{{N_LIVE}}", str(len(live)))
              .replace("{{N_SOON}}", str(len(soon)))
              .replace("{{N_ALL}}", str(len(GAMES)))
              .replace("{{LIVE_NAMES}}", ", ".join(full(g) for g in live)))
    (ROOT / "index.html").write_text(out)
    print("index.html built:", len(live), "out now,", len(soon), "coming soon")


if __name__ == "__main__":
    build()
