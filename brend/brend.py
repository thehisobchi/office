# THE HISOBCHI Office — brendlash. Yig'ilgan "cool" papkasini (brauzer qismi) bizning nom, logotip, rang va shriftga o'tkazadi.
# Ishlatish:  python brend.py <cool papkasi yo'li>
# Litsenziya fayllari (LICENSE, NOTICE, CREDITS) o'zgartirilmaydi: ochiq kod asosi haqidagi yozuvlar qonun bo'yicha saqlanadi.
import os, re, sys, shutil, json

COOL = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
NOM = 'THOffice'
SAYT = 'https://thehisobchi.uz/'
hisob = {}

def rd(p):
    with open(p, encoding='utf-8', errors='surrogateescape') as f: return f.read()
def wr(p, s):
    with open(p, 'w', encoding='utf-8', errors='surrogateescape', newline='') as f: f.write(s)
def plus(k, n=1): hisob[k] = hisob.get(k, 0) + n

# ---------- 1. Rasmlar: logotiplar ----------
for f in sorted(os.listdir(os.path.join(HERE, 'rasm'))):
    shutil.copyfile(os.path.join(HERE, 'rasm', f), os.path.join(COOL, 'images', f)); plus('logotip')
shutil.copyfile(os.path.join(HERE, 'rasm', 'full-logo.svg'), os.path.join(COOL, 'welcome', 'welcome.svg'))
shutil.copyfile(os.path.join(HERE, 'Jost.ttf'), os.path.join(COOL, 'Jost.ttf'))

# ---------- 2. Ranglar ----------
# Belgilar (svg): ko'k oilasi -> sokin ko'k-kulrang (THDocs rangi oilasi), binafsha brend rangi -> zaytun
SVG_RANG = {
    '#1e8bcd': '#4f7d94', '#0063b1': '#3f6476', '#83beec': '#a9c6d3', '#83beef': '#a9c6d3', '#0369a3': '#3f6476',
    '#63bbee': '#8db4c6', '#78bbe3': '#8db4c6', '#a5d2ee': '#bfd5de', '#4ba3d8': '#5e8da5', '#1d99f3': '#4f7d94',
    '#0b87e7': '#696a30', '#0b6fe1': '#696a30', '#5c2983': '#696a30', '#2d0b47': '#3f401c',
    '#106802': '#55753a', '#a33e03': '#b98a2e', '#876900': '#7a4e6b',
}
# Uslublar (css): asosiy ko'k -> zaytun; hujjat turi ranglari -> yo'nalish ranglari
CSS_RANG = {
    '#0b87e7': '#696a30', '#0063b1': '#55562a', '#004b86': '#3f401c', '#83beec': '#c9caa0', '#e6f3fd': '#f1f1e0',
    '#005da0': '#55562a', '#0078d4': '#696a30', '#005a9c': '#55562a', '#0867af': '#55562a', '#1c5fa814': '#696a3014',
    '#007bff': '#696a30', '#0056b3': '#55562a', '#0078a8': '#55562a', '#1c94c4': '#696a30', '#38f': '#696a30',
    '#5c3dcc': '#696a30', '#4422bf': '#3f401c', '#5435c4': '#55562a', '#745dc6': '#8a8b45', '#6549cc': '#77783a', '#6d6dd3': '#8a8b45',
    '#0091f2': '#8a8b45', '#00679e': '#696a30', '#e5eff5': '#f1f1e0', '#00293f': '#2f3016', '#14232c': '#26271a', '#99d3f9': '#d9dab5',
    '#38257a': '#55562a', '#504999': '#696a30',
}
UCHLIK = {  # "r, g, b" ko'rinishidagi qiymatlar
    (11, 135, 231): (105, 106, 48), (0, 99, 177): (85, 86, 42), (0, 120, 212): (105, 106, 48), (92, 41, 131): (105, 106, 48),
    (176, 142, 202): (201, 202, 160),
    (3, 105, 163): (63, 100, 118), (16, 104, 2): (85, 117, 58), (163, 62, 3): (154, 113, 32), (135, 105, 0): (122, 78, 107),
    (91, 168, 224): (134, 172, 190), (106, 186, 106): (146, 178, 114), (217, 119, 63): (214, 170, 80), (216, 178, 58): (190, 140, 170),
}
def hexmap(t, m):
    n = 0
    def f(x):
        nonlocal n
        v = m.get(x.group(0).lower())
        if v is None: return x.group(0)
        n += 1; return v
    return re.sub(r'#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', f, t), n
