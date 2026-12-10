# THE HISOBCHI Office — THPDF: dastur (CODA.cpp) tomoni.
# PDF bilan ishlash amallari (birlashtirish, ajratish, sahifalarni o'chirish, burish, tartib, rasmlardan PDF,
# hajmini kichraytirish, parol qo'yish va olib tashlash) sahifadan «THPDF {...}» chaqiruvi bilan bajariladi.
# Sahifalar bilan ishlash qpdf (Apache-2.0) orqali, rasmlardan PDF esa Windows WIC bilan (o'zimizning PDF yozuvchimiz).
# «--thpdf» parametri bilan ishga tushsa, bosh sahifada THPDF oynasi o'zi ochiladi.
# Ishlatish:  python thpdf_kod.py <CODA.cpp yo'li>   (yorliq.py dan KEYIN)
import re, sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
if 'thPdfCall' in t:
    print('thpdf: allaqachon qo\'shilgan'); sys.exit(0)

def xato(m): sys.exit('XATO (thpdf): ' + m)

BOSH = r'''
#include <wincodec.h>
#include <mutex>
#include <Poco/JSON/Object.h>
#pragma comment(lib, "windowscodecs.lib")
// THE HISOBCHI: THPDF «--thpdf» bilan ishga tushganini bildiradi (bosh sahifa THPDF oynasini ochadi).
static bool thPdfBoshla = false;
'''

