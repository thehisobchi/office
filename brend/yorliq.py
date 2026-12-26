# THE HISOBCHI Office — alohida yorliqlar uchun: dastur "--new=writer|calc|impress" parametri bilan
# ishga tushsa, bosh sahifa o'rniga darhol shu turdagi yangi bo'sh hujjat ochiladi.
# Ishlatish:  python yorliq.py <CODA.cpp yo'li>
import re, sys, os, subprocess
p = sys.argv[1]

# THPDF (thpdf_kod.py) shu skriptdan keyin, CODA.cpp ga qo'shiladi (yig'ish oqimi o'zgarmaydi)
def thpdf_qosh():
    subprocess.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thpdf_kod.py'), p])
t = open(p, encoding='utf-8').read()

# ---------- Yangilanish: dastur ichidagi "Yangilash" tugmasi yangi o'rnatuvchini yuklab, ishga tushiradi ----------
# Manzil kod ichida qat'iy yozilgan: sahifadan kelgan xabar faqat "boshla" degan buyruq, manzilni o'zgartira olmaydi.
YANGILA = r"""
#include <urlmon.h>
#pragma comment(lib, "urlmon.lib")
// THE HISOBCHI: yangi o'rnatuvchini vaqtinchalik papkaga yuklab, ishga tushiradi; yuklab bo'lmasa brauzerda ochadi.
static void thYangila()
{
    static std::atomic<bool> ishda{ false };
    if (ishda.exchange(true))
        return;
    std::thread([]() {
        const std::wstring manzil = L"https://github.com/thehisobchi/office/releases/latest/download/THE-HISOBCHI-Office.exe";
        const std::wstring yangisi = manzil + L"?t=" + std::to_wstring(GetTickCount64());
        wchar_t tmp[MAX_PATH + 1] = { 0 };
        std::wstring fayl;
        if (GetTempPathW(MAX_PATH, tmp) > 0)
            fayl = std::wstring(tmp) + L"THE-HISOBCHI-Office-yangi.exe";
        if (!fayl.empty() && URLDownloadToFileW(nullptr, yangisi.c_str(), fayl.c_str(), 0, nullptr) == S_OK)
        {
            // 26.12.2026: o'rnatuvchi ochiq dasturni o'zi yopa olmay, «Попробовать снова» oynasida to'xtab qolar edi.
            // Endi o'rnatuvchi 7 soniyadan keyin boshlanadi, dastur esa shu orada o'zi yopiladi (saqlanmagan hujjat bo'lsa so'raydi).
            // 27.12.2026 da 1.0.45→1.0.46 va 1.0.46→1.0.48 yangilanishlarida sinalgan: to'xtamaydi, dastur o'zi qayta ochiladi.
            // (1.0.48 da o'rnatuvchi kutmasdan ochilar edi — u usul sinalmagan, shu sababli sinalgan usul qaytarildi.)
            const std::wstring buyruq = L"/c ping -n 8 127.0.0.1 >nul & start \"\" \"" + fayl + L"\" /SILENT /CLOSEAPPLICATIONS /NOCANCEL";
            ShellExecuteW(nullptr, L"open", L"cmd.exe", buyruq.c_str(), nullptr, SW_HIDE);
            EnumWindows([](HWND h, LPARAM pid) -> BOOL {
                DWORD w = 0;
                GetWindowThreadProcessId(h, &w);
                if (w == static_cast<DWORD>(pid) && IsWindowVisible(h) && GetWindow(h, GW_OWNER) == nullptr)
                    PostMessageW(h, WM_CLOSE, 0, 0);
                return TRUE;
            }, static_cast<LPARAM>(GetCurrentProcessId()));
        }
        else
            ShellExecuteW(nullptr, L"open", manzil.c_str(), nullptr, nullptr, SW_SHOWNORMAL);
        ishda = false;
    }).detach();
}
"""
def yangila_qosh():
    global t
    if 'thYangila' in t: print('yangila: allaqachon qo\'shilgan'); return
    a = '#include "windows.hpp"\n'
    if t.count(a) != 1: sys.exit('XATO (yangila): windows.hpp qatori %d marta topildi' % t.count(a))
    t = t.replace(a, a + YANGILA, 1)
    b = 'else if (s == L"LICENSE")'
    if t.count(b) != 1: sys.exit('XATO (yangila): LICENSE xabari joyi %d marta topildi' % t.count(b))
    t = t.replace(b, 'else if (s == L"THYANGILA")\n        {\n            thYangila();\n        }\n        ' + b, 1)
    print('yangila: THYANGILA xabari qo\'shildi')
