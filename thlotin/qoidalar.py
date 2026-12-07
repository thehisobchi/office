# -*- coding: utf-8 -*-
"""THLotin qoidalari — Office'dagi «Topish va almashtirish» (regex, hammasini almashtirish) uchun tartiblangan ro'yxat.
Har qoida: (izlanadigan regex, almashtiriladigan matn). Tartib muhim: avval atrofiga qarab o'qiladigan harflar
(е, ц, ъ, katta Ш/Ч/Ё/Ю/Я), keyin oddiy harflar. Natija kirill harflari qayta ushlanmaydi, chunki lotinga aylanadi."""
import json
OK, TQ = '‘', '’'
VU, VL = 'АЕЁИОУЎЭЮЯ', 'аеёиоуўэюя'
V = VU + VL

def kril_lotin(alifbo='rasmiy'):
    Y = alifbo == 'yangi'
    sh, ch = ('ş', 'ç') if Y else ('sh', 'ch')
    R = []
    # е — so'z boshida, unli / ъ / ь dan keyin "ye"
    R += [(r'(?<!\p{L})Е(?=\p{Lu})', 'YE'), (r'(?<!\p{L})Е', 'Ye'), (r'(?<!\p{L})е', 'ye'),
          (r'(?<=[' + VU + 'ЪЬ])Е', 'YE'), (r'(?<=[' + VL + 'ъь])Е', 'Ye'), (r'(?<=[' + V + 'ъьЪЬ])е', 'ye'),
          ('Е', 'E'), ('е', 'e')]
    # ц — unlidan keyin "ts", qolgan joyda "s"
    R += [(r'(?<=[' + VU + '])Ц', 'TS'), (r'(?<=[' + V + '])Ц', 'Ts'), (r'(?<=[' + V + '])ц', 'ts'), ('Ц', 'S'), ('ц', 's')]
    # ъ — ye/yo/yu/ya oldidan va ў dan keyin tushib qoladi, qolgan joyda tutuq belgisi
    R += [(r'[ъЪ](?=[ёюяЁЮЯyY])', ''), (r'(?<=[ўЎ])[ъЪ]', ''), ('[ъЪ]', TQ), ('[ьЬ]', '')]
    # ikki harfli katta harflar: SH (hammasi katta so'zda) yoki Sh
    for k, l in [('Ш', sh), ('Щ', sh), ('Ч', ch), ('Ё', 'yo'), ('Ю', 'yu'), ('Я', 'ya')]:
        if len(l) == 1:
            R += [(k, l.upper())]
        else:
            R += [(k + r'(?=\p{Lu})', l.upper()), (r'(?<=\p{Lu})' + k, l.upper()), (k, l[0].upper() + l[1:])]
    o_, g_ = ('ö', 'ğ') if Y else ('o' + OK, 'g' + OK)
    oddiy = {'ш': sh, 'щ': sh, 'ч': ch, 'ё': 'yo', 'ю': 'yu', 'я': 'ya', 'ў': o_, 'ғ': g_,
             'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'ж': 'j', 'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l',
             'м': 'm', 'н': 'n', 'о': 'o', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'x', 'қ': 'q',
             'ҳ': 'h', 'э': 'e'}
    for k, l in oddiy.items():
        R.append((k, l))
        if k.upper() not in 'ШЩЧЁЮЯ':
            R.append((k.upper(), l[0].upper() + l[1:]))
    return R

def lotin_kril():
    A = "'‘’ʻʼ`´"
    # 07.12.2026: (SH|Sh) kabi muqobilli ifoda Office'da bir paragrafda «Sh» bo'lsa «SH»ni o'tkazib yuborardi — alohida qoidalar
    R = [('o[' + A + ']', 'ў'), ('O[' + A + ']', 'Ў'), ('g[' + A + ']', 'ғ'), ('G[' + A + ']', 'Ғ'),
         (r'(?<=\p{Lu})[' + A + r'](?=\p{Lu})', 'Ъ'), (r'(?<=\p{L})[' + A + ']', 'ъ'),
         ('SH', 'Ш'), ('Sh', 'Ш'), ('sh', 'ш'), ('CH', 'Ч'), ('Ch', 'Ч'), ('ch', 'ч'), ('Ş', 'Ш'), ('ş', 'ш'), ('Ç', 'Ч'), ('ç', 'ч'),
         ('Ö', 'Ў'), ('ö', 'ў'), ('Ğ', 'Ғ'), ('ğ', 'ғ'),
         ('YO', 'Ё'), ('Yo', 'Ё'), ('yo', 'ё'), ('YU', 'Ю'), ('Yu', 'Ю'), ('yu', 'ю'), ('YA', 'Я'), ('Ya', 'Я'), ('ya', 'я'), ('YE', 'Е'), ('Ye', 'Е'), ('ye', 'е'),
         (r'(?<=[aeiouAEIOU])TS(?![Hh])', 'Ц'), (r'(?<=[aeiouAEIOU])ts(?!h)', 'ц'),
         (r'(?<!\p{L})E', 'Э'), (r'(?<!\p{L})e', 'э')]
    for l, k in zip('abdefghijklmnopqrstuvxyzcw', 'абдефгҳижклмнопқрстувхйзсв'):
        R += [(l, k), (l.upper(), k.upper())]
    return R

if __name__ == '__main__':
    json.dump({'kl': kril_lotin(), 'kl_yangi': kril_lotin('yangi'), 'lk': lotin_kril()}, open('qoidalar.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(kril_lotin()), len(kril_lotin('yangi')), len(lotin_kril()))