FN = r'''
// ===================== THE HISOBCHI: THPDF =====================
// Sahifa yuborgan fayl yo'llari emas, faqat shu yerda oynadan tanlangan yoki yaratilgan yo'llar ishlatiladi.
static std::set<std::wstring> thPdfRuxsat;
static std::mutex thPdfMx;
static void thPdfQosh(const std::wstring& y);
static bool thPdfBor(const std::wstring& y);

static std::wstring thPdfKichik(std::wstring s)
{
    for (auto& c : s)
        c = static_cast<wchar_t>(towlower(c));
    return s;
}

static void thPdfQosh(const std::wstring& y) { std::lock_guard<std::mutex> l(thPdfMx); thPdfRuxsat.insert(thPdfKichik(y)); }
static bool thPdfBor(const std::wstring& y) { std::lock_guard<std::mutex> l(thPdfMx); return thPdfRuxsat.find(thPdfKichik(y)) != thPdfRuxsat.end(); }

static std::wstring thPdfQpdf()
{
    return Util::string_to_wide_string(app_installation_path) + L"..\\thpdf\\qpdf.exe";
}

static std::string thPdfU8(const std::wstring& w) { return Util::wide_string_to_string(w); }
static std::wstring thPdfW(const std::string& s) { return Util::string_to_wide_string(s); }

// qpdf ni yashirin ishga tushiradi; argumentlar vaqtinchalik @fayl orqali (parol buyruq qatorida ko'rinmaydi).
static int thPdfIshla(const std::vector<std::wstring>& args, std::string& chiqish)
{
    chiqish.clear();
    wchar_t tmp[MAX_PATH + 1] = { 0 };
    GetTempPathW(MAX_PATH, tmp);
    wchar_t argf[MAX_PATH + 1] = { 0 };
    if (!GetTempFileNameW(tmp, L"thp", 0, argf))
        return -1;
    {
        std::string matn;
        for (const auto& a : args)
            matn += thPdfU8(a) + "\n";
        FILE* f = _wfopen(argf, L"wb");
        if (!f)
            return -1;
        fwrite(matn.data(), 1, matn.size(), f);
        fclose(f);
    }
    SECURITY_ATTRIBUTES sa = { sizeof(sa), nullptr, TRUE };
    HANDLE rd = nullptr, wr = nullptr;
    if (!CreatePipe(&rd, &wr, &sa, 0))
    {
        DeleteFileW(argf);
        return -1;
    }
    SetHandleInformation(rd, HANDLE_FLAG_INHERIT, 0);
    STARTUPINFOW si = { sizeof(si) };
    si.dwFlags = STARTF_USESTDHANDLES;
    si.hStdOutput = wr;
    si.hStdError = wr;
    si.hStdInput = GetStdHandle(STD_INPUT_HANDLE);
    PROCESS_INFORMATION pi = {};
    std::wstring cmd = L"\"" + thPdfQpdf() + L"\" \"@" + std::wstring(argf) + L"\"";
    std::vector<wchar_t> buf(cmd.begin(), cmd.end());
    buf.push_back(0);
    const BOOL ok = CreateProcessW(nullptr, buf.data(), nullptr, nullptr, TRUE, CREATE_NO_WINDOW, nullptr, nullptr, &si, &pi);
    CloseHandle(wr);
    if (!ok)
    {
        CloseHandle(rd);
        DeleteFileW(argf);
        chiqish = "qpdf topilmadi";
        return -1;
    }
    char b[4096];
    DWORD n = 0;
    while (ReadFile(rd, b, sizeof(b), &n, nullptr) && n > 0)
        if (chiqish.size() < 65536)
            chiqish.append(b, n);
    WaitForSingleObject(pi.hProcess, 10 * 60 * 1000);
    DWORD code = 1;
    GetExitCodeProcess(pi.hProcess, &code);
    CloseHandle(pi.hProcess);
    CloseHandle(pi.hThread);
    CloseHandle(rd);
    DeleteFileW(argf);
    return static_cast<int>(code);
}

static long long thPdfHajm(const std::wstring& yol)
{
    WIN32_FILE_ATTRIBUTE_DATA a;
    if (!GetFileAttributesExW(yol.c_str(), GetFileExInfoStandard, &a))
        return -1;
    return (static_cast<long long>(a.nFileSizeHigh) << 32) | a.nFileSizeLow;
}

// Sahifalar soni: -1 — parol bilan himoyalangan, -2 — o'qib bo'lmadi.
static int thPdfSahifa(const std::wstring& yol, const std::wstring& parol = L"")
{
    std::vector<std::wstring> a;
    if (!parol.empty())
        a.push_back(L"--password=" + parol);
    a.push_back(L"--show-npages");
    a.push_back(yol);
    std::string o;
    const int rc = thPdfIshla(a, o);
    if (rc == 0 || rc == 3)
    {
        try { return std::stoi(o); } catch (...) { return -2; }
    }
    if (o.find("password") != std::string::npos)
        return -1;
    return -2;
}

static std::vector<std::wstring> thPdfTanla(HWND hWnd, bool rasm, bool kop)
{
    std::vector<std::wstring> r;
    IFileOpenDialog* d = nullptr;
    if (FAILED(CoCreateInstance(CLSID_FileOpenDialog, nullptr, CLSCTX_INPROC_SERVER, IID_PPV_ARGS(&d))) || !d)
        return r;
    const COMDLG_FILTERSPEC fp[] = { { L"PDF", L"*.pdf" } };
    const COMDLG_FILTERSPEC fr[] = { { L"JPG, PNG, BMP, TIFF, GIF", L"*.jpg;*.jpeg;*.png;*.bmp;*.tif;*.tiff;*.gif;*.heic;*.webp" } };
    d->SetFileTypes(1, rasm ? fr : fp);
    FILEOPENDIALOGOPTIONS o = 0;
    d->GetOptions(&o);
    d->SetOptions(o | FOS_FILEMUSTEXIST | FOS_FORCEFILESYSTEM | (kop ? FOS_ALLOWMULTISELECT : 0));
    if (SUCCEEDED(d->Show(hWnd)))
    {
        IShellItemArray* items = nullptr;
        if (SUCCEEDED(d->GetResults(&items)) && items)
        {
            DWORD n = 0;
            items->GetCount(&n);
            for (DWORD i = 0; i < n; i++)
            {
                IShellItem* it = nullptr;
                PWSTR y = nullptr;
                if (SUCCEEDED(items->GetItemAt(i, &it)) && it)
                {
                    if (SUCCEEDED(it->GetDisplayName(SIGDN_FILESYSPATH, &y)) && y)
                    {
                        r.push_back(y);
                        CoTaskMemFree(y);
                    }
                    it->Release();
                }
            }
            items->Release();
        }
    }
    d->Release();
    return r;
}

static std::wstring thPdfSaqla(HWND hWnd, const std::wstring& nom)
{
    std::wstring r;
    IFileSaveDialog* d = nullptr;
    if (FAILED(CoCreateInstance(CLSID_FileSaveDialog, nullptr, CLSCTX_INPROC_SERVER, IID_PPV_ARGS(&d))) || !d)
        return r;
    const COMDLG_FILTERSPEC fp[] = { { L"PDF", L"*.pdf" } };
    d->SetFileTypes(1, fp);
    d->SetDefaultExtension(L"pdf");
    FILEOPENDIALOGOPTIONS o = 0;
    d->GetOptions(&o);
    d->SetOptions(o | FOS_FORCEFILESYSTEM | FOS_OVERWRITEPROMPT | FOS_STRICTFILETYPES);
    if (!nom.empty())
        d->SetFileName(nom.c_str());
    if (SUCCEEDED(d->Show(hWnd)))
    {
        IShellItem* it = nullptr;
        PWSTR y = nullptr;
        if (SUCCEEDED(d->GetResult(&it)) && it)
        {
            if (SUCCEEDED(it->GetDisplayName(SIGDN_FILESYSPATH, &y)) && y)
            {
                r = y;
                CoTaskMemFree(y);
            }
            it->Release();
        }
    }
    d->Release();
    return r;
}

static std::wstring thPdfPapka(HWND hWnd)
{
    std::wstring r;
    IFileOpenDialog* d = nullptr;
    if (FAILED(CoCreateInstance(CLSID_FileOpenDialog, nullptr, CLSCTX_INPROC_SERVER, IID_PPV_ARGS(&d))) || !d)
        return r;
    FILEOPENDIALOGOPTIONS o = 0;
    d->GetOptions(&o);
    d->SetOptions(o | FOS_PICKFOLDERS | FOS_FORCEFILESYSTEM);
    if (SUCCEEDED(d->Show(hWnd)))
    {
        IShellItem* it = nullptr;
        PWSTR y = nullptr;
        if (SUCCEEDED(d->GetResult(&it)) && it)
        {
            if (SUCCEEDED(it->GetDisplayName(SIGDN_FILESYSPATH, &y)) && y)
            {
                r = y;
                CoTaskMemFree(y);
            }
            it->Release();
        }
    }
    d->Release();
    return r;
}

static std::wstring thPdfAsos(const std::wstring& yol)
{
    std::wstring n = yol.substr(yol.find_last_of(L"\\/") + 1);
    const auto d = n.find_last_of(L'.');
    return d == std::wstring::npos ? n : n.substr(0, d);
}

// Sahifa raqamlari: faqat raqam, vergul, tire va «z» (oxirgi sahifa).
static bool thPdfOraliqTogri(const std::wstring& s)
{
    if (s.empty() || s.size() > 2000)
        return false;
    for (wchar_t c : s)
        if (!(iswdigit(c) || c == L',' || c == L'-' || c == L'z'))
            return false;
    return true;
}

// ---- Rasmlardan PDF: har rasm WIC orqali JPEG ga o'giriladi (EXIF burilishi hisobga olinadi) va A4 sahifaga joylanadi.
struct ThPdfRasm { std::string jpeg; UINT w = 0, h = 0; };

static bool thPdfJpeg(IWICImagingFactory* wic, const std::wstring& yol, ThPdfRasm& r)
{
    IWICBitmapDecoder* dec = nullptr;
    if (FAILED(wic->CreateDecoderFromFilename(yol.c_str(), nullptr, GENERIC_READ, WICDecodeMetadataCacheOnLoad, &dec)) || !dec)
        return false;
    IWICBitmapFrameDecode* fr = nullptr;
    bool ok = false;
    if (SUCCEEDED(dec->GetFrame(0, &fr)) && fr)
    {
        IWICBitmapSource* src = fr;
        src->AddRef();
        // EXIF burilishi (telefon rasmlari)
        IWICMetadataQueryReader* q = nullptr;
        if (SUCCEEDED(fr->GetMetadataQueryReader(&q)) && q)
        {
            PROPVARIANT v;
            PropVariantInit(&v);
            if (SUCCEEDED(q->GetMetadataByName(L"/app1/ifd/{ushort=274}", &v)) && v.vt == VT_UI2)
            {
                WICBitmapTransformOptions tr = WICBitmapTransformRotate0;
                switch (v.uiVal)
                {
                    case 3: tr = WICBitmapTransformRotate180; break;
                    case 6: tr = WICBitmapTransformRotate90; break;
                    case 8: tr = WICBitmapTransformRotate270; break;
                    default: break;
                }
                IWICBitmapFlipRotator* rot = nullptr;
                if (tr != WICBitmapTransformRotate0 && SUCCEEDED(wic->CreateBitmapFlipRotator(&rot)) && rot)
                {
                    if (SUCCEEDED(rot->Initialize(src, tr)))
                    {
                        src->Release();
                        src = rot;
                    }
                    else
                        rot->Release();
                }
            }
            PropVariantClear(&v);
            q->Release();
        }
        IWICFormatConverter* cv = nullptr;
        if (SUCCEEDED(wic->CreateFormatConverter(&cv)) && cv &&
            SUCCEEDED(cv->Initialize(src, GUID_WICPixelFormat24bppBGR, WICBitmapDitherTypeNone, nullptr, 0.0, WICBitmapPaletteTypeCustom)))
        {
            cv->GetSize(&r.w, &r.h);
            IStream* st = nullptr;
            IWICBitmapEncoder* enc = nullptr;
            IWICBitmapFrameEncode* fe = nullptr;
            IPropertyBag2* pb = nullptr;
            if (SUCCEEDED(CreateStreamOnHGlobal(nullptr, TRUE, &st)) && st &&
                SUCCEEDED(wic->CreateEncoder(GUID_ContainerFormatJpeg, nullptr, &enc)) && enc &&
                SUCCEEDED(enc->Initialize(st, WICBitmapEncoderNoCache)) &&
                SUCCEEDED(enc->CreateNewFrame(&fe, &pb)) && fe)
            {
                if (pb)
                {
                    PROPBAG2 opt = {};
                    opt.pstrName = const_cast<LPOLESTR>(L"ImageQuality");
                    VARIANT val;
                    VariantInit(&val);
                    val.vt = VT_R4;
                    val.fltVal = 0.88f;
                    pb->Write(1, &opt, &val);
                }
                if (SUCCEEDED(fe->Initialize(pb)) && SUCCEEDED(fe->SetSize(r.w, r.h)))
                {
                    WICPixelFormatGUID pf = GUID_WICPixelFormat24bppBGR;
                    fe->SetPixelFormat(&pf);
                    if (SUCCEEDED(fe->WriteSource(cv, nullptr)) && SUCCEEDED(fe->Commit()) && SUCCEEDED(enc->Commit()))
                    {
                        HGLOBAL hg = nullptr;
                        if (SUCCEEDED(GetHGlobalFromStream(st, &hg)) && hg)
                        {
                            STATSTG ss = {};
                            st->Stat(&ss, STATFLAG_NONAME);
                            const void* m = GlobalLock(hg);
                            if (m)
                            {
                                r.jpeg.assign(static_cast<const char*>(m), static_cast<size_t>(ss.cbSize.QuadPart));
                                GlobalUnlock(hg);
                                ok = !r.jpeg.empty() && r.w > 0 && r.h > 0;
                            }
                        }
                    }
                }
            }
            if (pb) pb->Release();
            if (fe) fe->Release();
            if (enc) enc->Release();
            if (st) st->Release();
        }
        if (cv) cv->Release();
        src->Release();
        fr->Release();
    }
    dec->Release();
    return ok;
}

static bool thPdfRasmlardan(const std::vector<std::wstring>& rasmlar, const std::wstring& chiqish, std::string& xabar)
{
    IWICImagingFactory* wic = nullptr;
    if (FAILED(CoCreateInstance(CLSID_WICImagingFactory, nullptr, CLSCTX_INPROC_SERVER, IID_PPV_ARGS(&wic))) || !wic)
    {
        xabar = "WIC";
        return false;
    }
    std::vector<ThPdfRasm> rr;
    for (const auto& y : rasmlar)
    {
        ThPdfRasm r;
        if (!thPdfJpeg(wic, y, r))
        {
            wic->Release();
            xabar = "rasm:" + thPdfU8(y.substr(y.find_last_of(L"\\/") + 1));
            return false;
        }
        rr.push_back(std::move(r));
    }
    wic->Release();
    // PDF: 1 — katalog, 2 — sahifalar, keyin har rasm uchun 3 ta obyekt (sahifa, mazmun, rasm)
    std::string out = "%PDF-1.4\n%\xE2\xE3\xCF\xD3\n";
    std::vector<size_t> joy(3 + rr.size() * 3, 0);
    auto obj = [&](size_t n, const std::string& body) { joy[n] = out.size(); out += std::to_string(n) + " 0 obj\n" + body + "\nendobj\n"; };
    obj(1, "<< /Type /Catalog /Pages 2 0 R >>");
    std::string kids;
    for (size_t i = 0; i < rr.size(); i++)
        kids += std::to_string(3 + i * 3) + " 0 R ";
    obj(2, "<< /Type /Pages /Kids [" + kids + "] /Count " + std::to_string(rr.size()) + " >>");
    char num[256];
    for (size_t i = 0; i < rr.size(); i++)
    {
        const auto& r = rr[i];
        const bool yotiq = r.w > r.h;
        const double W = yotiq ? 841.89 : 595.28, H = yotiq ? 595.28 : 841.89, m = 0;   // A4, chetsiz
        const double kx = (W - 2 * m) / r.w, ky = (H - 2 * m) / r.h, k = kx < ky ? kx : ky;
        const double w = r.w * k, h = r.h * k, x = (W - w) / 2, y = (H - h) / 2;
        const size_t sp = 3 + i * 3, mz = sp + 1, im = sp + 2;
        snprintf(num, sizeof(num), "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.2f %.2f] /Resources << /XObject << /Im0 %zu 0 R >> >> /Contents %zu 0 R >>", W, H, im, mz);
        obj(sp, num);
        snprintf(num, sizeof(num), "q %.2f 0 0 %.2f %.2f %.2f cm /Im0 Do Q", w, h, x, y);
        const std::string c(num);
        obj(mz, "<< /Length " + std::to_string(c.size()) + " >>\nstream\n" + c + "\nendstream");
        joy[im] = out.size();
        out += std::to_string(im) + " 0 obj\n<< /Type /XObject /Subtype /Image /Width " + std::to_string(r.w) + " /Height " + std::to_string(r.h)
               + " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " + std::to_string(r.jpeg.size()) + " >>\nstream\n";
        out += r.jpeg;
        out += "\nendstream\nendobj\n";
    }
    const size_t xref = out.size();
    out += "xref\n0 " + std::to_string(joy.size()) + "\n0000000000 65535 f \n";
    for (size_t n = 1; n < joy.size(); n++)
    {
        snprintf(num, sizeof(num), "%010zu 00000 n \n", joy[n]);
        out += num;
    }
    out += "trailer\n<< /Size " + std::to_string(joy.size()) + " /Root 1 0 R >>\nstartxref\n" + std::to_string(xref) + "\n%%EOF\n";
    FILE* f = _wfopen(chiqish.c_str(), L"wb");
    if (!f)
    {
        xabar = "yozib bo'lmadi";
        return false;
    }
    const bool yozildi = fwrite(out.data(), 1, out.size(), f) == out.size();
    fclose(f);
    if (!yozildi)
        xabar = "yozib bo'lmadi";
    return yozildi;
}

static Poco::JSON::Object::Ptr thPdfFaylJson(const std::wstring& y)
{
    Poco::JSON::Object::Ptr o = new Poco::JSON::Object();
    o->set("yol", thPdfU8(y));
    o->set("nom", thPdfU8(y.substr(y.find_last_of(L"\\/") + 1)));
    o->set("hajm", static_cast<double>(thPdfHajm(y)));
    return o;
}

// Sahifadan: CALL <id> THPDF {"amal": ...}. Oyna (fayl tanlash, saqlash) shu yerda, og'ir ish alohida oqimda; javob postReplyToCall bilan.
static void thPdfCall(DocumentTab& data, int id, const std::wstring& ws)
{
    Poco::JSON::Object::Ptr q;
    Poco::JSON::Object::Ptr javob = new Poco::JSON::Object();
    if (!JsonUtil::parseJSON(thPdfU8(ws), q) || !q)
    {
        javob->set("xato", "so'rov");
        postReplyToCall(data.hWnd, data.tabId, id, javob);
        return;
    }
    const std::string amal = q->optValue<std::string>("amal", "");
    const HWND hWnd = data.hWnd;
    const int tabId = data.tabId;

    if (amal == "boshlash")
    {
        javob->set("ochilsin", thPdfBoshla);
        javob->set("qpdf", GetFileAttributesW(thPdfQpdf().c_str()) != INVALID_FILE_ATTRIBUTES);
        thPdfBoshla = false;
        postReplyToCall(hWnd, tabId, id, javob);
        return;
    }
    if (amal == "tanla")
    {
        const bool rasm = q->optValue<bool>("rasm", false);
        const auto fayllar = thPdfTanla(hWnd, rasm, q->optValue<bool>("kop", false));
        std::thread([fayllar, rasm, hWnd, tabId, id]() {
            CoInitializeEx(nullptr, COINIT_MULTITHREADED);
            Poco::JSON::Object::Ptr j = new Poco::JSON::Object();
            Poco::JSON::Array::Ptr arr = new Poco::JSON::Array();
            for (const auto& y : fayllar)
            {
                thPdfQosh(y);
                auto o = thPdfFaylJson(y);
                if (!rasm)
                    o->set("sahifa", thPdfSahifa(y));
                arr->add(o);
            }
            j->set("fayllar", arr);
            postReplyToCall(hWnd, tabId, id, j);
            CoUninitialize();
        }).detach();
        return;
    }
    if (amal == "och" || amal == "papka")
    {
        const std::wstring y = thPdfW(q->optValue<std::string>("yol", ""));
        if (y.empty() || !thPdfBor(y))
            javob->set("xato", "ruxsat");
        else if (amal == "och")
        {
            const auto path = Poco::Path(thPdfU8(y));
            filenamesAndUrisToOpen.push_back({ path.getFileName(), pathToURI(path) });
            load_next_document();
            javob->set("ok", true);
        }
        else
        {
            const std::wstring a = L"/select,\"" + y + L"\"";
            ShellExecuteW(nullptr, L"open", L"explorer.exe", a.c_str(), nullptr, SW_SHOWNORMAL);
            javob->set("ok", true);
        }
        postReplyToCall(hWnd, tabId, id, javob);
        return;
    }
    if (amal != "bajar")
    {
        javob->set("xato", "amal");
        postReplyToCall(hWnd, tabId, id, javob);
        return;
    }

    // ---- bajarish
    const std::string tur = q->optValue<std::string>("tur", "");
    std::vector<std::wstring> kirish;
    if (Poco::JSON::Array::Ptr a = q->getArray("fayllar"))
        for (size_t i = 0; i < a->size(); i++)
            kirish.push_back(thPdfW(a->getElement<std::string>(i)));
    for (const auto& y : kirish)
        if (!thPdfBor(y))
        {
            javob->set("xato", "ruxsat");
            postReplyToCall(hWnd, tabId, id, javob);
            return;
        }
    if (kirish.empty() || (tur != "birlashtir" && tur != "rasm" && kirish.size() != 1))
    {
        javob->set("xato", "fayl");
        postReplyToCall(hWnd, tabId, id, javob);
        return;
    }
    const std::wstring oraliq = thPdfW(q->optValue<std::string>("oraliq", ""));
    const std::wstring tartib = thPdfW(q->optValue<std::string>("tartib", ""));
    const std::wstring parol = thPdfW(q->optValue<std::string>("parol", ""));
    const int burchak = q->optValue<int>("burchak", 90);
    const std::string usul = q->optValue<std::string>("usul", "");
    if ((!oraliq.empty() && !thPdfOraliqTogri(oraliq)) || (!tartib.empty() && !thPdfOraliqTogri(tartib)) || parol.find(L'\n') != std::wstring::npos)
    {
        javob->set("xato", "qiymat");
        postReplyToCall(hWnd, tabId, id, javob);
        return;
    }
    const std::wstring nom = thPdfW(q->optValue<std::string>("nom", ""));
    std::wstring chiqish, papka;
    if (tur == "ajrat" && usul == "har")
        papka = thPdfPapka(hWnd);
    else
        chiqish = thPdfSaqla(hWnd, nom);
    if (chiqish.empty() && papka.empty())
    {
        javob->set("bekor", true);
        postReplyToCall(hWnd, tabId, id, javob);
        return;
    }
    for (const auto& y : kirish)
        if (!chiqish.empty() && thPdfKichik(y) == thPdfKichik(chiqish))
        {
            javob->set("xato", "ustiga");
            postReplyToCall(hWnd, tabId, id, javob);
            return;
        }

    std::thread([=]() {
        CoInitializeEx(nullptr, COINIT_MULTITHREADED);
        Poco::JSON::Object::Ptr j = new Poco::JSON::Object();
        std::vector<std::wstring> a;
        std::string o;
        int rc = 0;
        std::vector<std::wstring> natija;
        const std::wstring f0 = kirish[0];
        if (tur == "rasm")
        {
            std::string x;
            if (thPdfRasmlardan(kirish, chiqish, x))
                natija.push_back(chiqish);
            else
            {
                rc = 2;
                o = x;
            }
        }
        else
        {
            if (tur == "birlashtir")
            {
                a = { L"--empty", L"--pages" };
                for (const auto& y : kirish)
                    a.push_back(y);
                a.push_back(L"--");
                a.push_back(chiqish);
            }
            else if (tur == "ajrat" && usul == "har")
            {
                a = { f0, L"--split-pages", papka + L"\\" + thPdfAsos(f0) + L"-%d.pdf" };
            }
            else if (tur == "ajrat" || tur == "ochir" || tur == "tartib")
            {
                // JS sahifalar ro'yxatini tayyorlab beradi: ajrat — tanlangan, ochir — qoladigan, tartib — yangi tartib
                a = { f0, L"--pages", L".", tartib.empty() ? oraliq : tartib, L"--", chiqish };
            }
            else if (tur == "bur")
            {
                const std::wstring b = burchak == 180 ? L"+180" : (burchak == 270 ? L"-90" : L"+90");
                a = { f0, chiqish, L"--rotate=" + b + L":" + (oraliq.empty() ? L"1-z" : oraliq) };
            }
            else if (tur == "kichrayt")
            {
                a = { f0, chiqish, L"--compress-streams=y", L"--recompress-flate", L"--compression-level=9", L"--object-streams=generate", L"--optimize-images" };
            }
            else if (tur == "parol")
            {
                a = { f0, chiqish, L"--encrypt", L"--user-password=" + parol, L"--owner-password=" + parol, L"--bits=256", L"--" };
            }
            else if (tur == "parolsiz")
            {
                a = { L"--password=" + parol, L"--decrypt", f0, chiqish };
            }
            else
            {
                rc = 2;
                o = "tur";
            }
            if (!a.empty())
            {
                rc = thPdfIshla(a, o);
                if (rc == 3)
                    rc = 0;   // ogohlantirish bilan bo'lsa ham natija tayyor
                if (rc == 0)
                {
                    if (!papka.empty())
                    {
                        WIN32_FIND_DATAW fd;
                        const std::wstring naqsh = papka + L"\\" + thPdfAsos(f0) + L"-*.pdf";
                        HANDLE h = FindFirstFileW(naqsh.c_str(), &fd);
                        if (h != INVALID_HANDLE_VALUE)
                        {
                            do { natija.push_back(papka + L"\\" + fd.cFileName); } while (FindNextFileW(h, &fd));
                            FindClose(h);
                        }
                    }
                    else
                        natija.push_back(chiqish);
                }
            }
        }
        if (rc == 0 && !natija.empty())
        {
            Poco::JSON::Array::Ptr arr = new Poco::JSON::Array();
            for (const auto& y : natija)
            {
                thPdfQosh(y);
                arr->add(thPdfFaylJson(y));
            }
            j->set("ok", true);
            j->set("natija", arr);
            j->set("oldin", static_cast<double>(thPdfHajm(f0)));
        }
        else
        {
            j->set("xato", o.find("password") != std::string::npos ? "parol" : "ish");
            j->set("tafsilot", o.substr(0, 600));
        }
        postReplyToCall(hWnd, tabId, id, j);
        CoUninitialize();
    }).detach();
}
// ===================== THPDF oxiri =====================

'''