def uchlik(t):
    n = 0
    def f(x):
        nonlocal n
        k = (int(x.group(1)), int(x.group(2)), int(x.group(3)))
        if k not in UCHLIK: return x.group(0)
        n += 1; return '%d, %d, %d' % UCHLIK[k]
    return re.sub(r'(?<![\d.])(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})(?![\d.]*\s*,\s*\d+\s*,)(?![\d])', f, t), n

BIZNIKI = set(os.listdir(os.path.join(HERE, 'rasm')))
for r, d, fs in os.walk(COOL):
    for f in fs:
        p = os.path.join(r, f)
        if f.endswith('.svg') and f not in BIZNIKI and os.path.basename(r) != 'welcome':
            t = rd(p); t2, n = hexmap(t, SVG_RANG); t2, n2 = uchlik(t2)
            if n + n2: wr(p, t2); plus('belgi rangi', 1)
        elif f.endswith('.css'):
            t = rd(p); t2, n = hexmap(t, CSS_RANG); t2, n2 = uchlik(t2)
            if n + n2: wr(p, t2); plus('uslub rangi', n + n2)

# ---------- 3. Uslub: shrift va bizning o'zgaruvchilar (branding.css oxiriga) ----------
USLUB = r'''

/* ===== THE HISOBCHI Office uslubi ===== */
@font-face { font-family: 'Jost'; src: url('Jost.ttf') format('truetype'); font-weight: 100 900; font-style: normal; font-display: block; }
:root {
  --cool-font: 'Jost', system-ui, -apple-system, 'Segoe UI', Roboto, Arial, sans-serif;
  --color-primary: #696a30; --color-primary-dark: #55562a; --color-primary-darker: #3f401c; --color-primary-lighter: #c9caa0;
  --color-primary-rgb: 105, 106, 48; --color-primary-text: #fff;
  --color-btn-primary-hover-bg: #f1f1e0; --color-overlay: #696a3014; --color-status-linked: #55562a;
  --color-main-background: #f7f6f0; --color-backstage-background: #f7f6f0; --color-backstage-background-dark: #efede2; --color-backstage-hover: #e8e6d8;
  --color-main-text: #2f3016; --color-text-dark: #2f3016;
  --co-text-accent: #55562a; --co-settings-btn-primary: #696a30; --co-settings-btn-light: #f1f1e0; --co-settings-btn-light-text: #2f3016;
}
[data-theme='dark'] {
  --color-primary: #a9aa62; --color-primary-dark: #8a8b45; --color-primary-darker: #77783a; --color-primary-lighter: #d9dab5;
  --color-primary-rgb: 169, 170, 98; --color-primary-text: #1b1c0c; --color-btn-primary-hover-bg: #2c2d18;
  --co-text-accent: #d9dab5; --co-primary-element: #a9aa62; --co-primary-element-light: #d9dab5; --co-settings-btn-primary: #a9aa62;
}
body, button, input, select, textarea, .ui-dialog, .jsdialog, .notebookbar, .backstage-view { font-family: var(--cool-font); }
body:not([data-doctype]) .backstage-view { --doc-type: 91, 74, 138; --doc-type-fill: 91, 74, 138; }   /* boshlang‘ich oyna — THOffice rangi (2026-12-21) */
.backstage-header-title { letter-spacing: 0.02em; }
.backstage-sidebar .backstage-sidebar-tabs { flex: 1 0 auto; margin-bottom: 14px; }
.backstage-sidebar .backstage-sidebar-link { flex: 0 0 auto; }
.backstage-sidebar .th-til { position: relative; flex: 0 0 auto; margin: 0 10px 10px 10px; }   /* til: bitta tugma, ochiladigan ro'yxat (2026-12-21) */
.backstage-sidebar .th-til select { appearance: none; -webkit-appearance: none; width: 100%; height: 36px; margin: 0; padding: 0 30px 0 34px; border: 1px solid rgba(var(--color-primary-rgb), 0.35) !important; border-radius: 9px; background: rgba(var(--color-primary-rgb), 0.10) !important; color: var(--color-main-text) !important; font: 500 13px/1 var(--cool-font); cursor: pointer; box-shadow: none !important; }
.backstage-sidebar .th-til select:hover { background: rgba(var(--color-primary-rgb), 0.18) !important; }
.backstage-sidebar .th-til select:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 1px; }
.backstage-sidebar .th-til svg { position: absolute; top: 10px; width: 16px; height: 16px; pointer-events: none; color: var(--color-main-text); opacity: .8; }
.backstage-sidebar .th-til svg.g { left: 11px; } .backstage-sidebar .th-til svg.o { right: 10px; width: 14px; height: 14px; top: 11px; }
.backstage-sidebar .th-til + .backstage-sidebar-link { margin-top: 0; }
.th-yangi { position: fixed; inset-inline-end: 18px; bottom: 18px; z-index: 100000; width: 320px; max-width: calc(100vw - 36px); box-sizing: border-box; padding: 16px 18px; border-radius: 14px; background: var(--color-main-background, #fff); color: var(--color-main-text); border: 1px solid rgba(var(--color-primary-rgb), 0.35); box-shadow: 0 10px 34px rgba(0, 0, 0, 0.18); font: 400 13.5px/1.45 var(--cool-font); }
.th-yangi b { display: block; font-weight: 600; font-size: 14.5px; }
.th-yangi p { margin: 6px 0 0 0; }
.th-yangi .th-yangi-t { display: flex; gap: 8px; margin-top: 14px; }
.th-yangi button { height: auto; margin: 0; padding: 9px 16px; border-radius: 8px; border: 1px solid rgba(var(--color-primary-rgb), 0.45) !important; background: transparent !important; color: var(--color-main-text) !important; font: 500 13px/1 var(--cool-font); cursor: pointer; box-shadow: none !important; }
.th-yangi button.asosiy { background: var(--color-primary) !important; border-color: var(--color-primary) !important; color: var(--color-primary-text) !important; }
.backstage-sidebar .th-til-izoh { margin: 0 12px 10px 12px; font: 400 12px/1.35 var(--cool-font); color: var(--color-main-text); opacity: .75; }
#modal-dialog-onboarding-tour .ui-dialog-title, #modal-dialog-onboarding-tour-next .ui-dialog-title { white-space: normal !important; overflow: visible !important; text-overflow: clip !important; }
'''
p = os.path.join(COOL, 'branding.css'); t = rd(p)
if 'THE HISOBCHI Office uslubi' not in t: wr(p, t + USLUB); plus('uslub bloki')

