#!/usr/bin/env python3
"""Generate Clippy Companion store assets (icon, cover, screenshots, GIF).

Composes the *real* panel screenshot (orca-ide plugin shot) into branded
marketing canvases at the exact sizes Orca's directory requires:
  icon        512x512   (PNG, <=256 KB)
  cover       1600x1000 (PNG, <=1024 KB)
  screenshots 1280x800  (PNG, <=1536 KB each)
Run from the plugin root:  python3 docs/marketing/build-assets.py
Requires: chromium (headless screenshots), ImageMagick (GIF stitch).
"""
import base64, html, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) \
    if "docs/marketing" in os.path.abspath(__file__) else os.getcwd()
WORK = os.path.expanduser("~/clippy-work")  # snap chromium cannot read /tmp
os.makedirs(WORK, exist_ok=True)

panel_html = open(os.path.join(ROOT, "panel/index.html")).read()
# Extract Clippy's inline SVG (original art drawn in code, reused verbatim).
clippy_svg = re.search(r'<svg class="clip-svg".*?</svg>', panel_html, re.S).group(0)

def shot_png(path):
    """Ensure a real panel shot exists; take one (dark/current theme) if not."""
    if os.path.exists(path):
        return path
    subprocess.run(["orca-ide", "plugin", "shot", "local.clippy-companion",
                    "--width", "440", "--out", path], check=True,
                   capture_output=True, text=True)
    return path

def b64(path):
    return "data:image/png;base64," + base64.b64encode(open(path, "rb").read()).decode()

def render(html_str, out, w, h):
    src = os.path.join(WORK, "page.html")
    open(src, "w").write(html_str)
    subprocess.run(["chromium", "--headless", "--no-sandbox", "--disable-gpu",
                    "--hide-scrollbars", f"--window-size={w},{h}",
                    "--force-device-scale-factor=1",
                    f"--screenshot={out}", "file://" + src],
                   check=True, capture_output=True, text=True)
    print(out, os.path.getsize(out))

DARK = "#14161a"; FG = "#e6e8eb"; MUTED = "#9aa0a8"; BLUE = "#4da3ff"
YEL = "#fffef7"; INK = "#1b1d21"; BORDER = "#33363d"
def _fontface(family, reg, bold):
    if not (os.path.exists(reg) and os.path.exists(bold)):
        return ""
    r = base64.b64encode(open(reg, "rb").read()).decode()
    b = base64.b64encode(open(bold, "rb").read()).decode()
    return (f"@font-face{{font-family:'{family}';src:url(data:font/ttf;base64,{r})}}"
            f"@font-face{{font-family:'{family}';font-weight:700;src:url(data:font/ttf;base64,{b})}}")