# 1) #include lar va bayroq
a = '#include "windows.hpp"\n'
if t.count(a) != 1: xato('windows.hpp qatori %d marta' % t.count(a))
t = t.replace(a, a + BOSH, 1)

# 2) kerakli funksiyalar mavjudligini tekshirish
kerak = {
    'postReplyToCall': 'void postReplyToCall(HWND hWnd, int tabId, int id, const Poco::Dynamic::Var& reply)' in t,
    'pathToURI': 'static std::string pathToURI(const Poco::Path& path)' in t,
    'filenamesAndUrisToOpen': 'filenamesAndUrisToOpen' in t,
    'load_next_document': 'void load_next_document()' in t,
    'JsonUtil::parseJSON': 'JsonUtil::parseJSON' in t,
    'app_installation_path': 'std::string app_installation_path;' in t,
}
yoq = [k for k, v in kerak.items() if not v]
if yoq: xato('manbada topilmadi: ' + ', '.join(yoq))

# 3) funksiyalar processMessage ta'rifidan oldin
b = 'static void processMessage(DocumentTab& data, wil::unique_cotaskmem_string& message)\n{'
if t.count(b) != 1: xato('processMessage ta\'rifi %d marta' % t.count(b))
t = t.replace(b, FN + b, 1)

# 4) CALL ichida THPDF so'rovi
c = '        if (s == L"GETRECENTDOCS")'
if t.count(c) != 1: xato('GETRECENTDOCS %d marta' % t.count(c))
t = t.replace(c, '        if (s.starts_with(L"THPDF "))\n        {\n            thPdfCall(data, id, s.substr(6));\n        }\n        else if (s == L"GETRECENTDOCS")', 1)

