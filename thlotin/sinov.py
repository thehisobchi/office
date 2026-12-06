from thlotin import kril_lotin as KL, lotin_kril as LK
ok = 0; xato = []
def t(a, b, f, **kw):
    global ok
    r = f(a, **kw)
    if r == b: ok += 1
    else: xato.append((a, b, r))
# kirill -> lotin (rasmiy)
for a, b in [
 ('Ўзбекистон Республикаси', 'O‘zbekiston Respublikasi'),
 ('Ташкилот раҳбари', 'Tashkilot rahbari'),
 ('ЕР ВА ЕЛКА', 'YER VA YELKA'), ('Ер', 'Yer'), ('поезд', 'poyezd'), ('шаҳар', 'shahar'),
 ('Шартнома', 'Shartnoma'), ('ШАРТНОМА', 'SHARTNOMA'), ('Чорвоқ', 'Chorvoq'), ('ЧОРВОҚ', 'CHORVOQ'),
 ('маъно', 'ma’no'), ('мўъжиза', 'mo‘jiza'), ('цирк', 'sirk'), ('лицей', 'litsey'), ('доцент', 'dotsent'),
 ('концерт', 'konsert'), ('ғалаба', 'g‘alaba'), ('Ғалаба', 'G‘alaba'), ('ҒАЛАБА', 'G‘ALABA'),
 ('ёз', 'yoz'), ('Юлдуз', 'Yulduz'), ('Яшнобод', 'Yashnobod'), ('шёт', 'shyot'), ('объект', 'obyekt'),
 ('съезд', 'syezd'), ('Ҳисоб-фактура № 15, 2026 йил', 'Hisob-faktura № 15, 2026 yil'),
 ('Эркин шаклдаги ҳужжат', 'Erkin shakldagi hujjat'), ('ижро варақаси', 'ijro varaqasi'),
 ('Ўқитувчи', 'O‘qituvchi'), ('Ш.М.Мирзаев', 'Sh.M.Mirzayev'), ('бўлим', 'bo‘lim'), ('қўшимча', 'qo‘shimcha'),
]: t(a, b, KL)
# kirill -> lotin (yangi alifbo)
for a, b in [('Ўзбекистон', 'Özbekiston'), ('шартнома', 'şartnoma'), ('Чорвоқ', 'Çorvoq'), ('ғалаба', 'ğalaba'), ('ШАРТНОМА', 'ŞARTNOMA')]:
    t(a, b, KL, alifbo='yangi')
# lotin -> kirill
for a, b in [
 ('O‘zbekiston Respublikasi', 'Ўзбекистон Республикаси'), ("O'zbekiston", 'Ўзбекистон'), ('Oʻzbekiston', 'Ўзбекистон'),
 ('Yer', 'Ер'), ('poyezd', 'поезд'), ('Erkin', 'Эркин'), ('ekspert', 'эксперт'), ('shahar', 'шаҳар'), ('SHARTNOMA', 'ШАРТНОМА'),
 ('ma’no', 'маъно'), ("ma'no", 'маъно'), ('g‘alaba', 'ғалаба'), ('Chorvoq', 'Чорвоқ'), ('litsey', 'лицей'), ('yoz', 'ёз'),
 ('Yulduz', 'Юлдуз'), ('Yashnobod', 'Яшнобод'), ('Özbekiston', 'Ўзбекистон'), ('şartnoma', 'шартнома'), ('Çorvoq', 'Чорвоқ'),
 ('Hisob-faktura № 15', 'Ҳисоб-фактура № 15'), ('maktab', 'мактаб'), ('xodim', 'ходим'), ('qo‘shimcha', 'қўшимча'),
]: t(a, b, LK)
# ikki tomonga va qaytib (kirill -> lotin -> kirill)
for a in ['Ўзбекистон Республикаси Солиқ кодекси', 'Маъсулияти чекланган жамият', 'Шартнома тузилди', 'Ёзма хулоса', 'Юридик манзил']:
    t(a, a, lambda x: LK(KL(x)))
print('OK', ok, 'XATO', len(xato))
for x in xato: print('  ', x)
