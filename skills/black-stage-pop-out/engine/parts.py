"""Pieces for scenes.py. Everything is plain HTML; stage.js moves it."""
import math, os
SK = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))


def logo(n, w): return f'<img src="assets/logos/{n}.svg" width="{w}" height="{w}" style="display:block" alt="">'


def _line(parts, mark):
    h = ""
    for q in parts:
        it = isinstance(q, tuple); s = q[0] if it else q
        cs = "".join(f'<span class="c">{" " if c == " " else c}</span>' for c in s)
        h += f"<i>{cs}</i>" if it else cs
    return f'<span class="ln {mark}"><span class="t">{h}</span>{"<span class=m></span>" if mark else ""}</span>'


def lock(i, lines, style="", cls=""):
    """A lockup. lines: [[parts], mark]; a part is "Bold words " or ("Italic word",); mark is "", "under" or "bar"."""
    return f'<div class="lock {cls}" id="{i}" style="{style}" data-layout-allow-overlap>' + "".join(_line(p, m) for p, m in lines) + "</div>"


def title(i, *lines): return lock(i, lines, cls="title")
def label(i, x, y, *lines, size=46): return lock(i, lines, f"left:{x}px;top:{y}px;font-size:{size}px", "lab")


def burst(i, x, y, s):
    """Claude's mark on a tile with loose rays around it, centred on x, y. s is the tile."""
    import math
    n = 13; R = ""
    for k in range(n):
        a = 360 / n * k + (k * 37 % 11 - 5); l = [1, .72, .9, .64, 1.02, .8, .7, .95, .66, .88, 1, .74, .84][k]; w = [15, 11, 14, 10, 15, 12, 11, 14, 10, 13, 14, 11, 12][k]
        R += f'<rect class="ray" x="{-w / 2 * s / 130:.1f}" y="{-s * (.62 + .62 * l):.1f}" width="{w * s / 130 * 1.15:.1f}" height="{s * .62 * l + s * .2:.1f}" rx="{w * s / 230:.1f}" transform="rotate({a:.1f})" fill="#c46a50"/>'
    return (f'<div class="abs glow" id="{i}" style="left:{x}px;top:{y}px"><svg class="abs rays" style="left:{-s * 1.5}px;top:{-s * 1.5}px" width="{3 * s}" height="{3 * s}" viewBox="{-1.5 * s} {-1.5 * s} {3 * s} {3 * s}"><g class="spin">{R}</g></svg>'
            f'<div class="tile" style="left:{-s / 2}px;top:{-s / 2}px;width:{s}px;height:{s}px;border-radius:{s * .1:.0f}px;background:#d97757"><img src="assets/logos/claude-white.svg" width="{s * .66:.0f}" height="{s * .66:.0f}" alt=""></div></div>')


def tile(i, x, y, s, inner, bg="#161616", name="", cls=""):
    return f'<div class="abs {cls}" id="{i}" style="left:{x}px;top:{y}px"><div class="tile" style="left:{-s / 2}px;top:{-s / 2}px;width:{s}px;height:{s}px;background:{bg}">{inner}</div>' + (f'<div class="name" style="left:-150px;top:{s / 2 + 16}px">{name}</div>' if name else "") + "</div>"


def phone(i, x, y, w, inner, h=None):
    h = h or round((w - 30) * 16 / 9 + 30); return f'<div class="phone" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="scr">{inner}</div><div class="isl"></div></div>'


def composer(i, x, y, w, h, inner="", model="Opus 5.6"):
    return (f'<div class="comp" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}<div class="plus">+</div><div class="model">{model}</div>'
            '<div class="send"><svg width="34" height="34" viewBox="0 0 34 34"><path d="M17 29V6M7 15L17 5L27 15" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>')


def wordmark(i, x, y, s): return f'<div class="word" id="{i}" style="left:{x}px;top:{y}px;font-size:{s}px">{logo("claude", round(s * .95))}<span>Claude</span></div>'


EYE = '<svg width="{w}" height="{w}" viewBox="0 0 60 60"><path d="M5 33C11 18 21 12 30 12S49 18 55 33" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/><circle cx="30" cy="35" r="14" fill="#fff"/></svg>'
def eye(w): return EYE.format(w=w)


# ---------- tickets, people, web pages, steps ----------
def svg(inner, i="", c=""): return f'<svg class="abs {c}" {f"id={i}" if i else ""} style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920">{inner}</svg>'
def path(c, d, i="", st=""):
    """One line inside svg(). Class "wire" is grey, "hot" is the accent; draw() draws it."""
    return f'<path {f"id={i} " if i else ""}class="{c}" pathLength="1" d="{d}" style="{st}"/>'