# 5) «--thpdf» parametri (yorliq.py qo'shgan thResolveArg ichida)
d = '    const std::wstring a(arg);\n    if (a.rfind(L"--new=", 0) != 0)\n        return a;'
if t.count(d) != 1: xato('thResolveArg %d marta (yorliq.py oldin ishlashi kerak)' % t.count(d))
t = t.replace(d, '    const std::wstring a(arg);\n    if (a == L"--thpdf")\n    {\n        thPdfBoshla = true;\n        return std::wstring();\n    }\n    if (a.rfind(L"--new=", 0) != 0)\n        return a;', 1)

# 6) Office ochiq turganda THPDF yorlig'i bosilsa: ikkinchi nusxa birinchisiga «thpdf:boshla» belgisini yuboradi
e = '    COPYDATASTRUCT data = { COPYDATA_OPENDOCUMENTS, static_cast<DWORD>(uris.size()), uris.data() };'
f = 'static void openForwardedDocuments(const StringVector& uris)\n{\n'
if t.count(e) == 1 and t.count(f) == 1:
    t = t.replace(e, '    if (uris.empty() && thPdfBoshla)\n        uris = "thpdf:boshla ";\n' + e, 1)
    t = t.replace(f, f + '    if (uris.size() == 1 && uris[0] == "thpdf:boshla")\n    {\n        thPdfBoshla = true;\n        PostMessageW(hiddenOwnerWindow, CODA_WM_OPENSTARTERWINDOW, 0, 0);\n        return;\n    }\n', 1)
    print('thpdf: ochiq dasturga THPDF yorlig\'i ham ishlaydi')
else:
    print('OGOHLANTIRISH (thpdf): ikkinchi nusxa joyi topilmadi (%d, %d) — bu imkoniyat qo\'yilmadi' % (t.count(e), t.count(f)))

open(p, 'w', encoding='utf-8', newline='').write(t)
print('thpdf: THPDF chaqiruvlari, qpdf va rasmlardan PDF qo\'shildi; --thpdf parametri')
