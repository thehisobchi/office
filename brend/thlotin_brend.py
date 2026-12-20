# THE HISOBCHI Office — THLotin: kirill <-> lotin o'girish tugmalari («Ko'rib chiqish» bo'limi).
# Ishlatish (brend.py ichidan): import thlotin_brend; thlotin_brend.qoy(COOL)
# O'girish Office'ning o'z «Topish va almashtirish» buyrug'i (regex, hammasini almashtirish) orqali bajariladi —
# makros va qo'shimcha ruxsat kerak emas. Qoidalar qoidalar.json da (sinovdan o'tgan tartibda).
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))

def _rd(p): return open(p, encoding='utf-8').read()
def _wr(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)
def _tekisla(t): return re.sub(r'(?<!\\)((?:\\\\)*)\\\r?\n', r'\1', t)

RU = 'window.thTil&&window.thTil()==="ru"'
GURUH = ('{type:"overflowgroup",id:"th-lotin",name:"THLotin",accessibility:{focusBack:!0,combination:"TL",de:null},children:['
         '{id:"th-lotin-lotin",type:"bigtoolitem",text:(window.thTT?window.thTT("Lotinga","В латиницу"):(' + RU + '?"В латиницу":"Lotinga")),command:".uno:THLotinLotin",accessibility:{focusBack:!0,combination:"TL",de:null}},'
         '{id:"th-lotin-kirill",type:"bigtoolitem",text:(window.thTT?window.thTT("Kirillga","В кириллицу"):(' + RU + '?"В кириллицу":"Kirillga")),command:".uno:THLotinKirill",accessibility:{focusBack:!0,combination:"TK",de:null}}]},'
         '{type:"separator",id:"th-lotin-break",orientation:"vertical"},')

def _ikon(a, b, rang, urg):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none">'
            '<text x="1.5" y="12.5" font-family="Segoe UI,Arial,sans-serif" font-size="10.5" font-weight="600" fill="%s" opacity=".75">%s</text>'
            '<path d="M9.5 15.5h6.5m0 0-2.2-2.2m2.2 2.2-2.2 2.2" stroke="%s" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
            '<text x="13.2" y="22.5" font-family="Segoe UI,Arial,sans-serif" font-size="10.5" font-weight="700" fill="%s">%s</text></svg>') % (rang, a, rang, urg, b)