yangila_qosh()

# ---------- Vazifalar paneli: THDocs, THSheets, THSlides alohida guruh va o'z belgisi bilan (07.12.2026) ----------
# Har turdagi hujjat o'z oynasiga tushadi; oynaga Windows guruhlash identifikatori (AppUserModelID) va o'z belgisi beriladi.
# Yorliqlarda ham xuddi shu identifikator (ornatuvchi.iss). Manba kutilganidan farq qilsa, bu qism qo'yilmaydi va jurnalga yoziladi.
VAZIFA = r"""
#include <shellapi.h>
#include <shobjidl.h>
#include <propkey.h>
#include <propvarutil.h>
#pragma comment(lib, "propsys.lib")
"""
VAZIFA_FN = r"""// THE HISOBCHI: hujjat turi fayl kengaytmasidan: 1 THDocs, 2 THSheets, 3 THSlides, 0 boshqa.
static int thKindOfUri(const std::string& uri)
{
    std::string u = uri;
    const auto q = u.find_first_of("?#");
    if (q != std::string::npos)
        u = u.substr(0, q);
    const auto d = u.find_last_of('.');
    if (d == std::string::npos)
        return 0;
    std::string e = u.substr(d + 1);
    for (auto& c : e)
        c = static_cast<char>(tolower(static_cast<unsigned char>(c)));
    static const char* const docs[] = { "odt", "ott", "fodt", "docx", "docm", "dotx", "dotm", "doc", "dot", "rtf", "txt", "wpd", "sxw", "odm", "htm", "html" };
    static const char* const sheets[] = { "ods", "ots", "fods", "xlsx", "xlsm", "xltx", "xltm", "xls", "xlt", "xlsb", "csv", "tsv", "sxc", "dbf" };
    static const char* const slides[] = { "odp", "otp", "fodp", "pptx", "pptm", "potx", "potm", "ppt", "pot", "pps", "ppsx", "sxi" };
    for (const char* x : docs)
        if (e == x)
            return 1;
    for (const char* x : sheets)
        if (e == x)
            return 2;
    for (const char* x : slides)
        if (e == x)
            return 3;
    return 0;
}

static std::map<int, HWND> thKindWindows;
static std::map<HWND, int> thWindowKinds;

// Oynani vazifalar panelida o'z guruhiga (THDocs / THSheets / THSlides) o'tkazadi va unga o'sha dastur belgisini beradi.
static void thMarkWindow(HWND hWnd, int kind)
{
    static const wchar_t* const sfx[] = { L"", L".Docs", L".Sheets", L".Slides" };
    static const wchar_t* const nom[] = { L"", L"THDocs", L"THSheets", L"THSlides" };
    static const wchar_t* const arg[] = { L"", L"--new=writer", L"--new=calc", L"--new=impress" };
    if (!hWnd || kind < 1 || kind > 3)
        return;
    thKindWindows[kind] = hWnd;
    thWindowKinds[hWnd] = kind;
    wchar_t exe[MAX_PATH + 1] = { 0 };
    GetModuleFileNameW(nullptr, exe, MAX_PATH);
    std::wstring dir(exe);
    dir = dir.substr(0, dir.find_last_of(L'\\'));
    const std::wstring ico = dir.substr(0, dir.find_last_of(L'\\')) + L"\\belgi\\" + nom[kind] + L".ico";
    IPropertyStore* ps = nullptr;
    if (SUCCEEDED(SHGetPropertyStoreForWindow(hWnd, IID_PPV_ARGS(&ps))) && ps)
    {
        std::wstring asos = L"THE HISOBCHI.THE HISOBCHI Office";
        PWSTR joriy = nullptr;
        if (SUCCEEDED(GetCurrentProcessExplicitAppUserModelID(&joriy)) && joriy)
        {
            asos = joriy;
            CoTaskMemFree(joriy);
        }
        const std::wstring id = asos + sfx[kind];
        const std::wstring cmd = L"\"" + std::wstring(exe) + L"\" " + arg[kind];
        const std::wstring ir = ico + L",0";
        PROPVARIANT v;
        if (SUCCEEDED(InitPropVariantFromString(cmd.c_str(), &v)))
        {
            ps->SetValue(PKEY_AppUserModel_RelaunchCommand, v);
            PropVariantClear(&v);
        }
        if (SUCCEEDED(InitPropVariantFromString(nom[kind], &v)))
        {
            ps->SetValue(PKEY_AppUserModel_RelaunchDisplayNameResource, v);
            PropVariantClear(&v);
        }
        if (SUCCEEDED(InitPropVariantFromString(ir.c_str(), &v)))
        {
            ps->SetValue(PKEY_AppUserModel_RelaunchIconResource, v);
            PropVariantClear(&v);
        }
        if (SUCCEEDED(InitPropVariantFromString(id.c_str(), &v)))
        {
            ps->SetValue(PKEY_AppUserModel_ID, v);
            PropVariantClear(&v);
        }
        ps->Commit();
        ps->Release();
    }
    const HICON big = static_cast<HICON>(LoadImageW(nullptr, ico.c_str(), IMAGE_ICON, GetSystemMetrics(SM_CXICON), GetSystemMetrics(SM_CYICON), LR_LOADFROMFILE));
    const HICON ikon2 = static_cast<HICON>(LoadImageW(nullptr, ico.c_str(), IMAGE_ICON, GetSystemMetrics(SM_CXSMICON), GetSystemMetrics(SM_CYSMICON), LR_LOADFROMFILE));
    if (big)
        SendMessageW(hWnd, WM_SETICON, ICON_BIG, reinterpret_cast<LPARAM>(big));
    if (ikon2)
        SendMessageW(hWnd, WM_SETICON, ICON_SMALL, reinterpret_cast<LPARAM>(ikon2));
}

static WindowState& getOrCreateTabbedWindow();
static WindowState& createTabbedWindow(const POINT* titleBarPoint);
static WindowState* findWindow(HWND hWnd);
static DocumentTab* findTab(int tabId);

// Yangi ochilayotgan hujjat o'z turidagi oynaga tushadi: THDocs hujjatlari bir oynada, THSheets boshqasida, THSlides uchinchisida.
static WindowState& thTabbedWindowFor(const std::string& uri, DocumentMode mode)
{
    const int kind = (mode == DocumentMode::STARTER || mode == DocumentMode::WELCOME) ? 0 : thKindOfUri(uri);
    if (kind == 0)
        return getOrCreateTabbedWindow();
    const auto it = thKindWindows.find(kind);
    if (it != thKindWindows.end())
    {
        WindowState* w = findWindow(it->second);
        const auto k = thWindowKinds.find(it->second);
        if (w && w->isTabbed && !w->isFullScreen && k != thWindowKinds.end() && k->second == kind)
        {
            tabbedWindow = w->hWnd;
            return *w;
        }
    }
    // Faqat bosh sahifa ochiq turgan, hali turga ega bo'lmagan oyna shu turga o'tadi (yangi oyna ochilmaydi).
    WindowState* cur = findWindow(tabbedWindow);
    if (cur && cur->isTabbed && !cur->isFullScreen && thWindowKinds.find(cur->hWnd) == thWindowKinds.end())
    {
        bool faqatBosh = true;
        for (int tabId : cur->tabIds)
        {
            const DocumentTab* t = findTab(tabId);
            if (t && t->mode != DocumentMode::STARTER)
                faqatBosh = false;
        }
        if (faqatBosh)
        {
            thMarkWindow(cur->hWnd, kind);
            return *cur;
        }
    }
    WindowState& w = createTabbedWindow(nullptr);
    thMarkWindow(w.hWnd, kind);
    return w;
}

"""
def vazifa_qosh():
    global t
    if 'thTabbedWindowFor' in t:
        print('vazifa: allaqachon qo\'shilgan'); return True
    a = '#include "windows.hpp"\n'
    b = re.search(r'\nstatic HWND tabbedWindow = 0;\n', t)
    c = 'tabbedTarget ? tabbedTarget : &getOrCreateTabbedWindow()'
    kerak = [('windows.hpp', t.count(a) == 1), ('tabbedWindow e\'loni', bool(b)), ('getOrCreateTabbedWindow', 'static WindowState& getOrCreateTabbedWindow()' in t), ('openCOOLWindow chaqiruvi', t.count(c) == 1),
             ('createTabbedWindow(const POINT* titleBarPoint = nullptr)', 'static WindowState& createTabbedWindow(const POINT* titleBarPoint = nullptr)' in t),
             ('DocumentMode::STARTER', 'DocumentMode::STARTER' in t), ('DocumentMode::WELCOME', 'DocumentMode::WELCOME' in t), ('isFullScreen', 'isFullScreen' in t), ('tabIds', 'tabIds' in t), 
             ('isTabbed', '.isTabbed' in t or '->isTabbed' in t), ('findTab', 'static DocumentTab* findTab(int tabId)' in t)]
    yoq = [n for n, ok in kerak if not ok]
    if yoq:
        print('VAZIFA PANELI QO\'YILMADI — manbada topilmadi: ' + ', '.join(yoq))
        i = t.find('tabbedWindow'); print(t[max(0, i - 600): i + 900] if i >= 0 else '(getOrCreateTabbedWindow yo\'q)')
        return False
    t = t.replace(a, a + VAZIFA, 1)
    b = re.search(r'\nstatic HWND tabbedWindow = 0;\n', t)   # qo'shimcha #include lardan keyin o'rin qayta topiladi (07.12.2026: eski o'rin siljib, kod funksiya ichiga tushgan edi)
    i = b.end()
    t = t[:i] + VAZIFA_FN + t[i:]
    t = t.replace(c, 'tabbedTarget ? tabbedTarget : &thTabbedWindowFor(filenameAndUri.uri, mode)', 1)
    print('vazifa: hujjat turlari alohida oynada va vazifalar panelida alohida guruhda')
    return True
