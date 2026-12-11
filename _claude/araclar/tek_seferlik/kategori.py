import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
import re
def low(s): return (s or '').replace('İ','i').replace('I','ı').lower()
BATI=r'latince|ibranice|batı|bati|avrupa|rönesans|ortaçağ'
POL=r'eleştir|elestir|tenkit|reddiye|münekkid|polemik|hicv|karşıt|itiraz|istidrâk'
CIRCLE=r'hami|hâmi|himaye|hükümdar|vezir|halife|hizmet|musahib|arkadaş|dost|kardeş|ağabey|aile|yeğen|baba|oğlu|torun|ders|sınıf|hoca|öğrenci|talebe|râvî|râvi|soy|emîr|saray|çevre|muhatab|mektup|ziyaretçi|iş ortağı|üstat|unvan|isteyen|rasat'
ONC=r'öncül|oncul|önceli|selef|antik|kaynak aldı|kaynağı \(|kaynak aldığı'
ETKI=r'halef|ardıl|takipçi|şârih|şarih|iktibas|alıntıla|yararlan|aktaran|aktarıcı|biyograf|bibliyograf|tabakat|müstensih|muhtas|özetley|derley|etkiled|etkilen|kullanan|zikreden|anan|ricâl|talik|istinsah|okuyan|mütercim|düzenleyic|geliştirici|tanımlayan|nakl|tashih'
def kategori(k,tur):
    t=low(tur); k=low(k)
    if k in('aile-ogrenci','oncul','polemik','islam-etki','bati'): return k,'zaten'
    if k in('hoca-ogrenci','hoca','ogrenci','aile','aile-nesep'): return 'aile-ogrenci','dogrudan'
    if k in('modern-arastirma','batili-etki'): return 'bati','dogrudan'
    if k in('tenkit','elestiri'):
        if re.search(r'karıştırılan|tanımadığı|almagest eksik',t): return 'oncul','kural'
        return 'polemik','dogrudan'
    if k in('antik-kaynak','islam-kaynak'):
        return ('polemik' if re.search(POL,t) else 'oncul'),'kural'
    if k in('hami','hami-kurum','saray-hami'): return 'aile-ogrenci','dogrudan'
    if k=='oncul-halef':
        return ('islam-etki' if re.search(r'halef|ardıl',t) else 'oncul'),'kural'
    # cagdas / ilmi / etki / etkiledigi
    if re.search(BATI,t) and k!='cagdas': return 'bati','kural'
    if k=='cagdas':
        if re.search(POL,t): return 'polemik','kural'
        if re.search(r'öncül',t): return 'oncul','kural'
        if re.search(r'biyografi kaynağı|bibliyografik kaynağı|hakkında kitap|derleyicisi|alıntılayıcı|şârihi|takdir eden',t): return 'islam-etki','kural'
        return 'aile-ogrenci','varsayilan-cagdas'
    if k in('ilmi','ilmî ilişki'):
        if re.search(POL,t): return 'polemik','kural'
        if re.search(r'hoca|öğrenci|hami|saray|isteyen|çevre|muhatab|çağdaş',t): return 'aile-ogrenci','kural'
        if re.search(r'öncül',t): return 'oncul','kural'
        if re.search(r'şârih|biyografi',t): return 'islam-etki','kural'
        return None,'?'
    if k in('etki','etkiledigi'):
        if re.search(r'tenkitçi|eleştir|tenkit',t) and k=='etkiledigi': return 'polemik','kural'
        if re.search(r'öğrencisi & mütercim|oğlu|torun',t): return 'aile-ogrenci','kural'
        if re.search(r'öncül|antik|temel hint|kanon kaynağı|zîc kaynağı|cetvel kaynağı|astronomi kaynağı|astronomi/astroloji kaynağı|iktibas kaynağı|şiirlerini düzenlediği|bilgi aktardığı|eserini naklettiği',t): return 'oncul','kural'
        if re.search(ETKI+r'|kaynağı|kaynak',t): return 'islam-etki','kural'
        return None,'?'
    return None,'?'