def tekisla(t):   # satr ichidagi "\"+yangi qator davomlarini birlashtirish (ma'nosi o'zgarmaydi)
    return re.sub(r'(?<!\\)((?:\\\\)*)\\\r?\n', r'\1', t)

# ---------- 3z. Tillar: o'zbekcha lug'at qo'shiladi, til dastur ichidan tanlanadi (o'zbekcha / ruscha) ----------
# Lug'at kalitlari asl inglizcha matn; shu sabab bu bo'lim nom almashtirishdan (4) OLDIN bajariladi.
p = os.path.join(COOL, 'bundle.js'); t = tekisla(rd(p))
if 'thTil' not in t:
    L = json.load(open(os.path.join(HERE, 'til', 'uz.json'), encoding='utf-8'))
    js = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    a = 'var onlylang=window.LANG,'
    if t.count(a) != 1: raise SystemExit('XATO: til tanlash joyi topilmadi')
    t = t.replace(a, 'window.thTil=function(){try{var v=localStorage.getItem("thTil");if(v==="ru"||v==="uz"||v==="kr"||v==="en")return v}catch(e){}return"uz"};var onlylang=(window.thTil()==="kr"?"uz":window.thTil()),')   # kr — o'zbekcha kirill, en — inglizça (asl tili; 2026-12-21)
    m = re.findall(r'onlylang==\s*"ar"\?\(', t)
    if len(m) != 1: raise SystemExit('XATO: lug\'atlar zanjiri topilmadi')
    KR = json.load(open(os.path.join(HERE, 'til', 'kr.json'), encoding='utf-8'))
    t = t.replace('var onlylang=(window.thTil()', open(os.path.join(HERE, 'til', 'tt.js'), encoding='utf-8').read() + 'var onlylang=(window.thTil()', 1)   # thTT(uz, ru): 4 tilda yozuv (THPDF, THForms, THLotin)
    t = t.replace(m[0], 'onlylang=="uz"?(window.thTil()==="kr"?(window.LOCALIZATIONS=' + js(KR['ui']) + ',window.LOCALIZATIONS_HELP=' + js(KR['help']) + '):(window.LOCALIZATIONS=' + js(L['ui']) + ',window.LOCALIZATIONS_HELP=' + js(L['help']) + ')):' + m[0])
    wr(p, t); plus("o'zbekcha lug'at", len(L['ui']) - 1)

