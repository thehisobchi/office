# THE HISOBCHI Office — THForms: rasmiy hujjat shablonlari va ularni bitta oynada to'ldirish (THDocs, «Qo'shish» bo'limi).
# Ishlatish (brend.py ichidan): import thforms_brend; js, css, natija = thforms_brend.qoy(COOL)
# To'ldirish Office'ning o'z «Topish va almashtirish» buyrug'i orqali (oddiy matn, hammasini almashtirish) bajariladi.
import os, re, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
PAPKA = os.path.join(HERE, 'thforms')

def _rd(p): return open(p, encoding='utf-8').read()
def _wr(p, s): open(p, 'w', encoding='utf-8', newline='\n').write(s)
def _tekisla(t): return re.sub(r'(?<!\\)((?:\\\\)*)\\\r?\n', r'\1', t)

SHABLONLAR = [   # (fayl nomi, galereyadagi nomi)
    ('01-Ishga-qabul-qilish-buyrugi', 'Ishga qabul qilish buyrug‘i'),
    ('02-Ishdan-boshatish-buyrugi', 'Ishdan bo‘shatish buyrug‘i'),
    ('03-Tatil-berish-buyrugi', 'Ta’til berish buyrug‘i'),
    ('04-Ishonchnoma', 'Ishonchnoma'),
    ('05-Hisobdan-chiqarish-dalolatnomasi', 'TMB hisobdan chiqarish dalolatnomasi'),
    ('06-Tasischilar-qarori', 'Ta’sischilar qarori'),
]

# [joy, maslahat (namuna), guruh]  guruh: k = korxona (eslab qolinadi), h = hujjat, b = boshqa
MAYDONLAR = [
    ['[KORXONA NOMI]', '«NAMUNA» MChJ', 'k'], ['[KORXONA STIR]', '123456789', 'k'], ['[KORXONA MANZILI]', 'Toshkent sh., Yunusobod t., ...', 'k'],
    ['[SHAHAR]', 'Toshkent sh.', 'k'], ['[RAHBAR LAVOZIMI]', 'Direktor', 'k'], ['[RAHBAR F.I.SH.]', 'D.I.Ibroximov', 'k'],
    ['[SANA]', '07.12.2026', 'h'], ['[HUJJAT RAQAMI]', '15-K', 'h'],
    ['[XODIM F.I.SH.]', 'A.B.Karimov', 'b'], ['[XODIM JSHSHIR]', '14 xonali raqam', 'b'], ['[XODIM LAVOZIMI]', 'buxgalter', 'b'], ['[BO‘LIM]', 'Moliya bo‘limi', 'b'],
    ['[ARIZA SANASI]', '05.12.2026', 'b'], ['[SHARTNOMA SANASI]', '06.12.2026', 'b'], ['[SHARTNOMA RAQAMI]', '12', 'b'],
    ['[SHARTNOMA TURI]', 'muddatsiz mehnat shartnomasi asosida', 'b'], ['[OYLIK MAOSH]', '5 000 000', 'b'], ['[SINOV MUDDATI]', '3 oylik', 'b'],
    ['[BOSHLANISH SANASI]', '09.12.2026', 'b'], ['[TUGASH SANASI]', '29.12.2026', 'b'], ['[MODDA RAQAMI]', 'Mehnat kodeksidagi modda', 'b'],
    ['[BO‘SHATISH ASOSI]', 'xodimning o‘z xohishiga ko‘ra yozgan arizasi', 'b'], ['[ASOS HUJJATI]', 'xodimning arizasi', 'b'],
    ['[TA’TIL KUNLARI]', '21', 'b'], ['[ISH YILI DAVRI]', '01.01.2026 — 31.12.2026', 'b'], ['[TA’TIL TURI]', 'yillik asosiy mehnat ta’tili', 'b'],
    ['[ISHONCHLI SHAXS F.I.SH.]', 'S.A.Rahimov', 'b'], ['[PASPORT MA’LUMOTLARI]', 'AD1234567, 01.02.2020 y. berilgan', 'b'],
    ['[ISHONCHLI SHAXS JSHSHIR]', '14 xonali raqam', 'b'], ['[VAKOLATLAR]', 'soliq organlarida korxona manfaatlarini ifodalash', 'b'],
    ['[AMAL QILISH MUDDATI]', '31.12.2026', 'b'], ['[BUYRUQ SANASI]', '01.12.2026', 'b'], ['[BUYRUQ RAQAMI]', '10', 'b'],
    ['[KOMISSIYA RAISI]', 'R.T.Aliyev', 'b'], ['[KOMISSIYA A’ZOLARI]', 'N.S.Yusupova, O.K.Tursunov', 'b'], ['[MODDIY JAVOBGAR SHAXS]', 'M.M.Sobirov', 'b'],
    ['[HISOBDAN CHIQARISH SABABI]', 'yaroqlilik muddati o‘tganligi', 'b'], ['[JAMI SUMMA]', '1 250 000', 'b'], ['[JAMI SUMMA SO‘Z BILAN]', 'bir million ikki yuz ellik ming', 'b'],
    ['[TA’SISCHILAR VA ULUSHLARI]', 'A.A.Aliyev — 60%, B.B.Botirov — 40%', 'b'], ['[KVORUM]', '100', 'b'],
    ['[YIG‘ILISH RAISI]', 'A.A.Aliyev', 'b'], ['[YIG‘ILISH KOTIBI]', 'B.B.Botirov', 'b'], ['[KUN TARTIBI MASALASI]', 'Korxona direktorini tayinlash', 'b'],
    ['[YOQLAB]', '2', 'b'], ['[QARSHI]', '0', 'b'], ['[BETARAF]', '0', 'b'], ['[QAROR MAZMUNI]', 'D.I.Ibroximov korxona direktori etib tayinlansin', 'b'],
    ['[MAS’UL SHAXS]', 'D.I.Ibroximov', 'b'],
]