JS = r'''
/* THLotin — kirill <-> lotin (THE HISOBCHI Office) */
(function () {
	function ru() { return window.thTil && window.thTil() === 'ru'; }
	var Q = @@QOIDALAR@@;
	var asl = null;   // asl sendUnoCommand
	function xabar(m, n) {
		var d = document.createElement('div'); d.className = 'th-yangi th-lotin-x'; d.setAttribute('role', 'status');
		var b = document.createElement('b'); b.textContent = m; d.appendChild(b);
		if (n > 0) {   // butun o'girishni bitta tugma bilan bekor qilish
			var q = document.createElement('div'); q.className = 'th-yangi-t';
			var u = document.createElement('button'); u.type = 'button'; u.textContent = (window.thTT ? window.thTT('Bekor qiliş', 'Отменить') : (ru() ? 'Отменить' : 'Bekor qiliş'));
			u.addEventListener('click', function () {
				var k = 0, m = window.app && app.map; (function bir() { if (k++ >= n || !m) return; (asl || m.sendUnoCommand).call(m, '.uno:Undo'); setTimeout(bir, 150); })();   // asboblar panelidagi «Bekor qilish» yo'li
				if (d.parentNode) d.parentNode.removeChild(d);
			});
			q.appendChild(u); d.appendChild(q);
		}
		document.body.appendChild(d);
		setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, n > 0 ? 30000 : 4000);   // 12 soniya kamlik qildi: foydalanuvchi natijani ko'rib ulgurmay tugma yo'qolardi
	}
	function yubor(izla, alm) {
		app.socket.sendMessage('uno .uno:ExecuteSearch ' + JSON.stringify({
			'SearchItem.SearchString': { type: 'string', value: izla }, 'SearchItem.ReplaceString': { type: 'string', value: alm },
			'SearchItem.Command': { type: 'long', value: 3 }, 'SearchItem.AlgorithmType': { type: 'short', value: 1 },
			'SearchItem.AlgorithmType2': { type: 'short', value: 2 }, 'SearchItem.TransliterateFlags': { type: 'long', value: 0 },
			'SearchItem.AllTables': { type: 'boolean', value: true }
		}));
	}
	var BELGI = 'THLotinOxiri';   // hech qachon topilmaydigan so'rov: uning javobi eng oxirida keladi
	// hujjatning «bekor qilish» ro'yxati uzunligi (Office'dan so'raladi; javob kelmasa -1)
	function undoSoni(cb) {
		var dl = app.map._docLayer, a = dl._onCommandValuesMsg, tug = false;
		function bitir(n) { if (tug) return; tug = true; dl._onCommandValuesMsg = a; cb(n); }
		dl._onCommandValuesMsg = function (m) {
			var s = String(m), k = s.indexOf('{');
			if (k >= 0 && s.indexOf('actions') >= 0) {
				try { var j = JSON.parse(s.slice(k)); if (j && Array.isArray(j.actions) && (!j.commandName || j.commandName === '.uno:Undo')) { bitir(j.actions.length); return; } } catch (e) {}
			}
			return a ? a.apply(this, arguments) : undefined;
		};
		app.socket.sendMessage('commandvalues command=.uno:Undo');
		setTimeout(function () { bitir(-1); }, 3000);
	}
	function ishla(kalit, tugadi) {
		var map = window.app && app.map, dl = map && map._docLayer; if (!map || !app.socket || !dl) return;
		undoSoni(function (n0) {
			var qoidalar = Q[kalit], tamom = false;
			var aF = map.fire, aN = dl._onSearchNotFoundMsg;
			function yakun(aniq) {
				if (tamom) return; tamom = true;
				map.fire = aF; dl._onSearchNotFoundMsg = aN;
				// «Bekor qilish» tugmasi o'girishdan oldingi va keyingi «bekor qilish» ro'yxati farqicha qadam qaytaradi.
				// Ro'yxat to'lib qolsa (100 qadam) yoki javob kelmasa — tugma chiqmaydi (foydalanuvchining oldingi ishiga tegmaslik uchun).
				undoSoni(function (n1) { xabar(tugadi, (aniq && n0 >= 0 && n1 > n0 && n1 < 100) ? n1 - n0 : 0); });
			}
			map.fire = function (t) { if (t === 'search') return this; return aF.apply(this, arguments); };
			dl._onSearchNotFoundMsg = function (m) {
				if (String(m).indexOf(BELGI) >= 0) { setTimeout(function () { yakun(true); }, 300); return; }
			};
			qoidalar.forEach(function (r) { for (var i = 0, k = r[0].length > 1 ? 4 : 1; i < k; i++) yubor(r[0], r[1]); });   // Office «Hammasini almashtirish» bir paragrafda ba'zi mosliklarni o'tkazib yuboradi (07.12.2026: [BOSHLANISH] → [БОСҲЛАНИСҲ]); qoidalar idempotent, takror zarar qilmaydi
			yubor(BELGI, '');
			setTimeout(function () { yakun(false); }, 15000);   // zaxira: javob kelmasa, bekor qilish tugmasisiz yakunlanadi
		});
	}
	function tanlov() {
		if (document.querySelector('.th-lotin-t')) return;
		var R = ru();
		var o = document.createElement('div'); o.className = 'th-lotin-t'; o.setAttribute('role', 'dialog');
		var q = document.createElement('div'); q.className = 'th-lotin-q';
		var h = document.createElement('b'); h.textContent = R ? 'Перевести текст в латиницу' : 'Matnni lotinga ögiriş';
		var p = document.createElement('p'); p.textContent = R ? 'Выберите алфавит:' : 'Alifboni tanlang:';
		q.appendChild(h); q.appendChild(p);
		var oxirgi = 'rasmiy'; try { oxirgi = localStorage.getItem('thLotinAlifbo') || 'rasmiy'; } catch (e) {}
		[['rasmiy', R ? 'Официальный: o‘, g‘, sh, ch' : 'Rasmiy: o‘, g‘, sh, ch', 'kl'], ['yangi', R ? 'Новый: ö, ğ, ş, ç' : 'Yangi: ö, ğ, ş, ç', 'kl_yangi']].forEach(function (x) {
			var b = document.createElement('button'); b.type = 'button'; b.textContent = x[1];
			if (x[0] === oxirgi) b.className = 'asosiy';
			b.addEventListener('click', function () {
				try { localStorage.setItem('thLotinAlifbo', x[0]); } catch (e) {}
				o.parentNode.removeChild(o);
				ishla(x[2], R ? 'Текст переведён в латиницу.' : 'Matn lotinga ögirildi.');
			});
			q.appendChild(b);
		});
		var y = document.createElement('button'); y.type = 'button'; y.className = 'yop'; y.textContent = R ? 'Отмена' : 'Bekor qiliş';
		y.addEventListener('click', function () { o.parentNode.removeChild(o); });
		q.appendChild(y); o.appendChild(q);
		o.addEventListener('click', function (e) { if (e.target === o) o.parentNode.removeChild(o); });
		document.body.appendChild(o);
	}
	function ula() {
		var map = window.app && app.map;
		if (!map || typeof map.sendUnoCommand !== 'function') { setTimeout(ula, 500); return; }
		if (map.thLotin) return; map.thLotin = 1;
		asl = map.sendUnoCommand;
		map.sendUnoCommand = function (c) {
			if (c === '.uno:THLotinLotin') { tanlov(); return; }
			if (c === '.uno:THLotinKirill') { ishla('lk', (window.thTT ? window.thTT('Matn kirillga ögirildi.', 'Текст переведён в кириллицу.') : (ru() ? 'Текст переведён в кириллицу.' : 'Matn kirillga ögirildi.'))); return; }
			return asl.apply(this, arguments);
		};
	}
	window.addEventListener('load', ula);
})();
'''

