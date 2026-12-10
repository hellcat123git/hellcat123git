"""Generate hellcat.svg: a terminal window with matrix rain, glitch title and redacted lines.
Typing uses SMIL (works in Safari too); motion uses CSS transforms. No JS, no external fonts (GitHub strips both)."""
import random, sys
from html import escape

random.seed(7)
W, H = 860, 360
FONT = "'SF Mono',Menlo,Consolas,'Liberation Mono','Courier New',monospace"
CW = 10.9  # approx monospace char width at 18px
GLYPHS = "01ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉ#$%&*<>/\\"

out = []
o = out.append
o(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="hellcat: access level insufficient">')
o(f"""<style>
text{{font-family:{FONT}}}
.rain{{fill:#00ff88;font-size:13px;opacity:.13}}
.c{{animation:fall linear infinite}}
@keyframes fall{{from{{transform:translateY(-{H}px)}}to{{transform:translateY({H}px)}}}}
.p{{fill:#00ff88;font-size:18px}} .w{{fill:#c9d1d9;font-size:18px}} .dim{{fill:#6e7681;font-size:18px}}
.title{{font-size:64px;font-weight:800;letter-spacing:6px}}
.g1{{fill:#ff2e63;animation:g1 2.6s infinite steps(1)}} .g2{{fill:#08f7fe;animation:g2 2.6s infinite steps(1)}}
.g0{{fill:#e6edf3}}
@keyframes g1{{0%,100%{{transform:translate(0,0)}}8%{{transform:translate(-4px,2px)}}10%{{transform:translate(3px,-2px)}}12%{{transform:translate(0,0)}}60%{{transform:translate(5px,1px)}}62%{{transform:translate(0,0)}}}}
@keyframes g2{{0%,100%{{transform:translate(0,0)}}8%{{transform:translate(4px,-2px)}}10%{{transform:translate(-3px,2px)}}12%{{transform:translate(0,0)}}60%{{transform:translate(-5px,-1px)}}62%{{transform:translate(0,0)}}}}
.bar{{fill:#e6edf3;animation:fl 3s infinite}}
@keyframes fl{{0%,100%{{opacity:1}}47%{{opacity:1}}50%{{opacity:.35}}53%{{opacity:1}}}}
.red{{fill:#ff3860;font-size:18px;font-weight:700}}
.cur{{fill:#00ff88;animation:bl 1s infinite steps(1)}}
@keyframes bl{{50%{{opacity:0}}}}
.scan{{fill:url(#sl);opacity:.35;pointer-events:none}}
</style>""")
o('<defs><pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000"/></pattern>')
o('<clipPath id="win"><rect x="10" y="10" width="840" height="340" rx="12"/></clipPath></defs>')

# window
o('<rect x="10" y="10" width="840" height="340" rx="12" fill="#0b0f14" stroke="#30363d"/>')
o('<g clip-path="url(#win)">')
# matrix rain
for i in range(52):
    x = 18 + i * 16.3
    n = random.randint(14, 26)
    dur = random.uniform(5, 12)
    delay = -random.uniform(0, dur)
    chars = "".join(f'<tspan x="{x:.1f}" dy="15">{escape(random.choice(GLYPHS))}</tspan>' for _ in range(n))
    o(f'<text class="rain c" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s">{chars}</text>')
# title bar
o('<rect x="10" y="10" width="840" height="34" fill="#161b22"/>')
for k, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")):
    o(f'<circle cx="{32 + k * 20}" cy="27" r="6" fill="{col}"/>')
o(f'<text x="430" y="32" text-anchor="middle" class="dim" style="font-size:13px">root@hellcat: ~ — ssh</text>')
o('</g>')


def typed(y, prompt, cmd, start, per=0.07):
    """prompt shown at start, cmd revealed char by char via a growing clip."""
    cid = f"t{y}"
    px = 30 + len(prompt) * CW
    dur = max(len(cmd) * per, 0.1)
    o(f'<clipPath id="{cid}"><rect x="{px}" y="{y - 20}" height="28" width="0">'
      f'<animate attributeName="width" from="0" to="{len(cmd) * CW + 4:.0f}" begin="{start}s" dur="{dur:.2f}s" '
      f'fill="freeze" calcMode="discrete" values="{";".join(f"{i * CW:.0f}" for i in range(len(cmd) + 1))}"/></rect></clipPath>')
    o(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{start - 0.3}s" fill="freeze"/>'
      f'<text x="30" y="{y}" class="p">{prompt}</text></g>')
    o(f'<text x="{px}" y="{y}" class="w" clip-path="url(#{cid})">{cmd}</text>')
    return start + dur


def appear(at, body):
    o(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{at}s" fill="freeze"/>{body}</g>')


P = "root@hellcat:~$ "
t = typed(76, P, "whoami", 0.8)
appear(t + 0.4, ''.join(
    f'<text x="30" y="148" class="title {c}">HELLCAT</text>' for c in ("g1", "g2", "g0")))
t = typed(192, P, "cat ./identity.txt", t + 1.3)
rows = [("name    :", 150), ("status  :", 220), ("location:", 120)]
for j, (label, bw) in enumerate(rows):
    y = 222 + j * 26
    lx = 30 + len(label) * CW + 12
    appear(t + 0.4 + j * 0.25,
           f'<text x="30" y="{y}" class="dim">{label}</text>'
           f'<rect class="bar" x="{lx:.0f}" y="{y - 15}" width="{bw}" height="18" style="animation-delay:{j * .7}s"/>')
appear(t + 1.6, '<text x="30" y="322" class="red">&gt; ACCESS LEVEL: INSUFFICIENT</text>'
       f'<rect class="cur" x="{30 + 28 * CW + 6:.0f}" y="307" width="10" height="18"/>')

o(f'<rect class="scan" x="10" y="10" width="840" height="340" rx="12"/>')
o('</svg>')

open(sys.argv[1], "w").write("\n".join(out))