VAZIFA_OK = vazifa_qosh()
if 'thResolveArg' in t:
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print('yorliq: allaqachon qo\'shilgan'); thpdf_qosh(); sys.exit(0)

YORDAMCHI = r'''// THE HISOBCHI: "--new=writer|calc|impress" -> yangi bo'sh hujjat nusxasining yo'li; boshqa parametr -> o'zi.
static std::wstring thResolveArg(const wchar_t* arg)
{
    const std::wstring a(arg);
    if (a.rfind(L"--new=", 0) != 0)
        return a;
    const std::wstring kind = a.substr(6);
    DocumentType type;
    if (kind == L"writer")
        type = DocumentType::TEXT;
    else if (kind == L"calc")
        type = DocumentType::SPREADSHEET;
    else if (kind == L"impress")
        type = DocumentType::PRESENTATION;
    else
        return std::wstring();
    return new_document(type, std::string(), std::string());
}

'''
def bir(pat, rep, nom):
    global t
    t, c = re.subn(pat, rep, t, count=0, flags=re.S)
    if c != 1: sys.exit('XATO (yorliq): "%s" joyi %d marta topildi' % (nom, c))

bir(r'(static bool hasDocumentArguments\(\))', lambda m: YORDAMCHI + m.group(1), 'hasDocumentArguments')
bir(r'uris \+= pathToURI\(Poco::Path\(Util::wide_string_to_string\(__wargv\[i\]\)\)\) \+ \' \';',
    lambda m: '{\n            const std::wstring thArg = thResolveArg(__wargv[i]);\n            if (!thArg.empty())\n                uris += pathToURI(Poco::Path(Util::wide_string_to_string(thArg))) + \' \';\n        }',
    'ikkinchi nusxa')
