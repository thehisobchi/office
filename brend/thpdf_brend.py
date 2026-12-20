# THE HISOBCHI Office — THPDF: PDF bilan ishlash oynasi (sahifa tomoni).
# «Fayl» bo'limi (bosh sahifa ham) yon panelida «THPDF» bandi; «--thpdf» bilan ishga tushsa oyna o'zi ochiladi.
# Amallar dasturning o'zida bajariladi (thpdf_kod.py): sahifa faqat so'rov yuboradi, fayllar Windows oynasida tanlanadi.
# Ishlatish (brend.py ichidan): import thpdf_brend; js, css, natija = thpdf_brend.qoy(COOL)

LOGO = 'data:image/png;base64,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'

IKON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round">'
        '<path d="M6 2.75h8.5L19 7.25V20a1.25 1.25 0 0 1-1.25 1.25H6A1.25 1.25 0 0 1 4.75 20V4A1.25 1.25 0 0 1 6 2.75Z"/><path d="M14.5 2.75V7.25H19"/>'
        '<text x="12" y="16.6" text-anchor="middle" font-family="Jost, sans-serif" font-size="5.6" font-weight="700" fill="currentColor" stroke="none">PDF</text></svg>')

JS = r'''
/* THPDF — PDF bilan ishlash (THE HISOBCHI Office) */
(function () {
	function ru() { return window.thTil && window.thTil() === 'ru'; }
	function T(uz, r) { return window.thTT ? window.thTT(uz, r) : (ru() ? r : uz); }
	var IKON = @@IKON@@;
	var LOGO = @@LOGO@@;
	function logo(k) { var i = document.createElement('img'); i.src = LOGO; i.alt = ''; i.className = k; i.draggable = false; return i; }
	function chaqir(so) {
		if (typeof window.postMobileCall !== 'function') return Promise.reject(new Error('native'));
		return window.postMobileCall('THPDF ' + JSON.stringify(so)).then(function (j) { return typeof j === 'string' ? (j ? JSON.parse(j) : {}) : (j || {}); });
	}
	function el(tag, cls, matn) { var e = document.createElement(tag); if (cls) e.className = cls; if (matn != null) e.textContent = matn; return e; }
	function hajm(b) {
		if (!(b >= 0)) return '';
		if (b < 1024 * 1024) return Math.max(1, Math.round(b / 1024)) + ' ' + T('KB', 'КБ');
		return (b / 1048576).toFixed(b < 10485760 ? 1 : 0).replace('.', ',') + ' ' + T('MB', 'МБ');
	}
	// «1-3, 5, 8-z» -> sahifalar ro'yxati (1..n); xato bo'lsa null
	function oraliqOqi(s, n) {
		s = String(s || '').toLowerCase().replace(/\s+/g, '').replace(/[–—]/g, '-');
		if (!s) return null;
		var r = [], qism = s.split(',');
		for (var i = 0; i < qism.length; i++) {
			var q = qism[i]; if (!q) continue;
			var m = /^(\d+|z)(?:-(\d+|z))?$/.exec(q); if (!m) return null;
			var a = m[1] === 'z' ? n : +m[1], b = m[2] == null ? a : (m[2] === 'z' ? n : +m[2]);
			if (a < 1 || b < 1 || a > n || b > n) return null;
			if (a <= b) for (var k = a; k <= b; k++) r.push(k); else for (var k2 = a; k2 >= b; k2--) r.push(k2);
		}
		return r.length ? r : null;
	}
	function qpdfOraliq(list) {   // [1,2,3,5,9,8] -> "1-3,5,9-8"? yo'q: faqat o'suvchi ketma-ketliklar birlashtiriladi
		var out = [], i = 0;
		while (i < list.length) {
			var j = i; while (j + 1 < list.length && list[j + 1] === list[j] + 1) j++;
			out.push(j > i ? list[i] + '-' + list[j] : String(list[i])); i = j + 1;
		}
		return out.join(',');
	}
	var AMALLAR = [
		{ id: 'birlashtir', uz: 'PDF larni birlaştiriş', ru: 'Объединить PDF', izoh: ['Bir neçta faylni bitta PDF ga', 'Несколько файлов в один PDF'], kop: true },
		{ id: 'ajrat', uz: 'PDF ni ajratiş', ru: 'Разделить PDF', izoh: ['Har sahifa alohida yoki tanlangan sahifalar', 'Каждая страница отдельно или выбранные'] },
		{ id: 'ochir', uz: 'Sahifalarni öçiriş', ru: 'Удалить страницы', izoh: ['Keraksiz sahifalarni olib taşlaş', 'Убрать лишние страницы'] },
		{ id: 'bur', uz: 'Sahifalarni buriş', ru: 'Повернуть страницы', izoh: ['90°, 180° yoki 270°', '90°, 180° или 270°'] },
		{ id: 'tartib', uz: 'Sahifalar tartibi', ru: 'Порядок страниц', izoh: ['Sahifalar ketma-ketligini özgartiriş', 'Изменить последовательность страниц'] },
		{ id: 'rasm', uz: 'Rasmlardan PDF', ru: 'PDF из изображений', izoh: ['Skanlar va fotosuratlardan PDF', 'PDF из сканов и фотографий'], kop: true, rasm: true },
		{ id: 'kichrayt', uz: 'Hajmini kiçraytiriş', ru: 'Уменьшить размер', izoh: ['Saytlarga yuklaş uçun ixçam fayl', 'Компактный файл для загрузки на сайты'] },
		{ id: 'parol', uz: 'Parol qöyiş', ru: 'Установить пароль', izoh: ['Faylni begonalardan himoyalaş', 'Защитить файл от посторонних'] },
		{ id: 'parolsiz', uz: 'Parolni olib taşlaş', ru: 'Снять пароль', izoh: ['Parolni bilsangiz, uni olib taşlaş', 'Если знаете пароль — снять его'] }
	];
	var oyna = null;
	function yop() { if (oyna && oyna.parentNode) oyna.parentNode.removeChild(oyna); oyna = null; document.removeEventListener('keydown', esc, true); }
	function esc(e) { if (e.key === 'Escape' && oyna && !oyna.getAttribute('data-band')) { e.stopPropagation(); yop(); } }
	function qobiq(sarlavha, orqaga) {
		if (!oyna) {
			oyna = el('div', 'th-pdf-t'); oyna.setAttribute('role', 'dialog'); oyna.setAttribute('aria-modal', 'true');
			oyna.addEventListener('click', function (ev) { if (ev.target === oyna && !oyna.getAttribute('data-band')) yop(); });
			document.body.appendChild(oyna); document.addEventListener('keydown', esc, true);
		}
		oyna.textContent = '';
		var q = el('div', 'th-pdf-q'); var bosh = el('div', 'th-pdf-b');
		if (orqaga) { var o = el('button', 'th-pdf-orqa', '←'); o.type = 'button'; o.title = T('Orqaga', 'Назад'); o.addEventListener('click', orqaga); bosh.appendChild(o); }
		var ik = el('span', 'th-pdf-ik'); ik.appendChild(logo('th-pdf-logo')); bosh.appendChild(ik);
		bosh.appendChild(el('b', '', sarlavha));
		var x = el('button', 'th-pdf-x', '×'); x.type = 'button'; x.title = T('Yopiş', 'Закрыть'); x.addEventListener('click', yop); bosh.appendChild(x);
		q.appendChild(bosh); oyna.appendChild(q); return q;
	}
	function bosh() {
		var q = qobiq('THPDF', null);
		var g = el('div', 'th-pdf-g');
		AMALLAR.forEach(function (a) {
			var k = el('button', 'th-pdf-k'); k.type = 'button';
			k.appendChild(el('b', '', T(a.uz, a.ru))); k.appendChild(el('span', '', T(a.izoh[0], a.izoh[1])));
			k.addEventListener('click', function () { amal(a); }); g.appendChild(k);
		});
		q.appendChild(g);
		q.appendChild(el('p', 'th-pdf-e', T('PDF faylni ochiş, öqiş va izoh qoldiriş uçun uni oddiy hujjat kabi oching.', 'Чтобы открыть, читать и комментировать PDF, откройте его как обычный документ.')));
		var bir = g.querySelector('button'); if (bir) setTimeout(function () { bir.focus(); }, 30);
	}
	function xatoMatn(j) {
		var x = j && j.xato;
		if (x === 'parol') return T('Parol notöğri yoki fayl parol bilan himoyalangan.', 'Неверный пароль, или файл защищён паролем.');
		if (x === 'ustiga') return T('Natijani asl fayl ustiga yozib bölmaydi — boşqa nom tanlang.', 'Нельзя записать результат поверх исходного файла — выберите другое имя.');
		if (x === 'ruxsat' || x === 'fayl') return T('Faylni qaytadan tanlang.', 'Выберите файл заново.');
		if (typeof x === 'string' && x.indexOf('rasm:') === 0) return T('Bu rasmni öqib bölmadi: ', 'Не удалось прочитать изображение: ') + x.slice(5);
		return T('Bajarib bölmadi. Fayl buzilgan bölişi mumkin.', 'Не удалось выполнить. Возможно, файл повреждён.');
	}
	function amal(a) {
		var fayllar = [], q = qobiq(T(a.uz, a.ru), bosh), band = false;
		var ruy = el('div', 'th-pdf-r'); var tanlaB = el('button', 'th-pdf-tanla'); tanlaB.type = 'button';
		var sozl = el('div', 'th-pdf-s'); var xabar = el('p', 'th-pdf-xb'); var tg = el('div', 'th-pdf-tg');
		var bajarB = el('button', 'asosiy', T('Bajariş', 'Выполнить')); bajarB.type = 'button';
		var kirish = {};
		function n0() { return fayllar[0] && fayllar[0].sahifa; }
		function maydon(nom, uz, r, ph, tur) {
			var l = el('label'); l.appendChild(el('span', '', T(uz, r)));
			var i = el('input'); i.type = tur || 'text'; if (ph) i.placeholder = ph; i.autocomplete = 'off';
			i.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); bajar(); } });
			l.appendChild(i); sozl.appendChild(l); kirish[nom] = i; return i;
		}
		function tanlov(nom, vars) {
			var w = el('div', 'th-pdf-v');
			vars.forEach(function (v, k) {
				var l = el('label'); var r = el('input'); r.type = 'radio'; r.name = 'th-pdf-' + nom; r.value = v[0]; if (!k) r.checked = true;
				r.addEventListener('change', yangila); l.appendChild(r); l.appendChild(el('span', '', T(v[1], v[2]))); w.appendChild(l);
			});
			sozl.appendChild(w); kirish[nom] = w; return w;
		}
		function tanlangan(nom) { var r = kirish[nom] && kirish[nom].querySelector('input:checked'); return r ? r.value : ''; }
		if (a.id === 'ajrat') { tanlov('usul', [['har', 'Har sahifa alohida faylga', 'Каждая страница в отдельный файл'], ['oraliq', 'Tanlangan sahifalardan yangi fayl', 'Новый файл из выбранных страниц']]); maydon('oraliq', 'Sahifalar', 'Страницы', T('masalan: 1-3, 5', 'например: 1-3, 5')); }
		if (a.id === 'ochir') maydon('oraliq', 'Öçiriladigan sahifalar', 'Удаляемые страницы', T('masalan: 2, 4-6', 'например: 2, 4-6'));
		if (a.id === 'bur') { tanlov('burchak', [['90', 'Öngga 90°', 'Вправо на 90°'], ['270', 'Çapga 90°', 'Влево на 90°'], ['180', '180°', '180°']]); maydon('oraliq', 'Sahifalar (böş — hammasi)', 'Страницы (пусто — все)', T('masalan: 1, 3', 'например: 1, 3')); }
		if (a.id === 'tartib') maydon('tartib', 'Yangi tartib', 'Новый порядок', T('masalan: 3, 1, 2, 4-z', 'например: 3, 1, 2, 4-z'));
		if (a.id === 'parol') { maydon('parol', 'Parol', 'Пароль', '', 'password'); maydon('parol2', 'Parolni takrorlang', 'Повторите пароль', '', 'password'); }
		if (a.id === 'parolsiz') maydon('parol', 'Joriy parol', 'Текущий пароль', '', 'password');
		var izoh = el('p', 'th-pdf-e');
		if (a.id === 'tartib' || a.id === 'ajrat' || a.id === 'ochir' || a.id === 'bur') izoh.textContent = T('«z» — oxirgi sahifa. Masalan, «3, 1-2, 4-z» uçinçi sahifani boşiga çiqaradi.', '«z» — последняя страница. Например, «3, 1-2, 4-z» переносит третью страницу в начало.');
		if (a.id === 'kichrayt') izoh.textContent = T('Rasmlar va içki tuzilma ixçamlanadi, matn sifati özgarmaydi. Allaqaçon ixçam fayllar deyarli kiçraymaydi.', 'Сжимаются изображения и внутренняя структура, качество текста не меняется. Уже сжатые файлы почти не уменьшаются.');
		if (a.id === 'parol') izoh.textContent = T('Parolni eslab qoling: uni tiklab bölmaydi.', 'Запомните пароль: восстановить его невозможно.');
		if (a.id === 'rasm') izoh.textContent = T('Har rasm alohida A4 sahifaga joylanadi. Telefon suratlari tög‘ri tomonga buriladi.', 'Каждое изображение помещается на отдельную страницу A4. Фото с телефона поворачиваются правильно.');
		function chiz() {
			ruy.textContent = '';
			fayllar.forEach(function (f, i) {
				var s = el('div', 'th-pdf-f');
				var nm = el('span', 'nm', f.nom); nm.title = f.yol; s.appendChild(nm);
				var inf = [];
				if (f.sahifa > 0) inf.push(f.sahifa + ' ' + T('bet', 'стр.'));
				if (f.sahifa === -1) inf.push(T('parolli', 'с паролем'));
				if (f.sahifa === -2) inf.push(T('öqib bölmadi', 'не читается'));
				inf.push(hajm(f.hajm)); s.appendChild(el('span', 'inf', inf.join(' · ')));
				if (a.kop && fayllar.length > 1) {
					var up = el('button', 'kc', '↑'); up.type = 'button'; up.title = T('Yuqoriga', 'Выше'); up.disabled = i === 0;
					up.addEventListener('click', function () { var t = fayllar[i - 1]; fayllar[i - 1] = f; fayllar[i] = t; chiz(); }); s.appendChild(up);
					var dn = el('button', 'kc', '↓'); dn.type = 'button'; dn.title = T('Pastga', 'Ниже'); dn.disabled = i === fayllar.length - 1;
					dn.addEventListener('click', function () { var t = fayllar[i + 1]; fayllar[i + 1] = f; fayllar[i] = t; chiz(); }); s.appendChild(dn);
				}
				var rm = el('button', 'kc', '×'); rm.type = 'button'; rm.title = T('Olib taşlaş', 'Убрать');
				rm.addEventListener('click', function () { fayllar.splice(i, 1); chiz(); }); s.appendChild(rm);
				ruy.appendChild(s);
			});
			tanlaB.textContent = fayllar.length ? (a.kop ? T('+ Yana qöşiş', '+ Добавить ещё') : T('Boşqa fayl tanlaş', 'Выбрать другой файл'))
				: (a.rasm ? T('Rasmlarni tanlaş', 'Выбрать изображения') : (a.kop ? T('PDF fayllarni tanlaş', 'Выбрать PDF-файлы') : T('PDF faylni tanlaş', 'Выбрать PDF-файл')));
			yangila();
		}
		function yangila() {
			if (kirish.oraliq && a.id === 'ajrat') kirish.oraliq.parentNode.style.display = tanlangan('usul') === 'oraliq' ? '' : 'none';
			sozl.style.display = fayllar.length ? '' : 'none';
			bajarB.disabled = band || !fayllar.length || (a.id === 'birlashtir' && fayllar.length < 2);
		}
		function korsat(m, xato) { xabar.textContent = m || ''; xabar.className = 'th-pdf-xb' + (xato ? ' xato' : ''); }
		tanlaB.addEventListener('click', function () {
			if (band) return; band = true; korsat('');
			chaqir({ amal: 'tanla', kop: !!a.kop, rasm: !!a.rasm }).then(function (j) {
				band = false; var yangi = (j && j.fayllar) || [];
				if (a.kop) fayllar = fayllar.concat(yangi); else if (yangi.length) fayllar = [yangi[0]];
				chiz();
			}, function () { band = false; korsat(T('Bu amal faqat THE HISOBCHI Office dasturida işlaydi.', 'Это действие работает только в программе THE HISOBCHI Office.'), true); });
		});
		function bajar() {
			if (bajarB.disabled) return;
			var so = { amal: 'bajar', tur: a.id, fayllar: fayllar.map(function (f) { return f.yol; }) }, n = n0();
			if (a.id !== 'rasm' && a.id !== 'parolsiz') {
				var parolli = fayllar.filter(function (f) { return f.sahifa === -1; })[0];
				if (parolli) return korsat(T('«' + parolli.nom + '» parol bilan himoyalangan. Avval «Parolni olib taşlaş» amalidan foydalaning.', 'Файл «' + parolli.nom + '» защищён паролем. Сначала воспользуйтесь «Снять пароль».'), true);
				var buzuq = fayllar.filter(function (f) { return f.sahifa === -2; })[0];
				if (buzuq) return korsat(T('«' + buzuq.nom + '» faylini öqib bölmadi.', 'Не удалось прочитать файл «' + buzuq.nom + '».'), true);
			}
			var asos = (fayllar[0] && fayllar[0].nom || 'hujjat.pdf').replace(/\.[^.]+$/, '');
			if (a.id === 'birlashtir') so.nom = T('Birlaştirilgan', 'Объединённый') + '.pdf';
			else if (a.id === 'rasm') so.nom = asos + '.pdf';
			else so.nom = asos + ' (' + ({ ajrat: T('ajratilgan', 'выборка'), ochir: T('qisqartirilgan', 'сокращённый'), bur: T('burilgan', 'повёрнутый'), tartib: T('yangi tartib', 'новый порядок'), kichrayt: T('ixçam', 'сжатый'), parol: T('parolli', 'с паролем'), parolsiz: T('parolsiz', 'без пароля') }[a.id] || 'THPDF') + ').pdf';
			if (a.id === 'ajrat') {
				so.usul = tanlangan('usul');
				if (so.usul === 'oraliq') { var l = oraliqOqi(kirish.oraliq.value, n); if (!l) return korsat(T('Sahifalarni tög‘ri yozing (1 dan ' + n + ' gaça).', 'Укажите страницы правильно (от 1 до ' + n + ').'), true); so.oraliq = qpdfOraliq(l); }
			}
			if (a.id === 'ochir') {
				var oc = oraliqOqi(kirish.oraliq.value, n); if (!oc) return korsat(T('Öçiriladigan sahifalarni tög‘ri yozing (1 dan ' + n + ' gaça).', 'Укажите удаляемые страницы правильно (от 1 до ' + n + ').'), true);
				var qol = []; for (var i = 1; i <= n; i++) if (oc.indexOf(i) < 0) qol.push(i);
				if (!qol.length) return korsat(T('Hamma sahifani öçirib bölmaydi.', 'Нельзя удалить все страницы.'), true);
				so.oraliq = qpdfOraliq(qol);
			}
			if (a.id === 'bur') {
				so.burchak = +tanlangan('burchak');
				if (kirish.oraliq.value.trim()) { var br = oraliqOqi(kirish.oraliq.value, n); if (!br) return korsat(T('Sahifalarni tög‘ri yozing (1 dan ' + n + ' gaça).', 'Укажите страницы правильно (от 1 до ' + n + ').'), true); so.oraliq = qpdfOraliq(br.slice().sort(function (x, y) { return x - y; }).filter(function (v, k, s) { return !k || s[k - 1] !== v; })); }
			}
			if (a.id === 'tartib') {
				var tr = oraliqOqi(kirish.tartib.value, n); if (!tr) return korsat(T('Tartibni tög‘ri yozing (1 dan ' + n + ' gaça).', 'Укажите порядок правильно (от 1 до ' + n + ').'), true);
				so.tartib = tr.join(',');
			}
			if (a.id === 'parol') {
				if (kirish.parol.value.length < 4) return korsat(T('Parol kamida 4 belgi bölsin.', 'Пароль должен быть не короче 4 символов.'), true);
				if (kirish.parol.value !== kirish.parol2.value) return korsat(T('Parollar bir xil emas.', 'Пароли не совпадают.'), true);
				so.parol = kirish.parol.value;
			}
			if (a.id === 'parolsiz') { if (!kirish.parol.value) return korsat(T('Parolni yozing.', 'Введите пароль.'), true); so.parol = kirish.parol.value; }
			band = true; yangila(); oyna.setAttribute('data-band', '1'); korsat(T('Bajarilmoqda…', 'Выполняется…'));
			chaqir(so).then(function (j) {
				band = false; if (oyna) oyna.removeAttribute('data-band');
				if (j && j.bekor) { korsat(''); yangila(); return; }
				if (!j || !j.ok) { korsat(xatoMatn(j), true); yangila(); return; }
				natija(a, j);
			}, function () { band = false; if (oyna) oyna.removeAttribute('data-band'); korsat(xatoMatn(null), true); yangila(); });
		}
		bajarB.addEventListener('click', bajar);
		var bek = el('button', 'yop', T('Orqaga', 'Назад')); bek.type = 'button'; bek.addEventListener('click', bosh);
		tg.appendChild(bek); tg.appendChild(bajarB);
		q.appendChild(ruy); q.appendChild(tanlaB); q.appendChild(sozl); if (izoh.textContent) q.appendChild(izoh); q.appendChild(xabar); q.appendChild(tg);
		chiz(); setTimeout(function () { tanlaB.focus(); }, 30);
	}
	function natija(a, j) {
		var q = qobiq(T(a.uz, a.ru), bosh), nt = j.natija || [];
		var t = el('div', 'th-pdf-ok');
		t.appendChild(el('b', '', nt.length > 1 ? T('Tayyor: ' + nt.length + ' ta fayl', 'Готово: файлов — ' + nt.length) : T('Tayyor', 'Готово')));
		if (a.id === 'kichrayt' && nt[0]) {
			var o = j.oldin, y = nt[0].hajm, f = o > 0 ? Math.round((1 - y / o) * 100) : 0;
			t.appendChild(el('span', '', f >= 3 ? hajm(o) + ' → ' + hajm(y) + ' (−' + f + '%)' : T('Fayl allaqaçon ixçam ekan: ', 'Файл уже компактный: ') + hajm(o) + ' → ' + hajm(y)));
		}
		q.appendChild(t);
		var ruy = el('div', 'th-pdf-r');
		nt.slice(0, 50).forEach(function (f) {
			var s = el('div', 'th-pdf-f'); var nm = el('span', 'nm', f.nom); nm.title = f.yol; s.appendChild(nm); s.appendChild(el('span', 'inf', hajm(f.hajm)));
			var och = el('button', 'kc kn', T('Oçiş', 'Открыть')); och.type = 'button';
			och.addEventListener('click', function () { chaqir({ amal: 'och', yol: f.yol }); yop(); }); s.appendChild(och);
			ruy.appendChild(s);
		});
		if (nt.length > 50) ruy.appendChild(el('p', 'th-pdf-e', T('… va yana ' + (nt.length - 50) + ' ta', '… и ещё ' + (nt.length - 50))));
		q.appendChild(ruy);
		var tg = el('div', 'th-pdf-tg');
		var pp = el('button', 'yop', T('Papkada körsatiş', 'Показать в папке')); pp.type = 'button';
		pp.addEventListener('click', function () { if (nt[0]) chaqir({ amal: 'papka', yol: nt[0].yol }); }); tg.appendChild(pp);
		var yana = el('button', 'asosiy', T('Boşqa amal', 'Другое действие')); yana.type = 'button'; yana.addEventListener('click', bosh); tg.appendChild(yana);
		q.appendChild(tg);
	}
	window.thPdfOch = bosh;
	// «Fayl» yon paneliga «THPDF» bandi (bosh sahifada ham)
	function bandQosh() {
		var yon = document.querySelector('.backstage-sidebar'); if (!yon || yon.querySelector('#backstage-thpdf')) return;
		var d = el('div', 'backstage-sidebar-item'); d.id = 'backstage-thpdf'; d.setAttribute('role', 'button'); d.tabIndex = 0;
		var ik = el('span', 'backstage-sidebar-icon'); ik.setAttribute('aria-hidden', 'true'); ik.appendChild(logo('th-pdf-yonlogo')); d.appendChild(ik);
		d.appendChild(el('span', '', 'THPDF'));
		d.addEventListener('click', bosh);
		d.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); bosh(); } });
		var och = yon.querySelector('#backstage-open');
		if (och && och.parentNode) och.parentNode.insertBefore(d, och.nextSibling); else yon.appendChild(d);
	}
	function kuzat() {
		if (!document.body) { setTimeout(kuzat, 300); return; }
		new MutationObserver(function () { bandQosh(); }).observe(document.body, { childList: true, subtree: true });
		bandQosh();
	}
	function boshlash(urinish) {
		if (!window.ThisIsTheWindowsApp || typeof window.postMobileCall !== 'function') { if (urinish < 40) setTimeout(function () { boshlash(urinish + 1); }, 500); return; }
		chaqir({ amal: 'boshlash' }).then(function (j) { if (j && j.ochilsin) setTimeout(bosh, 300); }, function () {});
	}
	window.addEventListener('load', function () { kuzat(); boshlash(0); });
	window.addEventListener('focus', function () { if (!oyna && window.ThisIsTheWindowsApp && typeof window.postMobileCall === 'function') chaqir({ amal: 'boshlash' }).then(function (j) { if (j && j.ochilsin) bosh(); }, function () {}); });
})();
'''

