; THE HISOBCHI Office — o'rnatuvchi (Inno Setup 6). Administrator huquqi kerak emas: joriy foydalanuvchi uchun o'rnatiladi.
; Yig'ish:  iscc /DManba="C:\ordo\windows\coda\x64\Release" /DVersiya=1.0.0 ornatuvchi.iss
#ifndef Manba
  #define Manba "..\..\Release"
#endif
#ifndef Versiya
  #define Versiya "1.0.0"
#endif
#define Nom "THOffice"
#define Aumid "THE HISOBCHI.THE HISOBCHI Office"
#define Exe "program\THE HISOBCHI Office.exe"

[Setup]
AppId={{7B5C1E52-3D0A-4C6E-9A41-7A0FF1CE0001}
AppName={#Nom}
AppVersion={#Versiya}
AppPublisher=THE HISOBCHI
AppPublisherURL=https://thehisobchi.uz/
AppSupportURL=https://thehisobchi.uz/
DefaultDirName={localappdata}\Programs\{#Nom}
DefaultGroupName={#Nom}
DisableProgramGroupPage=yes
DisableDirPage=yes
PrivilegesRequired=lowest
OutputBaseFilename=THE-HISOBCHI-Office-{#Versiya}
SetupIconFile=..\CODA.ico
UninstallDisplayIcon={app}\{#Exe}
UninstallDisplayName={#Nom}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
ChangesAssociations=yes
CloseApplications=yes
ShowLanguageDialog=yes

[Languages]
Name: "uz"; MessagesFile: "Uzbek-lotin.isl"
Name: "kr"; MessagesFile: "Uzbek-kirill.isl"
Name: "ru"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[Files]
Source: "{#Manba}\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion; Excludes: "*.pdb,*.lib,*.exp,*.ilk,*.obj,*.iobj,*.ipdb,*.tlog"
Source: "THDocs.ico"; DestDir: "{app}\belgi"; Flags: ignoreversion
Source: "THSheets.ico"; DestDir: "{app}\belgi"; Flags: ignoreversion
Source: "THSlides.ico"; DestDir: "{app}\belgi"; Flags: ignoreversion
Source: "THPDF.ico"; DestDir: "{app}\belgi"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#Nom}"; Filename: "{app}\{#Exe}"; AppUserModelID: "{#Aumid}"
Name: "{autoprograms}\THDocs"; Filename: "{app}\{#Exe}"; Parameters: "--new=writer"; IconFilename: "{app}\belgi\THDocs.ico"; AppUserModelID: "{#Aumid}.Docs"
Name: "{autoprograms}\THSheets"; Filename: "{app}\{#Exe}"; Parameters: "--new=calc"; IconFilename: "{app}\belgi\THSheets.ico"; AppUserModelID: "{#Aumid}.Sheets"
Name: "{autoprograms}\THSlides"; Filename: "{app}\{#Exe}"; Parameters: "--new=impress"; IconFilename: "{app}\belgi\THSlides.ico"; AppUserModelID: "{#Aumid}.Slides"
Name: "{autoprograms}\THPDF"; Filename: "{app}\{#Exe}"; Parameters: "--thpdf"; IconFilename: "{app}\belgi\THPDF.ico"; AppUserModelID: "{#Aumid}"
Name: "{autodesktop}\{#Nom}"; Filename: "{app}\{#Exe}"; AppUserModelID: "{#Aumid}"
Name: "{autodesktop}\THDocs"; Filename: "{app}\{#Exe}"; Parameters: "--new=writer"; IconFilename: "{app}\belgi\THDocs.ico"; AppUserModelID: "{#Aumid}.Docs"
Name: "{autodesktop}\THSheets"; Filename: "{app}\{#Exe}"; Parameters: "--new=calc"; IconFilename: "{app}\belgi\THSheets.ico"; AppUserModelID: "{#Aumid}.Sheets"
Name: "{autodesktop}\THSlides"; Filename: "{app}\{#Exe}"; Parameters: "--new=impress"; IconFilename: "{app}\belgi\THSlides.ico"; AppUserModelID: "{#Aumid}.Slides"
Name: "{autodesktop}\THPDF"; Filename: "{app}\{#Exe}"; Parameters: "--thpdf"; IconFilename: "{app}\belgi\THPDF.ico"; AppUserModelID: "{#Aumid}"

[InstallDelete]
; 2026-12-21: dastur nomi «THE HISOBCHI Office» → «THOffice» — eski nomdagi yorliqlar takrorlanmasin
Type: files; Name: "{autoprograms}\THE HISOBCHI Office.lnk"
Type: files; Name: "{autodesktop}\THE HISOBCHI Office.lnk"

[Registry]
; Fayl turlari: hujjat — THDocs, jadval — THSheets, taqdimot — THSlides (har biri o'z belgisi bilan)
Root: HKCU; Subkey: "Software\Classes\THOffice.Docs"; ValueType: string; ValueData: "THDocs hujjati"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\THOffice.Docs\DefaultIcon"; ValueType: string; ValueData: "{app}\belgi\THDocs.ico"
Root: HKCU; Subkey: "Software\Classes\THOffice.Docs\shell\open\command"; ValueType: string; ValueData: """{app}\{#Exe}"" ""%1"""
Root: HKCU; Subkey: "Software\Classes\THOffice.Sheets"; ValueType: string; ValueData: "THSheets jadvali"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\THOffice.Sheets\DefaultIcon"; ValueType: string; ValueData: "{app}\belgi\THSheets.ico"
Root: HKCU; Subkey: "Software\Classes\THOffice.Sheets\shell\open\command"; ValueType: string; ValueData: """{app}\{#Exe}"" ""%1"""
Root: HKCU; Subkey: "Software\Classes\THOffice.Slides"; ValueType: string; ValueData: "THSlides taqdimoti"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\THOffice.Slides\DefaultIcon"; ValueType: string; ValueData: "{app}\belgi\THSlides.ico"
Root: HKCU; Subkey: "Software\Classes\THOffice.Slides\shell\open\command"; ValueType: string; ValueData: """{app}\{#Exe}"" ""%1"""
Root: HKCU; Subkey: "Software\Classes\THOffice.PDF"; ValueType: string; ValueData: "PDF hujjat"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\Classes\THOffice.PDF\DefaultIcon"; ValueType: string; ValueData: "{app}\belgi\THPDF.ico"
Root: HKCU; Subkey: "Software\Classes\THOffice.PDF\shell\open\command"; ValueType: string; ValueData: """{app}\{#Exe}"" ""%1"""
#define Tur(str Ext, str Prog) 'Root: HKCU; Subkey: "Software\Classes\' + Ext + '\OpenWithProgids"; ValueType: string; ValueName: "' + Prog + '"; ValueData: ""; Flags: uninsdeletevalue'
{#Tur(".docx","THOffice.Docs")}
{#Tur(".doc","THOffice.Docs")}
{#Tur(".odt","THOffice.Docs")}
{#Tur(".rtf","THOffice.Docs")}
{#Tur(".xlsx","THOffice.Sheets")}
{#Tur(".xls","THOffice.Sheets")}
{#Tur(".ods","THOffice.Sheets")}
{#Tur(".csv","THOffice.Sheets")}
{#Tur(".pptx","THOffice.Slides")}
{#Tur(".ppt","THOffice.Slides")}
{#Tur(".odp","THOffice.Slides")}
{#Tur(".pdf","THOffice.PDF")}

[Run]
Filename: "{app}\{#Exe}"; Description: "{#Nom}"; Flags: nowait postinstall skipifsilent
; Yangilanish (jim rejim) tugagach dastur o'zi qayta ochiladi
Filename: "{app}\{#Exe}"; Flags: nowait; Check: WizardSilent