# ---------- 4. Matnlar: nom va havolalar ----------
MATN = [
    ('Collabora Online Development Edition (unbranded)', NOM), ('Collabora Online Development Edition', NOM),
    ('Collabora Office Online', NOM), ('Collabora Online', NOM), ('Collabora Office', NOM),
    ('Collabora Productivity Limited', 'THE HISOBCHI'), ('Collabora Productivity', 'THE HISOBCHI'),
]
URLRE = re.compile(r'https?://(?:[\w-]+\.)*(?:collaboraoffice\.(?:org|com)|collaboraonline\.(?:org|com)|collaboraoffice\.github\.io|collabora\.com)(?:/[^\s"\'`<>\\)]*)?')
SAQLA = ('gerrit.collaboraoffice.com', 'sdk.collaboraonline.com')
def matn(t):
    n = 0
    for a, b in MATN:
        c = t.count(a)
        if c: t = t.replace(a, b); n += c
    t, c = re.subn('Collabora[ \u00a0](?:Online|Office)', NOM, t); n += c
    t, c = re.subn(r'https://github\.com/CollaboraOnline/online/issues', SAYT, t); n += c
    # bulut xizmatlari ro'yxati begona serverdan yuklanmaydi
    t, c = re.subn(r'https://col\.la/codacloudproviders', 'https://thehisobchi.invalid/', t); n += c
    def u(x):
        nonlocal n
        if any(s in x.group(0) for s in SAQLA): return x.group(0)
        n += 1; return SAYT
    return URLRE.sub(u, t), n
for r, d, fs in os.walk(COOL):
    if os.path.basename(r) in ('admin',): continue
    for f in fs:
        if not f.endswith(('.js', '.json', '.html')) or f in ('strict.tsbuildinfo', 'admin-bundle.js'): continue
        p = os.path.join(r, f); t = rd(p)
        if f.endswith('.js'): t0 = t; t = tekisla(t)
        t2, n = matn(t)
        if n: wr(p, t2); plus('matn', n)

# ---------- 4a. Mavjud fayl darhol tahrirlash rejimida ochiladi (asl holatda har fayl 'faqat ko'rish'da ochilardi) ----------
p = os.path.join(COOL, 'bundle.js'); t = rd(p)
t2, c = re.subn(r'coolParams\.get\("startreadonly"\)\s*===\s*"true"', 'coolParams.get("startreadonly")==="hech-qachon"', t)
if c != 1 and 'hech-qachon' not in t: raise SystemExit('XATO: startreadonly joyi topilmadi (%d)' % c)
if c: wr(p, t2); plus('tahrirlash rejimi', c)