CSS = '''
.th-pdf-t { position: fixed; inset: 0; z-index: 100002; background: rgba(0,0,0,.28); display: flex; align-items: center; justify-content: center; }
.th-pdf-q { width: 920px; max-width: calc(100vw - 32px); max-height: calc(100vh - 40px); overflow-x: hidden; overflow-y: auto; box-sizing: border-box; padding: 22px 26px 24px; border-radius: 16px; background: var(--color-main-background, #fff); color: var(--color-main-text); box-shadow: 0 10px 34px rgba(0,0,0,.22); font: 400 14.5px/1.45 var(--cool-font); display: flex; flex-direction: column; gap: 16px; }
.th-pdf-b { display: flex; align-items: center; gap: 10px; }
.th-pdf-b > b { flex: 1; font-weight: 600; font-size: 19px; }
.th-pdf-ik { width: 30px; height: 30px; display: inline-flex; }
.th-pdf-ik svg { width: 26px; height: 26px; }
.th-pdf-x, .th-pdf-orqa { width: 32px; height: 32px; margin: 0; padding: 0; border: 0 !important; border-radius: 8px; background: transparent !important; color: var(--color-main-text) !important; font: 400 20px/1 var(--cool-font); cursor: pointer; box-shadow: none !important; }
.th-pdf-x:hover, .th-pdf-orqa:hover { background: rgba(0,0,0,.07) !important; }
.th-pdf-g { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
.th-pdf-k { display: flex !important; flex-direction: column; align-items: flex-start; justify-content: flex-start; gap: 6px; width: 100% !important; min-width: 0 !important; max-width: none !important; height: auto !important; min-height: 92px; box-sizing: border-box; white-space: normal !important; overflow: hidden; margin: 0; padding: 16px 18px; text-align: left; border-radius: 11px; border: 1px solid rgba(0,0,0,.12) !important; background: var(--color-background-lighter, #fff) !important; color: var(--color-main-text) !important; cursor: pointer; box-shadow: none !important; font: inherit; }
.th-pdf-k:hover, .th-pdf-k:focus-visible { border-color: #A64838 !important; outline: none; }
.th-pdf-k b { display: block; font-weight: 600; font-size: 15.5px; white-space: normal; }
.th-pdf-k span { display: block; font-size: 13px; opacity: .72; line-height: 1.4; white-space: normal; }
.th-pdf-r { display: flex; flex-direction: column; gap: 6px; }
.th-pdf-f { display: flex; align-items: center; gap: 8px; padding: 8px 10px; border-radius: 9px; background: rgba(0,0,0,.04); }
.th-pdf-f .nm { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-weight: 500; }
.th-pdf-f .inf { font-size: 12px; opacity: .65; white-space: nowrap; }
.th-pdf-f .kc { width: 28px; height: 28px; margin: 0; padding: 0; border-radius: 7px; border: 0 !important; background: transparent !important; color: var(--color-main-text) !important; cursor: pointer; box-shadow: none !important; font: 400 15px/1 var(--cool-font); }
.th-pdf-f .kc:hover:not(:disabled) { background: rgba(0,0,0,.08) !important; }
.th-pdf-f .kc:disabled { opacity: .3; cursor: default; }
.th-pdf-f .kc.kn { width: auto; padding: 0 12px; border: 1px solid rgba(0,0,0,.18) !important; font-size: 13px; }
.th-pdf-tanla { align-self: flex-start; height: auto; margin: 0; padding: 9px 16px; border-radius: 9px; border: 1px dashed rgba(0,0,0,.3) !important; background: transparent !important; color: var(--color-main-text) !important; font: 500 13.5px/1.2 var(--cool-font); cursor: pointer; box-shadow: none !important; }
.th-pdf-s { display: flex; flex-direction: column; gap: 8px; }
.th-pdf-s > label { display: grid; grid-template-columns: 200px 1fr; align-items: center; gap: 10px; }
.th-pdf-s input[type=text], .th-pdf-s input[type=password] { height: 32px; box-sizing: border-box; padding: 0 10px; border-radius: 8px; border: 1px solid rgba(0,0,0,.18); background: var(--color-background-lighter, #fff); color: var(--color-main-text); font: 400 13.5px var(--cool-font); }
.th-pdf-s input:focus { outline: 2px solid rgba(166,72,56,.45); border-color: transparent; }
.th-pdf-v { display: flex; flex-wrap: wrap; gap: 6px 16px; }
.th-pdf-v label { display: inline-flex; align-items: center; gap: 6px; cursor: pointer; }
.th-pdf-e { margin: 0; font-size: 13.5px; opacity: .72; }
.th-pdf-xb { margin: 0; min-height: 0; font-size: 13px; }
.th-pdf-xb:empty { display: none; }
.th-pdf-xb.xato { color: #B3261E; }
.th-pdf-ok { display: flex; flex-direction: column; gap: 2px; padding: 12px 14px; border-radius: 10px; background: rgba(85,117,58,.12); }
.th-pdf-ok b { font-weight: 600; font-size: 14.5px; }
.th-pdf-tg { display: flex; justify-content: flex-end; gap: 8px; margin-top: 2px; }
.th-pdf-tg button { height: auto; margin: 0; padding: 9px 18px; border-radius: 9px; font: 500 13.5px/1.2 var(--cool-font); cursor: pointer; box-shadow: none !important; }
.th-pdf-tg button.asosiy { background: #A64838 !important; color: #fff !important; border: 0 !important; }
.th-pdf-tg button.asosiy:disabled { opacity: .45; cursor: default; }
.th-pdf-tg button.yop { background: transparent !important; border: 1px solid rgba(0,0,0,.18) !important; color: var(--color-main-text) !important; }
#backstage-thpdf .backstage-sidebar-icon { display: inline-flex !important; align-items: center; justify-content: center; width: auto !important; height: auto !important; background: none !important; }
#backstage-thpdf .backstage-sidebar-icon::before, #backstage-thpdf .backstage-sidebar-icon::after { display: none !important; }
#backstage-thpdf img.th-pdf-yonlogo { width: 36px !important; height: 36px !important; display: block !important; filter: none !important; opacity: 1 !important; border-radius: 9px; }
.th-pdf-logo { width: 30px; height: 30px; display: block; }
@media (max-width: 760px) { .th-pdf-g { grid-template-columns: repeat(2, minmax(0, 1fr)); } .th-pdf-s > label { grid-template-columns: 1fr; gap: 4px; } }
'''