CSS = '''
.th-lotin-t { position: fixed; inset: 0; z-index: 100001; background: rgba(0,0,0,.28); display: flex; align-items: center; justify-content: center; }
.th-lotin-q { width: 320px; max-width: calc(100vw - 32px); box-sizing: border-box; padding: 18px; border-radius: 14px; background: var(--color-main-background, #fff); color: var(--color-main-text); box-shadow: 0 10px 34px rgba(0,0,0,.22); font: 400 13.5px/1.45 var(--cool-font); display: flex; flex-direction: column; gap: 8px; }
.th-lotin-q b { font-weight: 600; font-size: 15px; }
.th-lotin-q p { margin: 0 0 4px; opacity: .75; }
.th-lotin-q button { height: auto; margin: 0; padding: 10px 14px; border-radius: 9px; border: 1px solid rgba(var(--color-primary-rgb), .45) !important; background: transparent !important; color: var(--color-main-text) !important; font: 500 13.5px/1.2 var(--cool-font); cursor: pointer; text-align: start; box-shadow: none !important; }
.th-lotin-q button.asosiy { background: rgba(var(--color-primary-rgb), .14) !important; }
.th-lotin-q button.yop { border: 0 !important; text-align: center; opacity: .7; }
.th-lotin-x { font-weight: 500; }
'''

def qoy(COOL, qoidalar_json=None):
    natija = {}
    # 1) «Ko'rib chiqish» bo'limiga THLotin guruhi (matn, jadval, taqdimot)
    p = os.path.join(COOL, 'bundle.js'); t = _tekisla(_rd(p))
    if 'th-lotin-lotin' not in t:
        t, n = re.subn(r'(getReviewTab:function\(\)\{var i=(?:this\._map\.wopi\.HideChangeTrackingControls,\s*e=)?\[)', lambda m: m.group(1) + GURUH, t)
        if n != 3: raise SystemExit('XATO: THLotin uchun «Ko\'rib chiqish» bo\'limi topilmadi (%d)' % n)
        _wr(p, t); natija['bolim'] = n
    # 2) belgilar (yorug' va qorong'i mavzu)
    for papka, rang, urg in (('images', '#3b3b3b', '#696A30'), (os.path.join('images', 'dark'), '#e6e6e6', '#c9cb8a')):
        d = os.path.join(COOL, papka)
        if os.path.isdir(d):
            _wr(os.path.join(d, 'lc_thlotinlotin.svg'), _ikon('Я', 'A', rang, urg))
            _wr(os.path.join(d, 'lc_thlotinkirill.svg'), _ikon('A', 'Я', rang, urg))
            natija['belgi:' + papka] = 2
    # 3) ishlash kodi va ko'rinish
    Q = _rd(qoidalar_json or os.path.join(HERE, 'qoidalar.json')); json.loads(Q)
    js = JS.replace('@@QOIDALAR@@', Q.replace('\u2028', '\\u2028').replace('\u2029', '\\u2029'))
    return js, CSS, natija

def skript_qoy(SHARE):
    # Office ichidagi skript: share/Scripts/python/thlotin.py
    d = os.path.join(SHARE, 'Scripts', 'python'); os.makedirs(d, exist_ok=True)
    _wr(os.path.join(d, 'thlotin.py'), _rd(os.path.join(HERE, 'thlotin_skript.py')))
    return 1