bir(r'auto path = Poco::Path\(Util::wide_string_to_string\(__wargv\[i\]\)\);(\s*)filenamesAndUrisToOpen\.push_back\(\{ path\.getFileName\(\), pathToURI\(path\) \}\);(\s*\}\s*)\}',
    lambda m: 'const std::wstring thArg = thResolveArg(__wargv[i]);' + m.group(1) + 'if (thArg.empty())' + m.group(1) + '    continue;' + m.group(1)
              + 'auto path = Poco::Path(Util::wide_string_to_string(thArg));' + m.group(1)
              + 'filenamesAndUrisToOpen.push_back({ path.getFileName(), pathToURI(path) });' + m.group(2)
              + '    if (filenamesAndUrisToOpen.empty())\n            mode = DocumentMode::STARTER;\n    }',
    'birinchi nusxa')
# ---------- Yangi hujjat nomi (26.12.2026): «TextDocument (3).odt» o'rniga dastur tilidagi nom ----------
# Sahifa yangi bo'sh hujjat so'raganda nomni o'zi yuboradi (basename), lekin manba uni inglizcha andoza nomi bilan almashtirib
# qo'yar edi. Endi yuborilgan nom saqlanadi; nom kelmasa (yorliqdan «--new»), Windows tiliga qarab beriladi.
# Manba kutilganidan farq qilsa, bu qism qo'yilmaydi va jurnalga yoziladi (yig'ish to'xtamaydi).
def _x(s): return ''.join('\\x%02X' % b for b in s.encode('utf-8'))
NOM_FN = ('// THE HISOBCHI: yangi bo\'sh hujjatning standart nomi (uz, ru, en).\n'
    'static std::string thYangiNom(DocumentType type)\n{\n'
    '    const bool uz = uiLanguage.rfind("uz", 0) == 0;\n    const bool ru = uiLanguage.rfind("ru", 0) == 0;\n'
    '    switch (type)\n    {\n'
    '        case DocumentType::TEXT: return uz ? "Hujjat" : ru ? "%s" : "Document";\n'
    '        case DocumentType::SPREADSHEET: return uz ? "Jadval" : ru ? "%s" : "Spreadsheet";\n'
    '        case DocumentType::PRESENTATION: return uz ? "Taqdimot" : ru ? "%s" : "Presentation";\n'
    '        default: return uz ? "%s" : ru ? "%s" : "Drawing";\n'
    '    }\n}\n\n') % (_x('Документ'), _x('Таблица'), _x('Презентация'), _x('Çizma'), _x('Рисунок'))
_a = 'static std::wstring new_document(DocumentType type,'
_b = '        basename = Util::wide_string_to_string(templateBasename);\n'
if t.count(_a) == 1 and t.count(_b) == 1 and 'static std::string uiLanguage' in t and t.index('static std::string uiLanguage') < t.index(_a):
    t = t.replace(_a, NOM_FN + _a, 1)
    t = t.replace(_b, '        if (basename.empty() || basename == "Untitled")\n            basename = thYangiNom(type);\n', 1)
    print('yangi hujjat nomi: dastur tilida')
else:
    print('OGOHLANTIRISH: yangi hujjat nomi qismi qo\'yilmadi (manba o\'zgargan): %d, %d' % (t.count(_a), t.count(_b)))


open(p, 'w', encoding='utf-8', newline='').write(t)
print('yorliq: --new parametri qo\'shildi')
thpdf_qosh()
