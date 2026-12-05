import os, sys

META = r"C:\msys64\tmp\videos_meta.txt"
OUT = r"F:\Public_Folder\100_Videos_Artistique_C\videos\index.html"

# Try alt locations for /tmp file
candidates = [META, r"F:\tmp\videos_meta.txt", "/tmp/videos_meta.txt"]
src = None
for c in candidates:
    if os.path.exists(c):
        src = c; break

if not src:
    # Regenerate from folder
    import subprocess
    folder = r"F:\Public_Folder\100_Videos_Artistique_C\videos"
    lines = []
    for f in sorted(os.listdir(folder)):
        if not f.lower().endswith(".mp4"): continue
        p = os.path.join(folder, f)
        size = os.path.getsize(p)
        try:
            r = subprocess.run(
                ["ffprobe","-v","error","-select_streams","v:0",
                 "-show_entries","stream=width,height,duration","-of","csv=p=0", p],
                capture_output=True, text=True, timeout=15)
            dim = r.stdout.strip()
        except Exception:
            dim = ""
        lines.append(f"{f}|{size}|{dim}")
    src = None
    entries = lines
else:
    with open(src, "r", encoding="utf-8") as fh:
        entries = [l.strip() for l in fh if l.strip()]

def human_size(n):
    for u in ["o","Ko","Mo","Go"]:
        if n < 1024: return f"{n:.1f} {u}".replace(".0 "," ")
        n /= 1024
    return f"{n:.1f} To"

