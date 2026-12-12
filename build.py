"""Assemble Punk Studio = Mix Punk + Master Punk in one page.
Each tool keeps its own code; ids of Master are prefixed m-, CSS of each is scoped
to its section, and a small bridge sends the mix to the master."""
import re

mix = open('src/mix.html', encoding='utf-8').read()
mas = open('src/master.html', encoding='utf-8').read()


def parts(doc):
    head_style = re.search(r'<head>.*?<style>(.*?)</style>', doc, re.S).group(1)
    body = re.search(r'<body>(.*)</body>', doc, re.S).group(1)
    i = body.index('<script>')
    return head_style, body[:i], body[i:]


def split_rules(css):
    """yield (prelude, block) at top level"""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        pre = css[i:j]
        d, k = 1, j + 1
        while d and k < n:
            if css[k] == '{':
                d += 1
            elif css[k] == '}':
                d -= 1
            k += 1
        out.append((pre.strip(), css[j + 1:k - 1]))
        i = k
    return out


def scope(css, sc):
    res = []
    for pre, blk in split_rules(re.sub(r'/\*.*?\*/', '', css, flags=re.S)):
        if pre.startswith('@media') or pre.startswith('@supports'):
            res.append(pre + '{' + scope(blk, sc) + '}')
            continue
        if pre.startswith('@'):
            res.append(pre + '{' + blk + '}')
            continue
        sels = []
        for s in pre.split(','):
            s = s.strip()
            if not s:
                continue
            if s.startswith(':root') or s == '*' or s.startswith('*,') or s.startswith('*::'):
                sels.append(s)
            elif s.startswith('body'):
                sels.append(sc + s[4:])
            elif s.startswith('h1') or s.startswith('h2') or s.startswith('h3'):
                sels.append(sc + ' ' + s)
            else:
                sels.append(sc + ' ' + s)
        res.append(','.join(sels) + '{' + blk + '}')
    return '\n'.join(res)


def scope_inline_styles(html, sc):
    return re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + scope(m.group(1), sc) + '</style>', html, flags=re.S)


mh, mbody, mscript = parts(mix)
ah, abody, ascript = parts(mas)

# ---- Master : prefix ids ----
abody = re.sub(r'(?<![\w-])(id|for)="', r'\1="m-', abody)
ascript = ascript.replace("const $=id=>document.getElementById(id);", "const $=id=>document.getElementById('m-'+id);", 1)
ascript = re.sub(r'(?<![\w-])(id|for)="', r'\1="m-', ascript)
# CSS id selectors inside master styles (#play, #export...)
MIDS = set(re.findall(r'\bid="m-([\w-]+)"', abody))
idsel = lambda css: re.sub(r'#([a-zA-Z][\w-]*)', lambda m: '#m-' + m.group(1) if m.group(1) in MIDS else m.group(0), css)
abody = re.sub(r'<style>(.*?)</style>', lambda m: '<style>' + idsel(m.group(1)) + '</style>', abody, flags=re.S)
# keyboard only when master tab is shown
ascript = ascript.replace("document.addEventListener('keydown',e=>{if(", "document.addEventListener('keydown',e=>{if(document.body.dataset.tab!=='master')return;if(", 1)
# cible pop punk 2000 : 11 morceaux d'origine + 10 morceaux fournis (New Found Glory, Simple Plan…) = 21
OLD_PP="{id:'pp2000',name:'Pop punk 99–05',desc:'Mesuré sur 11 morceaux (blink-182, Sum 41, Simple Plan) : graves pleins, aigus tenus, très fort.',t:[2.4, 4.1, 0.8, -0.0, -0.6, -0.8, -3.5, -7.1, -15.6],wd:[-11.1, -5.0, -3.4],lufs:-7.2,"
assert OLD_PP in ascript
ascript = ascript.replace(OLD_PP, "{id:'pp2000',name:'Pop punk 2000',desc:'Mesuré sur 21 morceaux (blink-182, Sum 41, Simple Plan, New Found Glory…).',t:[2.0, 3.6, 0.4, -0.4, -0.4, -0.1, -3.1, -7.1, -16.0],wd:[-11.1, -5.1, -3.3],lufs:-7.1,", 1)
# master adapté à ce qu'il reçoit : un mix déjà collé n'a pas besoin de la même dose
def AR(a, b):
    global ascript
    assert a in ascript, a[:60]
    ascript = ascript.replace(a, b, 1)
AR("$('drive').value=s.drive;$('punch').value=s.punch;$('sat').value=s.sat;$('width').value=s.width;",
   "$('drive').value=s.drive;$('punch').value=window.psFromMix?25:40;$('sat').value=window.psFromMix?8:15;$('width').value=110;$('intens').value=25;")