QPDF_VER = 'v12.4.3'

def qpdf_qoy(COOL):
    """qpdf (Apache-2.0) ni dastur yonidagi «thpdf» papkasiga yuklab qo'yadi (o'rnatuvchi va arxivga shu papka bilan kiradi)."""
    import json, os, shutil, zipfile, io, urllib.request
    D = os.path.join(os.path.dirname(os.path.abspath(COOL)), 'thpdf')
    if os.path.isfile(os.path.join(D, 'qpdf.exe')): return 'bor'
    h = {'User-Agent': 'thehisobchi-office', 'Accept': 'application/vnd.github+json'}
    if os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN'): h['Authorization'] = 'Bearer ' + (os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN'))
    v = QPDF_VER.lstrip('v'); dat = None; aktiv = []
    for nom in ('qpdf-%s-msvc64.zip' % v, 'qpdf-%s-mingw64.zip' % v):   # avval to'g'ridan-to'g'ri manzil (API cheklovisiz)
        try:
            dat = urllib.request.urlopen(urllib.request.Request('https://github.com/qpdf/qpdf/releases/download/%s/%s' % (QPDF_VER, nom), headers={'User-Agent': 'thehisobchi-office'}), timeout=300).read()
            aktiv = [{'name': nom}]; break
        except Exception as e:
            print('THPDF: %s yuklanmadi (%s)' % (nom, e))
    if dat is None:
        rel = json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/qpdf/qpdf/releases/tags/' + QPDF_VER, headers=h), timeout=60))
        aktiv = [a for a in rel.get('assets', []) if a['name'].endswith('msvc64.zip')] or [a for a in rel.get('assets', []) if a['name'].endswith('mingw64.zip')]
        if not aktiv: raise SystemExit('XATO (THPDF): qpdf Windows arxivi topilmadi: ' + ', '.join(a['name'] for a in rel.get('assets', [])))
        dat = urllib.request.urlopen(urllib.request.Request(aktiv[0]['browser_download_url'], headers={'User-Agent': 'thehisobchi-office'}), timeout=300).read()
    z = zipfile.ZipFile(io.BytesIO(dat))
    exe = [n for n in z.namelist() if n.lower().endswith('/bin/qpdf.exe')]
    if not exe: raise SystemExit('XATO (THPDF): arxivda bin/qpdf.exe yoq')
    bin_ = exe[0][:-len('qpdf.exe')]
    os.makedirs(D, exist_ok=True); n = 0
    for nom in z.namelist():
        asos = nom.rsplit('/', 1)[-1]
        if nom.startswith(bin_) and asos.lower().endswith(('.exe', '.dll')) and '/' not in nom[len(bin_):]:
            with z.open(nom) as f, open(os.path.join(D, asos), 'wb') as g: shutil.copyfileobj(f, g); n += 1
        elif asos.upper().startswith(('LICENSE', 'NOTICE')) and nom.count('/') <= 2 or nom.endswith('/manual-html/license.html'):
            with z.open(nom) as f, open(os.path.join(D, 'qpdf-' + asos), 'wb') as g: shutil.copyfileobj(f, g)
    return '%s (%s, %d fayl)' % (aktiv[0]['name'], QPDF_VER, n)

def qoy(COOL):
    import json
    js = JS.replace('@@IKON@@', json.dumps(IKON)).replace('@@LOGO@@', json.dumps(LOGO))
    return js, CSS, {'oyna': 1, 'qpdf ' + qpdf_qoy(COOL): 1}