# ---------- 5. branding.js: nom, sayt, tanishtiruv oynasini o'chirish ----------
BJS = '''/* THE HISOBCHI Office */
var brandProductName = 'THOffice';
var brandProductURL = 'https://thehisobchi.uz/';
var brandProductFAQURL = 'https://thehisobchi.uz/';
var brandWebsiteURL = 'https://thehisobchi.uz/';
(function () {
	// begona tanishtiruv slaydlari va "xush kelibsiz" oynasi ko'rsatilmaydi
	function ochir() { try { if (window.features) window.features.welcomeSlideshow = 0; window.enableWelcomeMessage = false; window.autoShowWelcome = false; } catch (e) {} }
	document.addEventListener('DOMContentLoaded', ochir); window.addEventListener('load', ochir);
	function logo() {
		var a = document.querySelector('#document-header > a');
		if (!a) { setTimeout(logo, 250); return; }
		a.setAttribute('data-cooltip', brandProductName);
	}
	function thT(uz, kr, ru, en) { var t = window.thTil ? window.thTil() : 'uz'; return t === 'ru' ? ru : t === 'en' ? en : t === 'kr' ? kr : uz; }   // 4 til (2026-12-21)
	function haqida() {
		var lk = document.getElementById('lokit-version');
		if (!lk || document.getElementById('lokit-extra')) { setTimeout(haqida, 500); return; }
		var div = document.createElement('div'); div.id = 'lokit-extra'; div.style.marginInlineEnd = 'auto';
		div.textContent = thT('O\u00e7iq kodli Collabora Online va LibreOffice texnologiyasi asosida', 'Очиқ кодли Collabora Online ва LibreOffice технологияси асосида', 'На основе открытых технологий Collabora Online и LibreOffice', 'Based on open-source Collabora Online and LibreOffice technology');
		lk.parentNode.parentNode.insertBefore(div, lk.parentNode);
		setTimeout(haqida, 500);
	}
	// til tanlash: O'zbekcha / Русский (Fayl sahifasining chap ustuni pastida)
	function til() {
		var sb = document.querySelector('.backstage-sidebar');
		if (sb && !sb.querySelector('.th-til')) {
			var joriy = window.thTil ? window.thTil() : 'uz';
			var d = document.createElement('div'); d.className = 'th-til';
			var sel = document.createElement('select'); sel.setAttribute('aria-label', thT('Til', '\u0422\u0438\u043b', '\u042f\u0437\u044b\u043a', 'Language'));
			[['uz', '\u00d6zbek\u00e7a'], ['kr', '\u040e\u0437\u0431\u0435\u043a\u0447\u0430'], ['ru', '\u0420\u0443\u0441\u0441\u043a\u0438\u0439'], ['en', 'English']].forEach(function (x) {
				var o = document.createElement('option'); o.value = x[0]; o.textContent = x[1]; o.lang = x[0] === 'kr' ? 'uz-Cyrl' : x[0]; if (x[0] === joriy) o.selected = true; sel.appendChild(o);
			});
			sel.addEventListener('click', function (e) { e.stopPropagation(); });
			sel.addEventListener('change', function () {
				var v = sel.value; if (v === joriy) return;
				try { localStorage.setItem('thTil', v); } catch (er) {}
				if (document.querySelector('.is-starter-mode')) { location.reload(); return; }
				var iz = sb.querySelector('.th-til-izoh');
				if (!iz) { iz = document.createElement('div'); iz.className = 'th-til-izoh'; iz.setAttribute('role', 'status'); d.parentNode.insertBefore(iz, d.nextSibling); }
				iz.textContent = v === 'ru' ? '\u042f\u0437\u044b\u043a \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u0441\u044f \u043f\u0440\u0438 \u0441\u043b\u0435\u0434\u0443\u044e\u0449\u0435\u043c \u043e\u0442\u043a\u0440\u044b\u0442\u0438\u0438 \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u044b.' : v === 'en' ? 'The language will change the next time the program opens.' : v === 'kr' ? '\u0422\u0438\u043b \u0434\u0430\u0441\u0442\u0443\u0440 \u043a\u0435\u0439\u0438\u043d\u0433\u0438 \u0441\u0430\u0444\u0430\u0440 \u043e\u0447\u0438\u043b\u0433\u0430\u043d\u0434\u0430 \u045e\u0437\u0433\u0430\u0440\u0430\u0434\u0438.' : 'Til dastur keyingi safar o\u00e7ilganda \u00f6zgaradi.';
			});
			d.innerHTML = '<svg class="g" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.8 3.9 5.8 3.9 9s-1.3 6.2-3.9 9M12 3C9.4 5.8 8.1 8.8 8.1 12s1.3 6.2 3.9 9"/></svg><svg class="o" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
			d.insertBefore(sel, d.firstChild);
			var hv = sb.querySelector('.backstage-sidebar-link');
			if (hv) sb.insertBefore(d, hv); else sb.appendChild(d);
		}
		setTimeout(til, 600);
	}
	// yangilanish: yangi versiya chiqqan bo'lsa, o'ng pastda kichik oyna ko'rsatiladi
	var TH_V = '@@THV@@';
	function katta(a, b) {
		var x = String(a).split('.'), y = String(b).split('.');
		for (var i = 0; i < 3; i++) { var p = parseInt(x[i] || '0', 10) || 0, q = parseInt(y[i] || '0', 10) || 0; if (p !== q) return p > q; }
		return false;
	}
	function thYangiOyna(v) {
		if (document.querySelector('.th-yangi')) return;
		var d = document.createElement('div'); d.className = 'th-yangi'; d.setAttribute('role', 'status');
		var h = document.createElement('b'); h.textContent = thT('Yangi versiya çiqdi: ', 'Янги версия чиқди: ', 'Вышла новая версия: ', 'A new version is out: ') + v;
		var m = document.createElement('p'); m.textContent = thT('Yangilaşdan oldin oçiq hujjatlaringizni saqlang.', 'Янгилашдан олдин очиқ ҳужжатларингизни сақланг.', 'Перед обновлением сохраните открытые документы.', 'Save your open documents before updating.');
		var q = document.createElement('div'); q.className = 'th-yangi-t';
		var b1 = document.createElement('button'); b1.type = 'button'; b1.className = 'asosiy'; b1.textContent = thT('Yangilaş', 'Янгилаш', 'Обновить', 'Update');
		var b2 = document.createElement('button'); b2.type = 'button'; b2.textContent = thT('Keyinroq', 'Кейинроқ', 'Позже', 'Later');
		b1.addEventListener('click', function () {
			try { window.postMobileMessage('THYANGILA'); } catch (e) {}
			m.textContent = thT('Yuklanmoqda… Bir neça daqiqadan söng örnatuvçi özi oçiladi, dastur qayta işga tuşadi.', 'Юкланмоқда… Бир неча дақиқадан сўнг ўрнатувчи ўзи очилади, дастур қайта ишга тушади.', 'Загружается… Через несколько минут установщик откроется сам, программа перезапустится.', 'Downloading… In a few minutes the installer will open by itself and the program will restart.');
			q.parentNode.removeChild(q);
		});
		b2.addEventListener('click', function () {
			try { localStorage.setItem('thYangiKeyin', v + '|' + Date.now()); } catch (e) {}
			d.parentNode.removeChild(d);
		});
		q.appendChild(b1); q.appendChild(b2); d.appendChild(h); d.appendChild(m); d.appendChild(q); document.body.appendChild(d);
	}
	function thYangi() {
		if (!katta(TH_V, '0.0.0') || !window.fetch) return;
		try {
			var k = (localStorage.getItem('thYangiKeyin') || '').split('|');
			if (k.length === 2 && Date.now() - parseInt(k[1], 10) < 20 * 3600 * 1000) return;   // "Keyinroq" bosilgan: bir sutkacha qayta so'ralmaydi
		} catch (e) {}
		fetch('https://api.github.com/repos/thehisobchi/office/releases/latest', { cache: 'no-store' })
			.then(function (r) { return r.ok ? r.json() : null; })
			.then(function (j) {
				if (!j || !j.tag_name) return;
				var v = String(j.tag_name).replace('v', '');
				if (katta(v, TH_V)) thYangiOyna(v);
			}).catch(function () {});
	}
	// "Dastur haqida": o'z versiyamiz ko'rsatiladi (ichki texnik belgi yashiriladi), litsenziya havolasi tanlangan tilda
	function haqida2() {
		var v = document.getElementById('coolwsd-version');
		if (v && !v.getAttribute('data-th')) {
			v.setAttribute('data-th', '1');
			var birinchi = true;
			for (var i = 0; i < v.childNodes.length; i++) {
				var n = v.childNodes[i];
				if (n.nodeType === 3) { if (birinchi) { if (katta(TH_V, '0.0.0')) n.data = TH_V; birinchi = false; } else n.data = ''; }
				else if (n.style) n.style.display = 'none';
			}
		}
		var l = document.querySelector('#license-information a');
		if (l && !l.getAttribute('data-th')) {
			l.setAttribute('data-th', '1');
			l.textContent = thT('Litsenziya ma\u02bclumoti', 'Лицензия маълумоти', 'Сведения о лицензии', 'Licence information');
		}
		setTimeout(haqida2, 400);
	}
	window.addEventListener('load', function () { logo(); haqida(); haqida2(); til(); setTimeout(thYangi, 4000); });
})();
'''
# ---------- 5-0. Tarjima to'ldirgich (2026-12-26): yadro tili dasturda tanlangan tilga ergashadi; asboblar paneli tugmalari va boshqa
# inglizcha qolgan yozuvlar o'zbekcha (lotin, kirill) va ruscha; matnni tekislash tugmalari to'liq nom bilan. Bu blok ilgari faqat bitta
# kompyuterda qo'lda qo'yilgan edi va 20.12 dagi yig'ishda tushib qoldi (Paste, Bold, Justified... inglizcha chiqdi) — endi manbada turadi.
_told = open(os.path.join(HERE, 'til', 'toldirgich.js'), encoding='utf-8').read()
_bj = "(function () {\n\t// begona tanishtiruv"
if BJS.count(_bj) != 1 or "kr: 'uz-Cyrl-UZ'" not in _told or 'URLSearchParams.prototype.get' not in _told or '"~Paste"' not in _told: raise SystemExit("XATO: tarjima to'ldirgich qo'yilmadi")
BJS = BJS.replace(_bj, _told + _bj, 1); plus("tarjima to'ldirgich")
TH_VER = ('1.0.' + os.environ['GITHUB_RUN_NUMBER']) if os.environ.get('GITHUB_RUN_NUMBER', '').isdigit() else '0.0.0'
BJS = BJS.replace('@@THV@@', TH_VER)
# ---------- 5a. THLotin: kirill <-> lotin tugmalari («Ko'rib chiqish» bo'limi) ----------
sys.path.insert(0, HERE); import thlotin_brend
_tjs, _tcss, _tn = thlotin_brend.qoy(COOL)
BJS += _tjs
p = os.path.join(COOL, 'branding.css'); t = rd(p)
if 'th-lotin-q' not in t: wr(p, t + _tcss)
for _k, _v in _tn.items(): plus('THLotin ' + _k, _v)
# ---------- 5a2. THForms: rasmiy hujjat shablonlari va to'ldirish oynasi (THDocs «Qo'shish» bo'limi) ----------
import thforms_brend
_fjs, _fcss, _fn = thforms_brend.qoy(COOL)
BJS += _fjs
p = os.path.join(COOL, 'branding.css'); t = rd(p)
if 'th-forms-q' not in t: wr(p, t + _fcss)
for _k, _v in _fn.items(): plus('THForms ' + _k, _v)
# ---------- 5a3. THPDF: PDF bilan ishlash oynasi («Fayl» yon panelida; «--thpdf» bilan o'zi ochiladi) ----------
import thpdf_brend
_pjs, _pcss, _pn = thpdf_brend.qoy(COOL)
BJS += _pjs
p = os.path.join(COOL, 'branding.css'); t = rd(p)
if 'th-pdf-q' not in t: wr(p, t + _pcss)
for _k, _v in _pn.items(): plus('THPDF ' + _k, _v)
wr(os.path.join(COOL, 'branding.js'), BJS); plus('branding.js'); plus('versiya ' + TH_VER)