RU = 'window.thTil&&window.thTil()==="ru"'
GURUH = ('{type:"overflowgroup",id:"th-forms",name:"THForms",accessibility:{focusBack:!0,combination:"TF",de:null},children:['
         '{id:"th-forms-toldir",type:"bigtoolitem",text:(window.thTT?window.thTT("Hujjatni töldiriş","Заполнить документ"):(' + RU + '?"Заполнить документ":"Hujjatni töldiriş")),command:".uno:THFormsToldir",accessibility:{focusBack:!0,combination:"TF",de:null}}]},'
         '{type:"separator",id:"th-forms-break",orientation:"vertical"},')

def _ikon(rang, urg):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M6 2.75h8.5L19 7.25V20a1.25 1.25 0 0 1-1.25 1.25H6A1.25 1.25 0 0 1 4.75 20V4A1.25 1.25 0 0 1 6 2.75Z" stroke="%s" stroke-width="1.3"/>'
            '<path d="M14.5 2.75V7.25H19" stroke="%s" stroke-width="1.3"/>'
            '<path d="M7.75 10.5h3M7.75 13.5h2" stroke="%s" stroke-width="1.3" opacity=".7"/>'
            '<rect x="11.5" y="9.6" width="5" height="1.8" rx=".6" fill="%s"/><rect x="10.5" y="12.6" width="6" height="1.8" rx=".6" fill="%s"/>'
            '<path d="M7.75 17.5h8.5" stroke="%s" stroke-width="1.3"/></svg>') % (rang, rang, rang, urg, urg, rang)

