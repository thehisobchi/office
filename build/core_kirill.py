# uz (lotin) yadro tarjimalaridan kirillcha nusxa yasaydi: brend/yadro/uz/*.mo -> kr/*.mo
import struct,glob,os,re,sys
sys.path.insert(0,'/home/claude/sayt'); import kirill
def rd(p):
    b=open(p,'rb').read(); n,o,t=struct.unpack('<III',b[8:20]); d=[]
    for i in range(n):
        l,off=struct.unpack('<II',b[o+8*i:o+8*i+8]); k=b[off:off+l]
        l2,off2=struct.unpack('<II',b[t+8*i:t+8*i+8]); d.append((k,b[off2:off2+l2]))
    return d
def wr(p,d):
    d=sorted(d,key=lambda x:x[0]); n=len(d); ko=28; to=ko+8*n; so=to+8*n
    kb=b''; tb=b''; kt=[]; tt=[]
    for k,v in d: kt.append((len(k),len(kb))); kb+=k+b'\0'
    for k,v in d: tt.append((len(v),len(tb))); tb+=v+b'\0'
    out=struct.pack('<IIIIIII',0x950412de,0,n,ko,to,0,0)
    for l,o in kt: out+=struct.pack('<II',l,so+o)
    for l,o in tt: out+=struct.pack('<II',l,so+len(kb)+o)
    open(p,'wb').write(out+kb+tb)
NOM=set('Writer Calc Impress Draw Math Base Basic Java Skia Excel Word PowerPoint Visio Bluetooth LibreOffice OpenOffice Android iPhone Zotero Unicode Bezier Remote Shift Ctrl Alt Enter Esc Tab Delete Backspace Insert Home End Firefox Oracle Linux macOS Windows Mac Outlook Thunderbird Mozilla Python BeanShell JavaScript Gnome GTK Qt KDE Vulkan Metal Direct Tools Options Navigator StarCalc StarOffice Lotus Quattro Pro dBASE MySQL PostgreSQL Firebird HSQLDB Access Adobe Flash SVG PNG JPEG GIF BMP TIFF EPS DPI RGB CMYK HSB HEX Lab PDF HTML XML CSV UTF ISO ODF OLE DDE API URL FTP HTTP HTTPS SSL TSA GPG OpenPGP CMIS WebDAV SharePoint Google Drive OneDrive Alfresco Nuxeo Lotus IBM Microsoft Apple Collabora Online'.split())
PH=re.compile(r'%[A-Z_]+%?|%\d+|%[a-z]\b|\$\([A-Za-z0-9_]+\)|\$[A-Z_]+\$?|\{[^}]*\}|<[^>]+>|&[a-z]+;|https?://\S+|\\[nt]|[A-Za-z]:\\\S+|\b[\w.-]+\.(?:org|com|net)\S*')
def ogir(src,v):
    if v==src or not re.search('[A-Za-zÖöĞğŞşÇç]',v): return v
    # tezkor harf belgisi (_ yoki ~): olib, so'z boshiga qaytariladi
    bel=''
    m=re.search(r'([_~])(?=\w)',v)
    if m and (('_' in src) or ('~' in src)): bel=m.group(1); v=v[:m.start()]+'\u2060'+v[m.end():]
    stoks=set(re.findall(r'[A-Za-z][A-Za-z0-9.+-]*',src))
    def himoya(t):
        return '\u2068'+t+'\u2069'
    v=PH.sub(lambda m:himoya(m.group(0)),v)
    def soz(m):
        w=m.group(0)
        if w in stoks and (w in NOM or re.search(r'[A-Z].*[A-Z]|\d',w) or (len(w)<=4 and w.isupper())): return himoya(w)
        return w
    v=re.sub(r'(?<![\u2068\w])[A-Za-z][A-Za-z0-9+-]*(?![^\u2068]*\u2069)',soz,v)
    k=kirill.KIR(v).replace('\u2068','').replace('\u2069','')
    if bel:
        i=k.find('\u2060'); k=k.replace('\u2060','')
        # belgi turgan so'zning boshiga
        j=max(k.rfind(' ',0,i)+1,0) if i>=0 else 0
        k=k[:j]+bel+k[j:]
    return k
if __name__=='__main__':
    S=sys.argv[1]; D=sys.argv[2]; os.makedirs(D,exist_ok=True); n=0; nam=[]
    for f in sorted(glob.glob(S+'/*.mo')):
        d=rd(f); o=[]
        for k,v in d:
            if not k: o.append((k,v)); continue
            src=k.decode('utf8','replace').split('\x04')[-1]; vs=v.decode('utf8','replace')
            # ko'plik shakllari (\0 bilan ajratilgan) alohida o'giriladi
            ks='\0'.join(ogir(src.split('\0')[0],x) for x in vs.split('\0'))
            o.append((k,ks.encode('utf8'))); n+=1
            if len(nam)<4000 and n%37==0: nam.append((src[:60],vs[:60],ks[:60]))
        wr(os.path.join(D,os.path.basename(f)),o)
    print('satrlar:',n)
    import random; random.seed(5)
    for a in random.sample(nam,28): print(a)