# ---------- 5b. O'zbek imlo lug'ati (lotin, yangi alifbo, kirill) va o'zbek tili standart til ----------
_ild = os.path.join(HERE, 'imlo')
_rel = os.path.dirname(os.path.abspath(COOL))
_dd = os.path.join(_rel, 'share', 'dictionaries'); _rg = os.path.join(_rel, 'share', 'registry')
if os.path.isdir(_dd) and os.path.isdir(_rg):
    shutil.copytree(os.path.join(_ild, 'dict-uz'), os.path.join(_dd, 'dict-uz'), dirs_exist_ok=True)
    shutil.copy(os.path.join(_ild, 'uzbek.xcd'), os.path.join(_rg, 'uzbek.xcd'))
    plus("o'zbek imlo lug'ati")
else:
    print("OGOHLANTIRISH: share/dictionaries topilmadi, imlo lug'ati qo'shilmadi")

# ---------- 5c. Yadro tili (2026-12-26): o'zbekcha va ruscha yadro tarjimalari (.mo), registr va «o'rnatilgan til» belgisi ----------
# Bularsiz holat qatori («Page 1 of 1»), uslub nomlari («Body Text») va muloqot oynalari inglizcha chiqadi.
_yd = os.path.join(HERE, 'yadro'); _res = os.path.join(_rel, 'program', 'resource'); _rr = os.path.join(_rel, 'share', 'registry')
if os.path.isdir(os.path.join(_rel, 'program')) and os.path.isdir(_rr):
    _LP = '<?xml version="1.0"?>\n<oor:data xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:oor="http://openoffice.org/2001/registry"><dependency file="main"/><oor:component-data oor:name="Setup" oor:package="org.openoffice"><node oor:name="Office"><node oor:name="InstalledLocales"><node oor:name="%s" oor:op="replace"><prop oor:name="Origin"><value>OpenOffice.org</value></prop></node></node></node></oor:component-data></oor:data>\n'
    for _l in ('uz', 'ru'):
        _mo = sorted(f for f in os.listdir(os.path.join(_yd, _l)) if f.endswith('.mo'))
        if len(_mo) < 30: raise SystemExit("XATO: yadro tarjimalari to'liq emas: " + _l)
        _d = os.path.join(_res, _l, 'LC_MESSAGES'); os.makedirs(_d, exist_ok=True)
        for f in _mo: shutil.copy(os.path.join(_yd, _l, f), os.path.join(_d, f))
        os.makedirs(os.path.join(_rr, 'res'), exist_ok=True)
        shutil.copy(os.path.join(_yd, 'registry_%s.xcd' % _l), os.path.join(_rr, 'res', 'registry_%s.xcd' % _l))
        wr(os.path.join(_rr, 'Langpack-%s.xcd' % _l), _LP % _l)
        plus('yadro tili ' + _l, len(_mo))
    # Kirillcha yadro (27.12.2026): lotincha tarjimadan o'girilgan nusxa (build/core_kirill.py); til belgisi uz-Cyrl-UZ, papkasi uz@cyrillic.
    # Sinovda tasdiqlangan: kirillcha rejimda holat qatori, uslublar va muloqot oynalari kirillcha, lotincha rejim o'z holicha qoladi.
    _mk = sorted(f for f in os.listdir(os.path.join(_yd, 'kr')) if f.endswith('.mo'))
    if len(_mk) < 30: raise SystemExit("XATO: kirillcha yadro tarjimalari to'liq emas")
    _dk = os.path.join(_res, 'uz@cyrillic', 'LC_MESSAGES'); os.makedirs(_dk, exist_ok=True)
    for f in _mk: shutil.copy(os.path.join(_yd, 'kr', f), os.path.join(_dk, f))
    wr(os.path.join(_rr, 'Langpack-uz-Cyrl-UZ.xcd'), _LP % 'uz-Cyrl-UZ')
    plus('yadro tili kirill', len(_mk))