JS = r'''
/* THForms — rasmiy hujjat shablonlarini to'ldirish (THE HISOBCHI Office) */
(function () {
	function ru() { return window.thTil && window.thTil() === 'ru'; }
	var F = @@MAYDONLAR@@;
	var BELGI = 'THFormsOxiri';   // hech qachon topilmaydigan so'rov: uning javobi eng oxirida keladi
	function yubor(izla, alm, buyruq) {
		app.socket.sendMessage('uno .uno:ExecuteSearch ' + JSON.stringify({
			'SearchItem.SearchString': { type: 'string', value: izla }, 'SearchItem.ReplaceString': { type: 'string', value: alm },
			'SearchItem.Command': { type: 'long', value: buyruq }, 'SearchItem.AlgorithmType': { type: 'short', value: 0 },
			'SearchItem.AlgorithmType2': { type: 'short', value: 1 }, 'SearchItem.TransliterateFlags': { type: 'long', value: 0 },
			'SearchItem.AllTables': { type: 'boolean', value: true }
		}));
	}
	function xabar(m) {
		var d = document.createElement('div'); d.className = 'th-yangi th-forms-x'; d.setAttribute('role', 'status');
		var b = document.createElement('b'); b.textContent = m; d.appendChild(b); document.body.appendChild(d);
		setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 5000);
	}
	// hujjatda qaysi joylar borligini aniqlash: har biri «hammasini topish» bilan so'raladi, topilmaganlari javobidan bilinadi
	function aniqla(tayyor) {
		var map = window.app && app.map, dl = map && map._docLayer; if (!map || !app.socket || !dl) return;
		var yoq = {}, tamom = false, aF = map.fire, aN = dl._onSearchNotFoundMsg;
		function yakun() {
			if (tamom) return; tamom = true; map.fire = aF; dl._onSearchNotFoundMsg = aN;
			app.socket.sendMessage('uno .uno:GoToStartOfDoc');   // «hammasini topish» qoldirgan ko'p bo'lakli belgilashni olib tashlaydi (aks holda keyingi almashtirishlar faqat belgilangan joyda ishlaydi)
			tayyor(F.filter(function (f) { return !yoq[f[0]]; }));
		}
		map.fire = function (t) { if (t === 'search') return this; return aF.apply(this, arguments); };
		dl._onSearchNotFoundMsg = function (m) {
			m = String(m);
			if (m.indexOf(BELGI) >= 0) { setTimeout(yakun, 100); return; }
			F.forEach(function (f) { if (m.indexOf(f[0]) >= 0) yoq[f[0]] = 1; });
		};
		F.forEach(function (f) { yubor(f[0], '', 1); });
		yubor(BELGI, '', 1);
		setTimeout(yakun, 15000);
	}
	function yangi(t) { return t.split(/(F\.I\.Sh\.|JShShIR)/).map(function (x, i) { return i % 2 ? x : yangi1(x); }).join(''); }
	function yangi1(t) { return t.replace(/([OoGg])[\u2018\u02BB']/g, function (m, h) { return { O: 'Ö', o: 'ö', G: 'Ğ', g: 'ğ' }[h]; }).replace(/SH|Sh/g, 'Ş').replace(/sh/g, 'ş').replace(/CH|Ch/g, 'Ç').replace(/ch/g, 'ç'); }
	function saqlangan() { try { return JSON.parse(localStorage.getItem('thFormsKorxona') || '{}') || {}; } catch (e) { return {}; } }
	function oyna(bor) {
		if (document.querySelector('.th-forms-t')) return;
		var R = ru(), S = saqlangan();
		var o = document.createElement('div'); o.className = 'th-forms-t'; o.setAttribute('role', 'dialog');
		var q = document.createElement('div'); q.className = 'th-forms-q';
		var h = document.createElement('b'); h.textContent = R ? 'Заполнить документ' : 'Hujjatni töldiriş'; q.appendChild(h);
		function yop() { if (o.parentNode) o.parentNode.removeChild(o); }
		if (!bor.length) {
			var p0 = document.createElement('p');
			p0.textContent = R ? 'В этом документе нет полей для заполнения. Создайте документ из шаблона THForms: при создании нового документа выберите один из шаблонов THE HISOBCHI.'
				: 'Bu hujjatda töldiriladigan joy topilmadi. Yangi hujjat yaratişda THE HISOBCHI şablonlaridan birini tanlang.';
			q.appendChild(p0);
		}
		var RUN = {"AMAL QILISH MUDDATI": "Срок действия", "ARIZA SANASI": "Дата заявления", "ASOS HUJJATI": "Документ-основание", "BETARAF": "Воздержались", "BOSHLANISH SANASI": "Дата начала", "BO‘LIM": "Отдел", "BO‘SHATISH ASOSI": "Основание увольнения", "BUYRUQ RAQAMI": "Номер приказа", "BUYRUQ SANASI": "Дата приказа", "HISOBDAN CHIQARISH SABABI": "Причина списания", "HUJJAT RAQAMI": "Номер документа", "ISH YILI DAVRI": "Рабочий год (период)", "ISHONCHLI SHAXS F.I.SH.": "Ф.И.О. доверенного лица", "ISHONCHLI SHAXS JSHSHIR": "ПИНФЛ доверенного лица", "JAMI SUMMA": "Общая сумма", "JAMI SUMMA SO‘Z BILAN": "Общая сумма прописью", "KOMISSIYA A’ZOLARI": "Члены комиссии", "KOMISSIYA RAISI": "Председатель комиссии", "KORXONA MANZILI": "Адрес организации", "KORXONA NOMI": "Название организации", "KORXONA STIR": "ИНН организации", "KUN TARTIBI MASALASI": "Вопрос повестки дня", "KVORUM": "Кворум", "MAS’UL SHAXS": "Ответственное лицо", "MODDA RAQAMI": "Номер статьи", "MODDIY JAVOBGAR SHAXS": "Материально ответственное лицо", "OYLIK MAOSH": "Месячный оклад", "PASPORT MA’LUMOTLARI": "Паспортные данные", "QAROR MAZMUNI": "Содержание решения", "QARSHI": "Против", "RAHBAR F.I.SH.": "Ф.И.О. руководителя", "RAHBAR LAVOZIMI": "Должность руководителя", "SANA": "Дата", "SHAHAR": "Город", "SHARTNOMA RAQAMI": "Номер договора", "SHARTNOMA SANASI": "Дата договора", "SHARTNOMA TURI": "Вид договора", "SINOV MUDDATI": "Испытательный срок", "TA’SISCHILAR VA ULUSHLARI": "Учредители и их доли", "TA’TIL KUNLARI": "Дни отпуска", "TA’TIL TURI": "Вид отпуска", "TUGASH SANASI": "Дата окончания", "VAKOLATLAR": "Полномочия", "XODIM F.I.SH.": "Ф.И.О. работника", "XODIM JSHSHIR": "ПИНФЛ работника", "XODIM LAVOZIMI": "Должность работника", "YIG‘ILISH KOTIBI": "Секретарь собрания", "YIG‘ILISH RAISI": "Председатель собрания", "YOQLAB": "За"};   // ruscha oynada maydon nomlari ham ruscha (07.12.2026: sarlavha ruscha, maydonlar o'zbekcha edi)
		var kirish = [], qism = null, guruhNom = { k: R ? 'Организация' : 'Korxona', h: R ? 'Документ' : 'Hujjat', b: R ? 'Данные документа' : 'Hujjat ma’lumotlari' };
		var royxat = document.createElement('div'); royxat.className = 'th-forms-r';
		['k', 'h', 'b'].forEach(function (g) {
			var bu = bor.filter(function (f) { return f[2] === g; }); if (!bu.length) return;
			var s = document.createElement('div'); s.className = 'th-forms-g'; s.textContent = guruhNom[g]; royxat.appendChild(s);
			bu.forEach(function (f) {
				var l = document.createElement('label'); var sp = document.createElement('span');
				sp.textContent = f[0].slice(1, -1).toLowerCase().replace(/^./, function (c) { return c.toUpperCase(); }).replace(/f\.i\.sh\./, 'F.I.Sh.').replace(/stir/, 'STIR').replace(/jshshir/, 'JShShIR').replace(/tmb/, 'TMB');
				var i = document.createElement('input'); i.type = 'text'; i.placeholder = (R ? 'Например: ' : 'Masalan: ') + f[1];
				if (g === 'k' && S[f[0]]) i.value = S[f[0]];
				i.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); toldir(); } if (e.key === 'Escape') yop(); });
				if (!R) sp.textContent = yangi(sp.textContent); else if (RUN[f[0].slice(1, -1)]) sp.textContent = RUN[f[0].slice(1, -1)]; l.appendChild(sp); l.appendChild(i); royxat.appendChild(l); kirish.push([f, i]);
			});
		});
		q.appendChild(royxat);
		if (bor.length) {
			var e = document.createElement('p'); e.className = 'th-forms-e';
			e.textContent = R ? 'Пустые поля останутся в документе, их можно заполнить позже. Данные организации запоминаются.'
				: 'Böş qoldirilgan joylar hujjatda qoladi, keyin töldiriş mumkin. Korxona ma’lumotlari eslab qolinadi.';
			q.appendChild(e);
		}
		var tg = document.createElement('div'); tg.className = 'th-forms-tg';
		var y = document.createElement('button'); y.type = 'button'; y.className = 'yop'; y.textContent = R ? 'Отмена' : 'Bekor qiliş'; y.addEventListener('click', yop); tg.appendChild(y);
		function toldir() {
			var n = 0, yangiS = saqlangan();
			kirish.forEach(function (x) { var v = x[1].value.trim(); if (x[0][2] === 'k') { if (v) yangiS[x[0][0]] = v; } if (v) { yubor(x[0][0], v, 3); n++; } });
			try { localStorage.setItem('thFormsKorxona', JSON.stringify(yangiS)); } catch (e2) {}
			yop(); if (n) xabar(R ? 'Документ заполнен.' : 'Hujjat töldirildi.');
		}
		if (bor.length) { var b = document.createElement('button'); b.type = 'button'; b.className = 'asosiy'; b.textContent = R ? 'Заполнить' : 'Töldiriş'; b.addEventListener('click', toldir); tg.appendChild(b); }
		q.appendChild(tg); o.appendChild(q);
		o.addEventListener('click', function (ev) { if (ev.target === o) yop(); });
		document.body.appendChild(o);
		var bir = q.querySelector('input'); if (bir) setTimeout(function () { (kirish.filter(function (x) { return !x[1].value; })[0] || kirish[0])[1].focus(); }, 50);
	}
	function ula() {
		var map = window.app && app.map;
		if (!map || typeof map.sendUnoCommand !== 'function') { setTimeout(ula, 500); return; }
		if (map.thForms) return; map.thForms = 1;
		var asl = map.sendUnoCommand;
		map.sendUnoCommand = function (c) {
			if (c === '.uno:THFormsToldir') { aniqla(oyna); return; }
			return asl.apply(this, arguments);
		};
	}
	window.addEventListener('load', ula);
})();
'''