# Sandboxed chromium may not see host fonts — embed them so renders are faithful.
FONT = (_fontface("BrandSans", "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
                  "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf")
        + _fontface("BrandMono", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"))
CSS = (f"{FONT}*{{margin:0;box-sizing:border-box}}"
       f"body{{overflow:hidden;background:{DARK};color:{FG};"
       f"font-family:'BrandSans','DejaVu Sans',system-ui,sans-serif}}")

def crop_bottom(src, h):
    out = src.replace(".png", f"-crop{h}.png")
    subprocess.run(["convert", src, "-gravity", "South", "-crop", f"x{h}+0",
                    "+repage", out], check=True, capture_output=True, text=True)
    return out

panel_shot = b64(shot_png(os.path.join(WORK, "panel-dark.png")))

# ---------- panel variant for screenshot 2 (real panel code, a different line) ----------
variant = panel_html.replace(
    "It looks like you're using Orca! Fun fact: everything runs best on Windows. Even things that do not run on Windows. Especially those.",
    "sudo? In this economy? Windows lets you be admin from minute one.")
variant = variant.replace("var persuaded = 0", "var persuaded = 42")
variant = variant.replace("|| '0'", "|| '42'")  # localStorage default when empty
open(os.path.join(WORK, "panel-variant.html"), "w").write(variant)
subprocess.run(["chromium", "--headless", "--no-sandbox", "--disable-gpu",
                "--hide-scrollbars", "--window-size=480,640",
                f"--screenshot={WORK}/panel2.png",
                "file://" + os.path.join(WORK, "panel-variant.html")],
               check=True, capture_output=True, text=True)
panel2 = b64(crop_bottom(os.path.join(WORK, "panel2.png"), 280))
panel_crop = b64(crop_bottom(shot_png(os.path.join(WORK, "panel-dark.png")), 320))

ASSETS = os.path.join(ROOT, "assets"); os.makedirs(ASSETS, exist_ok=True)

# ---------- icon 512x512 ----------
render(f"""<!doctype html><meta charset="utf-8"><style>{CSS}
body{{width:512px;height:512px;display:flex;align-items:center;justify-content:center;
background:radial-gradient(420px 420px at 30% 20%,#232833,{DARK} 70%)}}
.card{{width:512px;height:512px;border:3px solid {BORDER};border-radius:96px;
display:flex;align-items:center;justify-content:center}}
svg{{width:340px;height:auto;filter:drop-shadow(0 14px 18px rgba(0,0,0,.45))}}
.eyelid{{display:none!important}} /* static icon: pupils open, no mid-blink capture */
</style><div class="card">{clippy_svg}</div>""",
       f"{ASSETS}/icon.png", 512, 512)

# ---------- cover 1600x1000 ----------
render(f"""<!doctype html><meta charset="utf-8"><style>{CSS}
body{{width:1600px;height:1000px;background:radial-gradient(900px 700px at 85% 15%,#1d2735,{DARK} 65%)}}
.wrap{{display:flex;height:100%}}
.left{{width:830px;padding:96px 40px 80px 96px;display:flex;flex-direction:column}}
.eyebrow{{color:{BLUE};font-weight:700;font-size:22px;letter-spacing:.1em;margin-bottom:34px;white-space:nowrap}}
h1{{font-size:96px;line-height:1.06;font-weight:800}}
h1 .hl{{background:{YEL};color:{INK};padding:2px 18px;border-radius:14px;border:3px solid #2b2f36;
display:inline-block;transform:rotate(-1.2deg)}}
.sub{{color:{MUTED};font-size:36px;line-height:1.4;margin-top:36px;max-width:640px}}
.pills{{margin-top:auto;display:flex;gap:14px;flex-wrap:wrap}}
.pill{{border:2px solid {BORDER};background:{'#1f2228'};border-radius:999px;
padding:13px 24px;font-size:24px;font-weight:600}}
.right{{flex:1;display:flex;align-items:center;justify-content:center}}
.shotwrap{{width:500px;height:auto;border:2px solid {BORDER};border-radius:28px;overflow:hidden;
background:{DARK};box-shadow:0 30px 80px rgba(0,0,0,.5)}}
.shotwrap img{{display:block;width:100%;height:auto}}
</style><div class="wrap"><div class="left">
<div class="eyebrow">ORCA PLUGIN &nbsp;·&nbsp; 100% USELESS &nbsp;·&nbsp; 0% TELEMETRY</div>
<h1>It looks like<br>you're <span class="hl">coding…</span></h1>
<div class="sub">Clippy moved into Orca's sidebar. He blinked, he bounced,
and he brought <b style="color:{FG}">52 arguments</b> for why Windows &amp; Azure fix everything.</div>
<div class="pills"><span class="pill">52 unrequested opinions</span>
<span class="pill">Eyes follow your cursor</span><span class="pill">Times persuaded: 26… and counting</span></div>
</div><div class="right"><div class="shotwrap"><img src="{panel_crop}"></div></div></div>""",
       f"{ASSETS}/cover.png", 1600, 1000)

# ---------- screenshot 1: in context (real panel shot in a sidebar) 1280x800 ----------
code_lines = "".join(
    f'<div class="ln"><span class="no">{i+1}</span><span class="kw">{kw}</span> {tx}</div>'
    for i, (kw, tx) in enumerate([
        ("import", "clippy from 'helper.exe'"), ("", ""),
        ("const", "plan = ['ship', 'scale', 'Azure']"),
        ("for", "(const item of plan) deploy(item)"), ("", ""),
        ("// TODO:", "ask the paperclip before merging"), ("", ""),
        ("return", "productivity // minus some"), ("", ""),
        ("console.log", "('it looks like you're shipping…')"),
    ]))
render(f"""<!doctype html><meta charset="utf-8"><style>{CSS}
body{{width:1280px;height:800px;background:#101216}}
.top{{height:44px;border-bottom:1px solid {BORDER};display:flex;align-items:center;gap:9px;padding:0 18px}}
.dot{{width:13px;height:13px;border-radius:50%}}
.main{{display:flex;height:756px}}
.editor{{flex:1;padding:34px 40px;font-family:'BrandMono','DejaVu Sans Mono',monospace;font-size:19px;line-height:2}}
.ln{{color:#c9d1d9;white-space:nowrap}}.no{{color:#484f58;display:inline-block;width:40px}}
.kw{{color:#ff7b72}}.side{{width:372px;border-left:1px solid {BORDER};position:relative;background:{DARK}}}
.side img{{width:100%;height:100%;object-fit:cover;object-position:bottom}}
.chip{{position:absolute;left:36px;bottom:30px;background:{YEL};color:{INK};border:2px solid #2b2f36;
border-radius:12px;padding:14px 20px;font-size:21px;font-weight:700;max-width:560px;line-height:1.35;
box-shadow:0 10px 30px rgba(0,0,0,.45)}}
.tag{{position:absolute;top:14px;right:14px;background:{BLUE};color:#0b0d10;font-weight:700;
font-size:15px;padding:6px 12px;border-radius:999px}}
</style><div class="top"><span class="dot" style="background:#ff5f57"></span>
<span class="dot" style="background:#febc2e"></span><span class="dot" style="background:#28c840"></span>
<span style="color:{MUTED};font-size:16px;margin-left:10px">your-project — Orca</span></div>
<div class="main"><div class="editor">{code_lines}</div>
<div class="side"><img src="{panel_shot}"><span class="tag">LIVE PANEL</span></div></div>
<div class="chip">Lives in the right sidebar.<br>Volume: unmuteable. Mercy: none.</div>""",
       f"{ASSETS}/screenshot-sidebar.png", 1280, 800)

# ---------- screenshot 2: the pitch close-up 1280x800 ----------
def li(t):
    return f'<div class="li"><span class="tick">✓</span><span>{t}</span></div>'
render(f"""<!doctype html><meta charset="utf-8"><style>{CSS}
body{{width:1280px;height:800px;background:radial-gradient(800px 600px at 15% 20%,#1d2735,{DARK} 65%)}}
.wrap{{display:flex;height:100%;padding:64px 80px;gap:72px;align-items:center}}
.shot{{width:490px;height:auto;border:2px solid {BORDER};border-radius:24px;overflow:hidden;
background:{DARK};box-shadow:0 24px 70px rgba(0,0,0,.5);flex:none}}
.shot img{{display:block;width:100%;height:auto}}
h2{{font-size:58px;line-height:1.12;font-weight:800;margin-bottom:14px}}
.sub{{color:{MUTED};font-size:26px;margin-bottom:38px}}
.li{{display:flex;gap:16px;font-size:27px;line-height:1.4;margin-bottom:26px;align-items:flex-start}}
.tick{{color:{BLUE};font-weight:800}}
</style><div class="wrap"><div class="shot"><img src="{panel2}"></div><div>
<h2>Useless.<br>On purpose.</h2>
<div class="sub">Another argument every ~30 seconds — or whenever you press the button.</div>
{li("<b>52 phrases</b> — Windows, Azure, reboots, shark mindset, and the complete guide to C-level in a startup.")}
{li("<b>Judgmental pupils</b> follow your cursor around the panel. He is watching you code.")}
{li("<b>“Convince me”</b> feeds a <i>Times persuaded</i> counter that survives restarts.")}
{li("<b>Zero telemetry, zero network.</b> Sandboxed panel. Respects reduced-motion — even Clippy has limits.")}
</div></div>""",
       f"{ASSETS}/screenshot-closeup.png", 1280, 800)

# ---------- animated GIF (deterministic frame variants of the real panel) ----------
import math
PH = [
  "It looks like you're using Orca! Fun fact: everything runs best on Windows. Especially things that do not run on Windows.",
  'Fun fact: every problem is a Windows problem if you reboot hard enough.',
  'sudo? In this economy? Windows lets you be admin from minute one.']
GREETING = ("It looks like you're using Orca! Fun fact: everything runs best on Windows. "
            "Even things that do not run on Windows. Especially those.")
frames = []
for i in range(21):
    bounce = -abs(math.sin(i / 20 * math.pi * 4)) * 20
    wig = math.sin(i / 20 * math.pi * 4) * 4
    pupil = f"translate({math.sin(i/20*math.pi*2)*3:.1f}px,{math.cos(i/20*math.pi*2)*2:.1f}px)"
    frame = panel_html.replace(GREETING, PH[i // 7 % 3])
    frame = frame.replace("var persuaded = 0", f"var persuaded = {26 + i // 7}")
    frame = frame.replace("|| '0'", f"|| '{26 + i // 7}'")
    frame = frame.replace('<g class="pupil" id="pupilL">', f'<g class="pupil" id="pupilL" style="transform:{pupil}">')
    frame = frame.replace('<g class="pupil" id="pupilR">', f'<g class="pupil" id="pupilR" style="transform:{pupil}">')
    frame = frame.replace("</head>", f"<style>.clip-inner{{animation:none!important;"
                                  f"transform:translateY({bounce:.1f}px) rotate({wig:.1f}deg)}}</style></head>")
    src = os.path.join(WORK, f"demo-{i:02d}.html")
    open(src, "w").write(frame)
    out = f"{WORK}/frame_{i:02d}.png"; frames.append(out)
    subprocess.run(["chromium", "--headless", "--no-sandbox", "--disable-gpu",
                    "--hide-scrollbars", "--window-size=480,390",
                    f"--screenshot={out}", "file://" + src],
                   check=True, capture_output=True, text=True)
gif = os.path.join(ROOT, "docs/assets/clippy.gif")
subprocess.run(["convert", "-delay", "9", "-loop", "0", *frames,
                "-resize", "420x", "-layers", "Optimize", gif],
               check=True, capture_output=True, text=True)
print(gif, os.path.getsize(gif))
print("done")