AR("$('file').onchange=e=>load(e.target.files[0]);", "$('file').onchange=e=>{window.psFromMix=false;applyStyle(style);load(e.target.files[0]).then(()=>{if(buf)$('auto').click()})};")
AR("document.addEventListener('drop',e=>{e.preventDefault();load(e.dataTransfer.files[0])});",
   "document.addEventListener('drop',e=>{e.preventDefault();if(document.body.dataset.tab!=='master')return;window.psFromMix=false;applyStyle(style);load(e.dataTransfer.files[0]).then(()=>{if(buf)$('auto').click()})});")
ascript = ascript.replace("\n}\n</script>", """
window.psMasterLoad=async f=>{window.psFromMix=true;applyStyle(style);await load(f);
 const st=$('expStatus');st.textContent='Mix reçu. Calage du volume…';
 try{$('auto').click()}catch(e){}};
window.psMasterPause=()=>{try{pause()}catch(e){}};
// ---- version simple : un seul son, pop punk 2000 ----
{const pp=STYLES.find(x=>x.id==='pp2000');style=pp;applyStyle(pp);
 const hide=el=>{if(el)el.style.display='none'};
 hide($('styles').closest('section'));hide($('diag').closest('section'));hide($('btnR'));
 ['intens','punch','sat','width'].forEach(id=>hide($(id).closest('.sl')));
 const eq=$('eq'),p=eq.previousElementSibling,h=p&&p.previousElementSibling;hide(eq);hide(p);if(h)h.textContent='Export';
 document.querySelectorAll('#masterS p.small').forEach(x=>{if(x.textContent.startsWith('Les 4 styles'))x.textContent='Cible : le son pop punk des années 2000, mesuré sur 21 morceaux (blink-182, Sum 41, Simple Plan, New Found Glory…). Volume calé automatiquement à chaque morceau.';if(x.textContent.startsWith('Tes réglages'))x.textContent='Grave et Brillance : petites retouches à l\u2019oreille. Le reste est réglé léger pour ne pas abîmer ton mix.'});
 const tp=document.querySelector('#masterS .top p');if(tp)tp.textContent='Son pop punk années 2000 (blink-182, Sum 41, New Found Glory…). Compare avant/après, exporte le WAV.';
 document.querySelectorAll('#masterS .small').forEach(x=>{if(x.textContent.startsWith('Raccourcis'))x.textContent='Raccourcis : Espace = lecture, B = original/master';if(x.textContent.startsWith('(mesuré'))x.textContent='(mesuré au calage)'});
 document.querySelectorAll('#masterS .legend span').forEach(x=>{if(x.textContent.includes('Cible du style'))x.lastChild.textContent='Cible pop punk 2000'});}
}
</script>""", 1)
assert 'psMasterLoad' in ascript

# ---- Mix : keyboard gating + bridge ----
mscript = mscript.replace("document.addEventListener('keydown',e=>{if(", "document.addEventListener('keydown',e=>{if(document.body.dataset.tab!=='mix')return;if(", 1)
mscript = mscript.replace("let rt;window.addEventListener('resize'", """window.psMixStop=()=>{if(playing)stop()};
$('toMaster').onclick=async()=>{if(!stems.length)return;const st=$('expSt'),bt=$('toMaster');bt.disabled=true;if(playing)stop();
 try{st.textContent='Calage…';await CAL;st.textContent='Calcul du mix pour le master…';await new Promise(r=>setTimeout(r,30));const{L,R,sr}=await renderMix();
  const f=new File([wav24([L,R],sr)],'Mix Punk - mix.wav',{type:'audio/wav'});st.textContent='Mix envoyé au master.';
  window.psGo&&window.psGo('master');window.psMasterLoad&&await window.psMasterLoad(f)}catch(e){st.textContent='Le calcul a échoué : '+(e&&e.message||e)}bt.disabled=false};
let rt;window.addEventListener('resize'""", 1)
assert 'toMaster' in mscript
mbody = mbody.replace('<button id="exp">Exporter le mix (WAV)</button>',
                      '<div style="display:flex;flex-wrap:wrap;gap:10px"><button id="toMaster" class="go">Envoyer au master →</button><button id="exp">Exporter le mix seul (WAV)</button></div>', 1)
assert 'toMaster' in mbody
mbody = mbody.replace("Crêtes calées à −6 dB : prêt à glisser dans <b>Master Punk</b>, ou à réimporter dans Bitwig comme maquette de référence.",
                      "« Envoyer au master » le passe directement à l'étape 2. Tu peux aussi l'exporter seul (crêtes à −6 dB) pour le réimporter dans Bitwig comme maquette.", 1)

# ---- styles ----
mix_head = scope(mh, '#mixS')
mas_head = scope(idsel(ah), '#masterS')
method = open('src/method.html', encoding='utf-8').read()
method = re.sub(r'<a href="#(f-[\w-]+)">', r'<a href="#finn" data-to="\1">', method)
mbody = scope_inline_styles(mbody, '#mixS')
abody = scope_inline_styles(abody, '#masterS')