CSS = '''
.th-forms-t { position: fixed; inset: 0; z-index: 100001; background: rgba(0,0,0,.28); display: flex; align-items: center; justify-content: center; }
.th-forms-q { width: 520px; max-width: calc(100vw - 32px); max-height: calc(100vh - 48px); box-sizing: border-box; padding: 20px; border-radius: 14px; background: var(--color-main-background, #fff); color: var(--color-main-text); box-shadow: 0 10px 34px rgba(0,0,0,.22); font: 400 13.5px/1.45 var(--cool-font); display: flex; flex-direction: column; gap: 10px; }
.th-forms-q > b { font-weight: 600; font-size: 16px; }
.th-forms-q p { margin: 0; opacity: .8; }
.th-forms-r { overflow: auto; display: grid; grid-template-columns: 1fr; gap: 8px; padding-right: 4px; }
.th-forms-g { margin-top: 6px; font-weight: 600; font-size: 12px; letter-spacing: .04em; text-transform: uppercase; opacity: .6; }
.th-forms-r label { display: grid; grid-template-columns: 190px 1fr; align-items: center; gap: 10px; }
.th-forms-r label span { font-size: 13px; }
.th-forms-r input { height: 32px; box-sizing: border-box; padding: 0 10px; border-radius: 8px; border: 1px solid rgba(0,0,0,.18); background: var(--color-background-lighter, #fff); color: var(--color-main-text); font: 400 13.5px var(--cool-font); }
.th-forms-r input:focus { outline: 2px solid rgba(var(--color-primary-rgb), .5); border-color: transparent; }
.th-forms-e { font-size: 12.5px; }
.th-forms-tg { display: flex; justify-content: flex-end; gap: 8px; margin-top: 4px; }
.th-forms-tg button { height: auto; margin: 0; padding: 9px 18px; border-radius: 9px; font: 500 13.5px/1.2 var(--cool-font); cursor: pointer; box-shadow: none !important; }
.th-forms-tg button.asosiy { background: var(--color-primary) !important; color: #fff !important; border: 0 !important; }
.th-forms-tg button.yop { background: transparent !important; border: 1px solid rgba(0,0,0,.18) !important; color: var(--color-main-text) !important; }
@media (max-width: 560px) { .th-forms-r label { grid-template-columns: 1fr; gap: 4px; } }
'''