else:
    raise SystemExit("XATO: program yoki share/registry topilmadi — yadro tili qo'shilmadi")

# ---------- 5d. Varaqlar qatori (26.12.2026): boshlang'ich sahifa varag'ining nomi dasturda tanlangan tilda ----------
# Dastur bu nomni Windows tilida yuboradi (ruscha Windows'da «Старт»), dastur tili esa boshqa bo'lishi mumkin.
_ts = os.path.join(COOL, 'qtapp-tabstrip.js')
if os.path.isfile(_ts):
    _t = rd(_ts)
    _a1 = "title.textContent = t.title || untitledText;"
    if 'thBosh' not in _t and _t.count(_a1) == 1:
        _fn = ("\tfunction thBosh(t) {\n\t\tif (!t || t.docType !== 'starter') return t ? t.title : '';\n\t\tvar l = '';\n"
               "\t\ttry { l = localStorage.getItem('thTil') || ''; } catch (e) {}\n"
               "\t\treturn { uz: 'Boş sahifa', kr: 'Бош саҳифа', ru: 'Главная', en: 'Home' }[l] || t.title;\n\t}\n")
        _a0 = "\tlet bridge = null;\n"
        if _t.count(_a0) == 1:
            _t = _t.replace(_a0, _fn + _a0, 1).replace(_a1, "title.textContent = thBosh(t) || untitledText;", 1)
            wr(_ts, _t); plus('varaqlar qatori')
        else: print("OGOHLANTIRISH: varaqlar qatori qo'yilmadi (manba o'zgargan)")
    elif 'thBosh' not in _t: print("OGOHLANTIRISH: varaqlar qatori qo'yilmadi (manba o'zgargan)")

# ---------- 6. Hisobot ----------
qoldi = {}
for r, d, fs in os.walk(COOL):
    for f in fs:
        if f.endswith(('.js', '.css', '.html', '.json', '.svg')) and f != 'strict.tsbuildinfo':
            c = len(re.findall(r'collabora(?!tiv|tor|te\b|ting|tion)', rd(os.path.join(r, f)), re.I))
            if c: qoldi[os.path.relpath(os.path.join(r, f), COOL)] = c
print(json.dumps({'bajarildi': hisob, 'collabora_sozi_qolgan_fayllar': dict(sorted(qoldi.items(), key=lambda x: -x[1])[:25])}, ensure_ascii=False, indent=1))