title = 'Punk Studio'
meta = ("Studio de mixage et de mastering pop punk dans le navigateur, façon Jerry Finn : on dépose ses pistes brutes, "
        "l'outil les mixe (EQ, compression, réverbs, automatismes) avec une recette à recopier dans Bitwig, puis envoie le mix "
        "au mastering par style avec comparaison avant/après et export WAV. Deux étapes en onglets, blanc, violet et vert.")

page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{meta}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;800&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#121017);--ink:light-dark(#16131d,#eeeaf6);--mut:light-dark(#6b6578,#a59fb3);--pan:light-dark(#f6f4fb,#1c1924);--line:light-dark(#e5e0f0,#2f2a3b);--v:light-dark(#6d28d9,#a78bfa);--vs:light-dark(#ede7fb,#2a2140);--g:light-dark(#16a34a,#4ade80);--gs:light-dark(#e6f6ec,#163322);--r:light-dark(#c2410c,#fb923c)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
.ps-nav{{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
.ps-in{{max-width:1240px;margin:0 auto;padding:10px max(4vw,16px);display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px}}
.ps-in b{{font:800 20px Archivo,Inter,sans-serif}}.ps-in b span{{color:var(--v)}}
.ps-tabs{{display:flex;gap:6px;flex-wrap:wrap}}
.ps-tab{{font:600 15px Inter,sans-serif;min-height:44px;border-radius:999px;border:1px solid var(--line);background:var(--pan);color:var(--ink);padding:0 18px;cursor:pointer}}
.ps-tab[aria-selected=true]{{background:var(--v);border-color:var(--v);color:#fff}}
.ps-tab:focus-visible{{outline:3px solid var(--v);outline-offset:2px}}
.ps-hint{{font-size:13px;color:var(--mut)}}
body:not([data-tab=master]) #masterS,body:not([data-tab=mix]) #mixS,body:not([data-tab=finn]) #methodS{{display:none}}
#mixS .go{{background:var(--v);color:#fff;border:0;font-weight:600;font-size:17px;padding:0 22px}}
#mixS .go:disabled{{opacity:.5;cursor:wait}}
</style>
<style>
{mix_head}
</style>
<style>
{mas_head}
</style>
</head>
<body data-tab="mix">
<nav class="ps-nav"><div class="ps-in">
  <b>Punk <span>Studio</span></b>
  <div class="ps-tabs" role="tablist">
    <button class="ps-tab" role="tab" id="tabMix" aria-selected="true">1 · Mix</button>
    <button class="ps-tab" role="tab" id="tabMaster" aria-selected="false">2 · Master</button>
    <button class="ps-tab" role="tab" id="tabFinn" aria-selected="false">Méthode Finn</button>
  </div>
  <span class="ps-hint" id="psHint">Dépose tes pistes, règle le mix, puis « Envoyer au master ».</span>
</div></nav>
<div id="mixS">
{mbody}
</div>
<div id="masterS">
{abody}
</div>
<div id="methodS">
{method}
</div>
{mscript}
{ascript}
<script>
{{
const HINT={{mix:'Dépose tes pistes, règle le mix, puis « Envoyer au master ».',master:'Le mix arrive ici, le volume se cale tout seul. Compare, exporte. Tu peux revenir au mix à tout moment.',finn:'Ce que faisait Jerry Finn, instrument par instrument, avec tes plugins.'}};
function go(t){{if(!['mix','master','finn'].includes(t))t='mix';if(document.body.dataset.tab===t)return;
 if(t!=='mix'){{window.psMixStop&&window.psMixStop()}}if(t!=='master'){{window.psMasterPause&&window.psMasterPause()}}
 document.body.dataset.tab=t;document.getElementById('tabMix').setAttribute('aria-selected',t==='mix');document.getElementById('tabMaster').setAttribute('aria-selected',t==='master');document.getElementById('tabFinn').setAttribute('aria-selected',t==='finn');
 document.getElementById('psHint').textContent=HINT[t];if(location.hash!=='#'+t)history.replaceState(null,'','#'+t);
 window.dispatchEvent(new Event('resize'));window.scrollTo(0,0)}}
window.psGo=go;
document.getElementById('tabMix').onclick=()=>go('mix');document.getElementById('tabFinn').onclick=()=>go('finn');
document.querySelectorAll('#methodS [data-to]').forEach(a=>a.onclick=e=>{{e.preventDefault();const el=document.getElementById(a.dataset.to);if(el)el.scrollIntoView({{behavior:'smooth',block:'start'}})}});document.getElementById('tabMaster').onclick=()=>go('master');
document.querySelectorAll('[data-finn]').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();e.stopPropagation();go('finn');const id=a.dataset.finn;setTimeout(()=>{{const el=document.getElementById(id);if(el)el.scrollIntoView({{behavior:'smooth',block:'start'}})}},60)}}));
const h=location.hash.slice(1);if(h==='master'||h==='finn')go(h);
window.addEventListener('hashchange',()=>go(location.hash.slice(1)));
}}
</script>
</body>
</html>
"""
open('index.html', 'w', encoding='utf-8').write(page)
print('ok', len(page))