def qoy(COOL):
    natija = {}
    # 1) THDocs «Qo'shish» bo'limiga THForms guruhi
    p = os.path.join(COOL, 'bundle.js'); t = _tekisla(_rd(p))
    if 'th-forms-toldir' not in t:
        t, n = re.subn(r'(getInsertTab:function\(\)\{\s*var i=app\.LOUtil\.isFileODF\(this\.map\),\s*e=\[)', lambda m: m.group(1) + GURUH, t)
        if n != 1:
            t, n = re.subn(r'(getInsertTab:function\(\)\{[^\[]{0,200}?\[)(?=\s*\{type:"overflowgroup",id:"insert-page-control")', lambda m: m.group(1) + GURUH, t)
        if n != 1: raise SystemExit('XATO: THForms uchun THDocs «Qo\'shish» bo\'limi topilmadi (%d)' % n)
        _wr(p, t); natija['bolim'] = n
    # 2) belgi (yorug' va qorong'i mavzu)
    for papka, rang, urg in (('images', '#3b3b3b', '#696A30'), (os.path.join('images', 'dark'), '#e6e6e6', '#c9cb8a')):
        d = os.path.join(COOL, papka)
        if os.path.isdir(d): _wr(os.path.join(d, 'lc_thformstoldir.svg'), _ikon(rang, urg)); natija['belgi:' + papka] = 1
    # 3) shablonlar galereyasi: fayllar, ko'rinishlar va templates.js dagi yozuvlar (ro'yxat boshida)
    tp = os.path.join(COOL, 'templates')
    tj = os.path.join(tp, 'templates.js')
    if os.path.isfile(tj):
        os.makedirs(os.path.join(tp, 'files', 'text'), exist_ok=True); os.makedirs(os.path.join(tp, 'previews', 'text'), exist_ok=True)
        yoz = []
        for fayl, nom in SHABLONLAR:
            shutil.copyfile(os.path.join(PAPKA, fayl + '.odt'), os.path.join(tp, 'files', 'text', 'TH-' + fayl + '.odt'))
            shutil.copyfile(os.path.join(PAPKA, fayl + '.png'), os.path.join(tp, 'previews', 'text', 'th-' + fayl.lower() + '.png'))
            yoz.append('\t{\n\t\t"id": "th-forms-%s",\n\t\t"name": %s,\n\t\t"type": "writer",\n\t\t"category": "writer",\n\t\t"path": "templates/files/text/TH-%s.odt",\n\t\t"basename": %s,\n\t\t"preview": "templates/previews/text/th-%s.png",\n\t\t"featured": true\n\t},\n'
                       % (fayl.lower(), json.dumps(nom, ensure_ascii=False), fayl, json.dumps(nom, ensure_ascii=False), fayl.lower()))
        t2 = _rd(tj)
        if 'th-forms-' not in t2:
            t2, n2 = re.subn(r'(window\.CODA_TEMPLATES\s*=\s*\[\s*\n)', lambda m: m.group(1) + ''.join(yoz), t2, count=1)
            if n2 != 1: raise SystemExit('XATO: templates.js tuzilishi tanilmadi')
            _wr(tj, t2)
        natija['shablon'] = len(SHABLONLAR)
    else:
        natija['shablon-papka-yoq'] = 1
    js = JS.replace('@@MAYDONLAR@@', json.dumps(MAYDONLAR, ensure_ascii=False))
    return js, CSS, natija
