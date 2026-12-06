# -*- coding: utf-8 -*-
"""THLotin — o'zbek matnini kirilldan lotinga va lotindan kirillga o'girish yadrosi.

Qoidalar O'zbekiston Respublikasining lotin yozuviga asoslangan alifbosi (1995) va uning imlo qoidalari bo'yicha:
  е  — so'z boshida, unli, ъ va ь dan keyin "ye", qolgan joyda "e";
  ц  — so'z boshida va undoshdan keyin "s", unlidan keyin "ts";
  ъ  — tutuq belgisi (’), ь — tushib qoladi; щ — "sh".
alifbo="rasmiy" — o‘, g‘, sh, ch;  alifbo="yangi" — ö, ğ, ş, ç.
"""
import re

UNLI_K = set('аеёиоуўэюяАЕЁИОУЎЭЮЯ')
UNLI_L = set('aeiouAEIOUöÖ')
OKINA, TUTUQ = '‘', '’'   # o‘ g‘ uchun ‘, tutuq belgisi uchun ’

_ODDIY = {
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'ж': 'j', 'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k',
    'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f',
    'х': 'x', 'қ': 'q', 'ҳ': 'h', 'э': 'e', 'ё': 'yo', 'ю': 'yu', 'я': 'ya', 'ч': 'ch', 'ш': 'sh', 'щ': 'sh',
    'ў': 'o' + OKINA, 'ғ': 'g' + OKINA, 'ъ': TUTUQ, 'ь': '',
}
_YANGI = {'o' + OKINA: 'ö', 'g' + OKINA: 'ğ', 'sh': 'ş', 'ch': 'ç'}


def _katta(soz_harf, oldingi, keyingi):
    """Katta harf qanday yozilishi: SH (hammasi katta so'z ichida) yoki Sh."""
    return (oldingi is not None and oldingi.isupper()) or (keyingi is not None and keyingi.isupper())


def kril_lotin(matn, alifbo='rasmiy'):
    natija = []
    n = len(matn)
    for i, h in enumerate(matn):
        k = h.lower()
        oldingi = matn[i - 1] if i > 0 else None
        keyingi = matn[i + 1] if i + 1 < n else None
        soz_boshi = oldingi is None or not oldingi.isalpha()
        if k == 'е':
            l = 'ye' if (soz_boshi or oldingi in UNLI_K or (oldingi or '').lower() in 'ъь') else 'e'
        elif k == 'ц':
            l = 'ts' if (not soz_boshi and oldingi in UNLI_K) else 's'
        elif k == 'ъ' and ((keyingi or '').lower() in 'еёюя' or (oldingi or '').lower() == 'ў'):
            l = ''                                # объект -> obyekt, мўъжиза -> mo‘jiza
        elif k in _ODDIY:
            l = _ODDIY[k]
        else:
            natija.append(h); continue
        if alifbo == 'yangi':
            l = _YANGI.get(l, l)
        if h.isupper() and l:
            if len(l) > 1 and l[1].isalpha() and not _katta(h, oldingi if (oldingi or '').isalpha() else None,
                                                             keyingi if (keyingi or '').isalpha() else None):
                l = l[0].upper() + l[1:]          # Sh, Ch, Ye, Yo — so'z boshida yoki yolg'iz katta harf
            else:
                l = l.upper() if l[-1] != OKINA else l[0].upper() + l[1:]   # SH; O‘ (belgi o'zgarmaydi)
        natija.append(l)
    return ''.join(natija)


# ---- lotindan kirillga
_APOS = "'‘’ʻʼ`´"
_L2K = [  # uzunidan qisqasiga qarab
    ('shch', 'щ'), ('yo', 'ё'), ('yu', 'ю'), ('ya', 'я'), ('ye', 'е'), ('sh', 'ш'), ('ch', 'ч'),
    ('ş', 'ш'), ('ç', 'ч'), ('ö', 'ў'), ('ğ', 'ғ'),
    ('a', 'а'), ('b', 'б'), ('d', 'д'), ('e', 'е'), ('f', 'ф'), ('g', 'г'), ('h', 'ҳ'), ('i', 'и'), ('j', 'ж'),
    ('k', 'к'), ('l', 'л'), ('m', 'м'), ('n', 'н'), ('o', 'о'), ('p', 'п'), ('q', 'қ'), ('r', 'р'), ('s', 'с'),
    ('t', 'т'), ('u', 'у'), ('v', 'в'), ('x', 'х'), ('y', 'й'), ('z', 'з'), ('c', 'с'), ('w', 'в'),
]


def lotin_kril(matn):
    natija = []
    i, n = 0, len(matn)
    while i < n:
        h = matn[i]
        k = h.lower()
        oldingi = matn[i - 1] if i > 0 else None
        soz_boshi = oldingi is None or not (oldingi.isalpha() or oldingi in _APOS)
        # o‘ va g‘ (har xil tutuq belgilari bilan)
        if k in 'og' and i + 1 < n and matn[i + 1] in _APOS:
            c = 'ў' if k == 'o' else 'ғ'
            natija.append(c.upper() if h.isupper() else c); i += 2; continue
        # tutuq belgisi (ma’no -> маъно)
        if h in _APOS and oldingi is not None and oldingi.isalpha():
            natija.append('Ъ' if oldingi.isupper() and i + 1 < n and matn[i + 1].isupper() else 'ъ'); i += 1; continue
        # s’h, s'h -> сҳ (Is’hoq) yuqorida tutuq bilan hal bo'ladi; e so'z boshida -> э
        if k == 'e':
            c = 'э' if soz_boshi else 'е'
            natija.append(c.upper() if h.isupper() else c); i += 1; continue
        # ts unlidan keyin -> ц
        if k == 't' and i + 1 < n and matn[i + 1].lower() == 's' and oldingi is not None and oldingi in UNLI_L and \
                not (i + 2 < n and matn[i + 2].lower() == 'h'):
            natija.append('Ц' if h.isupper() else 'ц'); i += 2; continue
        topildi = False
        for lat, kir in _L2K:
            bo = matn[i:i + len(lat)]
            if bo.lower() == lat:
                c = kir.upper() if bo[0].isupper() else kir
                natija.append(c); i += len(lat); topildi = True; break
        if not topildi:
            natija.append(h); i += 1
    return ''.join(natija)