def person(w, c="#fff"): return f'<svg width="{w}" height="{w}" viewBox="0 0 60 60"><circle cx="30" cy="20" r="11.5" fill="{c}"/><path d="M8 54C8 40 17 35.500 30 35.500S52 40 52 54Z" fill="{c}"/></svg>'
def bubble(w, c="#1f8f43"): return f'<svg width="{w}" height="{w}" viewBox="0 0 60 60"><path d="M12 8H48a8 8 0 0 1 8 8V36a8 8 0 0 1-8 8H28L15 55V44H12a8 8 0 0 1-8-8V16a8 8 0 0 1 8-8Z" fill="#fff"/><circle cx="19" cy="26" r="3.600" fill="{c}"/><circle cx="30" cy="26" r="3.600" fill="{c}"/><circle cx="41" cy="26" r="3.600" fill="{c}"/></svg>'
def cursor(w): return f'<svg width="{w}" height="{w}" viewBox="0 0 40 40"><path d="M8 4L33 21L21.500 23.500L28 36L22 38.500L16 26L8 34Z" fill="#fff" stroke="#111" stroke-width="2.600" stroke-linejoin="round"/></svg>'


def ptile(i, x, y, s, inner, cls="", st=""):
    """A dark tile centred on x, y. lit("#id .on", t) turns it the accent colour."""
    return f'<div class="ptile {cls}" id="{i}" style="left:{x - s / 2:.0f}px;top:{y - s / 2:.0f}px;width:{s}px;height:{s}px;{st}"><div class="on"></div>{inner}</div>'


def ticket(i, x, y, w, name="General Admission", price="", event="Your Event 2027", hot=False, st="", cls=""):
    """A ticket centred on x, y: dark, or the accent colour with hot=True. One word is set large, two words on two lines (join them with \u00a0 to keep one line)."""
    h = w * 280 / 620; a, _, b = name.partition(" ")
    d = "M22 2H456a14 14 0 0 0 28 0H598a20 20 0 0 1 20 20V258a20 20 0 0 1-20 20H484a14 14 0 0 0-28 0H22a20 20 0 0 1-20-20V22A20 20 0 0 1 22 2Z"
    big = min(176, round(1280 / len(a)))
    nm = (f'<g transform="translate(32 132) scale(.78 1)"><text class="it" font-size="86">{a}</text><text class="it" y="70" font-size="86">{b}</text></g>' if b
          else f'<g transform="translate(30 {192 - (176 - big) * .3:.0f}) scale(.8 1)"><text class="it" font-size="{big}">{a}</text></g>')
    B = [4, 7, 3, 9, 5, 3, 8, 4, 6, 10, 3, 5, 7]
    bars = "".join(f'<rect x="516" y="{44 + sum(B[:k]) * 2.62:.1f}" width="62" height="{q * 1.5:.1f}" fill="#fff" opacity=".9"/>' for k, q in enumerate(B))
    return (f'<div class="abs {cls}" id="{i}" style="left:{x - w / 2:.1f}px;top:{y - h / 2:.1f}px;width:{w}px;height:{h:.1f}px;{st}"><svg class="tkt{" tkh" if hot else ""}" width="{w}" height="{h:.1f}" viewBox="0 0 620 280">'
            f'<path class="tktb" d="{d}"/><path d="M470 26V254" stroke="#fff" stroke-opacity=".6" stroke-width="3" stroke-dasharray="7 9"/>'
            f'<text x="32" y="50" font-size="24" font-weight="640" opacity=".88">{event}</text>{nm}<text x="32" y="250" font-size="26" font-weight="660" opacity=".9">Admit one</text><text x="444" y="250" font-size="34" font-weight="740" text-anchor="end">{price}</text>{bars}</svg></div>')


def site(i, x, y, w, h, inner, cls="", st=""):
    """A light browser window. Inside, .btn is a button and .ln0 a grey line of copy; content starts 56 px down."""
    return f'<div class="site {cls}" id="{i}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}"><div class="bar0"><u style="left:24px"></u><u style="left:52px"></u><u style="left:80px"></u></div>{inner}</div>'


def step(i, x, y, w, icon, name, note="", bg="#141414"):
    """One step or channel: an icon and a name, with an optional small second line. y is its middle; stack them 150 px apart."""
    t = f'<b style="left:126px;top:13px">{name}</b><s style="left:126px;top:63px">{note}</s>' if note else f'<b style="left:126px;top:31px;font-size:42px">{name}</b>'
    return f'<div class="rowc" id="{i}" style="left:{x}px;top:{y - 59}px;width:{w}px;height:118px;border-radius:30px"><div class="on2"></div><div class="ico" style="background:{bg}">{icon}</div>{t}</div>'


def seats(front=3, rows=8):
    """A seat map in front of a stage at y 462-554. Front rows are class "sv", the rest "sg": tween their fill to light a level."""
    o = ""
    for r in range(rows):
        R = 262 + r * 72; n = int(math.radians(112) * R / 45)
        for k in range(n + 1):
            t = math.radians(34 + 112 * k / n); x, y = 540 + R * math.cos(t) * 1.02, 392 + R * math.sin(t)
            if abs(x - 540) < 424 and abs(x - 540) > 16 + r * 2: o += f'<circle class="{"sv" if r < front else "sg"}" cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#383838"/>'
    return '<div class="abs podium">Stage</div>' + svg(o)