def human_dur(s):
    try: s = float(s)
    except: return ""
    m = int(s // 60); sec = int(s % 60)
    return f"{m:02d}:{sec:02d}"

# Natural sort: video1, video2, ... video100
import re
def keyf(line):
    name = line.split("|",1)[0]
    nums = re.findall(r"\d+", name)
    return (int(nums[0]) if nums else 0, name)
entries.sort(key=keyf)

cards = []
for e in entries:
    parts = e.split("|")
    name = parts[0]
    size = int(parts[1]) if len(parts)>1 and parts[1].isdigit() else 0
    dim = parts[2] if len(parts)>2 else ""
    w=h=dur=""
    if dim:
        bits = dim.split(",")
        if len(bits) >= 2: w, h = bits[0], bits[1]
        if len(bits) >= 3: dur = bits[2]
    dim_txt = f"{w}×{h}" if w and h else ""
    dur_txt = human_dur(dur) if dur else ""
    sz_txt = human_size(size) if size else ""
    meta_line = " · ".join(x for x in [dim_txt, sz_txt, dur_txt] if x)
    base = name.rsplit('.',1)[0]
    cards.append(f'''    <figure class="carte" data-src="{name}" data-titre="{name}" tabindex="0">
      <img src="thumbs/{base}.jpg" alt="{name}" loading="lazy">
      <figcaption>
        <strong>{name}</strong>
        <span>{meta_line}</span>
      </figcaption>
    </figure>''')

cards_html = "\n".join(cards)

HTML = f'''<!DOCTYPE html>
<html lang="fr" data-theme="clair" data-police="calligraphique">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Galerie vidéo — Atelier</title>

<link rel="canonical" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.png" type="image/png">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.ico" type="image/x-icon">
<link rel="stylesheet" type="text/css" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/style.css">
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/script.js"></script>
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/menu.js" defer></script>
<link rel="stylesheet" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/basedusite.css">

<style>
:root{{
  --sable:#e8d8b0; --brun:#5b3a1e; --brun-2:#3b2415;
  --ocre:#b8860b; --ocre-2:#d4a017;
  --ivoire:#f4ead5; --ivoire-2:#fff7e2; --bord:#a8895b;
  --ombre:0 6px 18px rgba(59,36,21,.18);
}}
html[data-theme="clair"]{{ --bg:var(--ivoire); --bg2:var(--sable); --fg:var(--brun-2); --accent:var(--ocre); --carte:var(--ivoire-2); }}
html[data-theme="sombre"]{{ --bg:#241710; --bg2:#3b2415; --fg:var(--ivoire); --accent:var(--ocre-2); --carte:#3b2415; }}
html[data-police="calligraphique"]{{ --font:"Lucida Handwriting","Brush Script MT","Apple Chancery",cursive; }}
html[data-police="serif"]{{ --font:Georgia,serif; }}
html[data-police="sans"]{{ --font:Verdana,sans-serif; }}
html[data-police="mono"]{{ --font:"Courier New",monospace; }}
html[data-police="elegant"]{{ --font:Palatino,serif; }}

*{{box-sizing:border-box}}
body{{
  margin:0; padding:0; font-family:var(--font);
  background:var(--bg); color:var(--fg);
  background-image:
    repeating-linear-gradient(-45deg, transparent 0 60px, rgba(168,137,91,.05) 60px 61px),
    radial-gradient(circle at 80% 10%, rgba(184,134,11,.10) 0 12%, transparent 13%);
  min-height:100vh; transition:background .4s, color .4s;
}}

.social-menu{{ display:flex; justify-content:center; padding:.5rem; background:var(--bg2); border-bottom:1px solid var(--bord); }}
.social-menu ul{{ list-style:none; display:flex; gap:1.2rem; margin:0; padding:0; flex-wrap:wrap; justify-content:center; }}
.social-menu a{{ color:var(--fg); text-decoration:none; font-weight:bold; padding:.2rem .6rem; border-radius:.4rem; }}
.social-menu a:hover{{ background:var(--accent); color:var(--ivoire); }}
header{{ display:flex; justify-content:center; padding:.4rem; background:var(--carte); border-bottom:2px solid var(--bord); }}

.barre-outils{{
  display:flex; justify-content:center; align-items:center; gap:.6rem;
  padding:.6rem; flex-wrap:nowrap;
  background:linear-gradient(90deg, var(--sable), var(--ivoire-2), var(--sable));
  border-bottom:1px solid var(--bord);
  position:sticky; top:0; z-index:50;
}}
.barre-outils button, .barre-outils select{{
  font-family:var(--font); font-size:1rem; padding:.4rem .9rem;
  border:1px solid var(--bord); background:var(--carte); color:var(--fg);
  border-radius:.5rem; cursor:pointer; transition:transform .2s, box-shadow .2s;
}}
.barre-outils button:hover, .barre-outils select:hover{{ transform:translateY(-2px); box-shadow:var(--ombre); }}
.btn-musique{{
  background:linear-gradient(90deg,#e74c3c,#f39c12,#f1c40f,#2ecc71,#3498db,#9b59b6) !important;
  color:#fff !important; font-weight:bold; border:2px solid var(--brun-2) !important;
  text-shadow:0 1px 2px rgba(0,0,0,.5);
}}

.presentation{{
  max-width:1000px; margin:1.2rem auto; padding:1rem 1.4rem;
  background:var(--carte); border-left:6px solid var(--accent); border-radius:.5rem;
  box-shadow:var(--ombre);
}}
.presentation h1{{ margin:.2rem 0; color:var(--accent); }}
.presentation p{{ margin:.4rem 0 0; line-height:1.5; }}

.grille{{
  display:grid; grid-template-columns:repeat(auto-fill,minmax(240px,1fr)); gap:1.2rem;
  padding:1rem; max-width:1400px; margin:0 auto;
}}
.carte{{
  margin:0; background:var(--carte); border:1px solid var(--bord); border-radius:.6rem;
  overflow:hidden; box-shadow:var(--ombre); cursor:pointer;
  transition:transform .3s, box-shadow .3s;
  display:flex; flex-direction:column;
}}
.carte:hover, .carte:focus{{ transform:translateY(-4px) scale(1.02); box-shadow:0 10px 22px rgba(59,36,21,.28); outline:2px solid var(--accent); }}
.carte img{{ width:100%; aspect-ratio:16/10; object-fit:cover; background:#000; display:block; }}
.carte figcaption{{ padding:.6rem .8rem; display:flex; flex-direction:column; gap:.3rem; background:var(--carte); }}
.carte figcaption strong{{
  word-break:break-all;
  font-family:Georgia,"Times New Roman",serif;
  font-weight:700; font-size:.95rem;
  color:var(--fg);
}}
.carte figcaption span{{
  font-family:"Courier New",monospace;
  font-size:.78rem;
  color:var(--fg); opacity:.85;
  letter-spacing:.02em;
}}

/* Lightbox */
.lb{{
  position:fixed; inset:0; background:rgba(20,12,6,.92); z-index:100;
  display:none; align-items:center; justify-content:center; padding:2rem;
  animation:fade .25s ease;
}}
.lb.actif{{ display:flex; }}
@keyframes fade{{ from{{opacity:0}} to{{opacity:1}} }}
.lb video{{ max-width:90vw; max-height:80vh; background:#000; border:3px solid var(--accent); border-radius:.4rem; }}
.lb-fermer{{
  position:absolute; top:1rem; right:1rem; background:var(--accent); color:#fff;
  border:none; padding:.6rem .9rem; border-radius:50%; font-size:1.4rem;
  cursor:pointer; font-weight:bold;
}}
.lb-titre{{ position:absolute; bottom:1rem; left:50%; transform:translateX(-50%); color:#fff; background:rgba(0,0,0,.5); padding:.4rem .9rem; border-radius:.4rem; }}

footer{{ text-align:center; padding:1rem; background:var(--bg2); border-top:1px solid var(--bord); margin-top:2rem; }}
footer a{{ color:var(--accent); }}
</style>
</head>
<body>

<nav class="social-menu">
  <ul>
    <li><a href="https://fr.pinterest.com/pascal509/mes-tableaux-tous-genre/" target="_blank">Pinterest</a></li>
    <li><a href="https://www.flickr.com/photos/delfossepascal" target="_blank">Flickr</a></li>
    <li><a href="https://www.tumblr.com/lestoilesdepascal" target="_blank">Tumblr</a></li>
    <li><a href="https://x.com/PascalDelfossee" target="_blank">X</a></li>
    <li><a href="https://www.youtube.com/c/DelfossePascal" target="_blank">YouTube</a></li>
  </ul>
</nav>
<header></header>

<div class="barre-outils" role="toolbar" aria-label="Outils du site">
  <button class="btn-musique" id="btn-musique" type="button">♪ Musique</button>
  <select id="sel-police" aria-label="Choix de la police">
    <option value="calligraphique">Calligraphique</option>
    <option value="serif">Sérif</option>
    <option value="sans">Sans-sérif</option>
    <option value="mono">Monospace</option>
    <option value="elegant">Élégante</option>
  </select>
  <button id="btn-accueil" type="button" onclick="location.href='../index.html'">Accueil</button>
  <button id="btn-theme" type="button">Mode sombre</button>
</div>

<section class="presentation">
  <h1>Galerie vidéo</h1>
  <p>Cent séquences animées issues du carnet d'atelier. Cliquez sur une vignette pour l'agrandir, appuyez sur Échap pour fermer. Chaque fiche indique le nom du fichier, ses dimensions, son poids et sa durée.</p>
</section>

<main class="grille" id="grille">
{cards_html}
</main>

<div class="lb" id="lb" aria-hidden="true" role="dialog" aria-modal="true">
  <button class="lb-fermer" id="lb-fermer" aria-label="Fermer">✕</button>
  <video id="lb-video" controls preload="metadata"></video>
  <div class="lb-titre" id="lb-titre"></div>
</div>

<footer>
  <p><a href="../index.html">← Retour à l'accueil</a> — Galerie vidéo locale</p>
</footer>

<script>
(function(){{
  const root = document.documentElement;

  const themeBtn = document.getElementById('btn-theme');
  const themeSave = localStorage.getItem('theme');
  if(themeSave) root.setAttribute('data-theme', themeSave);
  function majTheme(){{
    themeBtn.textContent = root.getAttribute('data-theme') === 'clair' ? 'Mode sombre' : 'Mode clair';
  }}
  majTheme();
  themeBtn.addEventListener('click', ()=>{{
    const nxt = root.getAttribute('data-theme') === 'clair' ? 'sombre' : 'clair';
    root.setAttribute('data-theme', nxt);
    localStorage.setItem('theme', nxt);
    majTheme();
  }});

  const sel = document.getElementById('sel-police');
  const polSave = localStorage.getItem('police');
  if(polSave){{ root.setAttribute('data-police', polSave); sel.value = polSave; }}
  sel.addEventListener('change', ()=>{{
    root.setAttribute('data-police', sel.value);
    localStorage.setItem('police', sel.value);
  }});

  document.getElementById('btn-musique').addEventListener('click', ()=>{{
    const existant = window.open('', 'lecteurMusique');
    if(existant && !existant.closed && existant.location.href !== 'about:blank'){{
      existant.focus(); return;
    }}
    window.open('../lecteur.html', 'lecteurMusique', 'popup,width=560,height=720,resizable=yes,scrollbars=yes');
  }});

  // Lightbox
  const lb = document.getElementById('lb');
  const lbv = document.getElementById('lb-video');
  const lbt = document.getElementById('lb-titre');
  const lbf = document.getElementById('lb-fermer');

  function ouvrir(src, titre){{
    lbv.src = src;
    lbt.textContent = titre;
    lb.classList.add('actif');
    lb.setAttribute('aria-hidden','false');
    lbv.play().catch(()=>{{}});
  }}
  function fermer(){{
    lb.classList.remove('actif');
    lb.setAttribute('aria-hidden','true');
    lbv.pause();
    lbv.removeAttribute('src');
    lbv.load();
  }}
  document.querySelectorAll('.carte').forEach(c=>{{
    c.addEventListener('click', ()=>ouvrir(c.dataset.src, c.dataset.titre));
    c.addEventListener('keydown', e=>{{
      if(e.key === 'Enter' || e.key === ' '){{ e.preventDefault(); ouvrir(c.dataset.src, c.dataset.titre); }}
    }});
  }});
  lbf.addEventListener('click', fermer);
  lb.addEventListener('click', e=>{{ if(e.target === lb) fermer(); }});
  document.addEventListener('keydown', e=>{{ if(e.key === 'Escape' && lb.classList.contains('actif')) fermer(); }});
}})();
</script>
</body>
</html>
'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(HTML)
print(f"Written: {OUT}")
print(f"Cards: {len(cards)}")
