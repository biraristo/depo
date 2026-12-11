import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); from yol import ARAC, DEPO, IS
ALT = {
 'ibn-sina': {
  1: "Doğrusal bölüntülerle dakika düzeyinde açı okuma",
  2: "Ay'ın meridyen geçişlerine dayanan boylam ölçümü",
  3: "Soğuma ve sıkışma: yoğuşmanın iki etkeni",
  4: "Yer altında sıkışan maddelerin hareketiyle deprem açıklaması",
  5: "Eritme ile tür değişimi arasındaki ayrım",
  6: "Kânûn girişindeki tıp tanımı ve bilgi–uygulama ilişkisi",
  7: "Yükseklik, soğuk hava ve güneş ışınlarının etkisi",
  8: "Damlaların donması ve soğuk rüzgârın bulutu sıkıştırması",
  9: "Alçalan ve yükselen sisin hava durumu göstergesi olarak ayrımı",
  10: "Buharın yükselmesi, soğuması ve saptırılmasıyla rüzgâr oluşumu",
  11: "Buluttan madde çıkışı, sürtünme ve ısınmayla ses ve ışık",
  12: "Üst havada tutuşan madde miktarı ile ışığın süresi",
  13: "Yeraltı suyunun yeryüzü içi olaylar arasında sınıflandırılması",
  14: "İnce pus, düz yüzeylerde yansıma ve üç renk",
  15: "Cûzecânî'nin bildirdiği paralaks önermeleri ve Hemedan gözlemleri",
  16: "Mecistî çalışmasında bildirilen Venüs geçişi",
  17: "Yönün cisme göre tanımı ve merkez anlayışı",
  18: "Gezegen konumlarından hüküm çıkarmanın tahmine dayalılığı",
  19: "Önermeleri gerekli ispatla eşleştiren geometri özeti",
  20: "Galenik görme kuramının reddi ve klinik belirtinin aktarımı",
  21: "Kânûn'un beşinci kitabında korunan eski bileşik ilaç formülü",
  22: "Yer ve gök fiziğine dair karşılıklı soru ve itirazlar",
  23: "Aynı bilginin geniş ve kısa anlatımları",
  24: "Sezgin'in Câbir külliyatını tarihlendirmede kullandığı ölçüt",
  25: "İbnü'r-Rûmî seçkisi ve aşk risalesi",
  26: "Teyâzuk kasidesinin İbn Sînâ'ya nispet edilen Farsça tercümesi",
 },
 'ibnul-heysem': {
  1: "Işığı göze ulaştıran ayna noktasının geometrik çözümü",
  2: "Döndürülmüş parabol cisminin hacim hesabı",
  3: "Beşinci postulat, sabit uzaklık ve hareket kavramı",
  4: "Ay ışığının yayılışının karanlık hacimle geometrik incelenmesi",
  5: "Konum hesabı ile fiziksel küreler arasındaki ayrım",
  6: "İbn Sînâ'nın açıklaması, deney ve ışığın sonlu yayılma süresi",
  7: "Kıble yönü ve yerel kutup yüksekliği problemleri",
  8: "Üçüncü dereceden problemin parabol ve hiperbolle çözümü",
  9: "Orantı öğretisindeki iki tanımın ilişkilendirilmesi",
  10: "Kalanlı bölünme koşullarını sağlayan sayıların çözüm dizisi",
  11: "Koni kesitleriyle yerleştirme ve yedigen inşası",
  12: "Eşit çevre ve yüzey koşulunda en büyük alan ve hacim",
  13: "2Rh = ab bağıntısına dayalı kiriş hesabı",
  14: "Dikmelerin toplamının yüksekliğe eşitliğine yeni ispat",
  15: "Hilal biçimli alanlar ve kareleştirmenin imkânı",
  16: "Problem verileri, analiz ve sentez yöntemi",
  17: "Ödünç alımlı ortak alım problemlerinin tek örneğe indirgenmesi",
  18: "Kenar toplamı, kenar ve alandan üçgenin belirlenmesi",
  19: "Elementler X.1'in yeniden ele alınması ve azaltmaya dayalı ispat",
  20: "Konika'nın istinsahı, özeti ve tamamlanması",
  21: "Geometrik tanım ve düzenlenmiş gözlemle sınama",
  22: "Yıldızların kendi ışığı, Ay'ın aydınlanması ve lekeleri",
  23: "Samanyolu'nun sabit yıldızlar küresine yerleştirilmesi",
  24: "Dünya'nın dönmesi ihtimali ve gök cisimlerinin düzenli hareketi",
  25: "Dışmerkezli yörünge eğimi, Ay hareketi ve paralaks tartışması",
  26: "Zîcler arası farklar ve ölçümün yaklaşık oluşu",
  27: "Zeval vaktindeki hata kaynakları ve gözlem borusu",
  28: "İbrâhim b. Sinân'ın görüşünün geliştirilmesi ve yatay güneş saatleri",
  29: "Gökyüzünün görünen bölümünün yarıdan fazla oluşu",
  30: "Gözleme uygunluk ile modelin kendi ilkelerine uygunluğu",
  31: "Muâmelât kitabında Kıptî hesap sisteminin açıklanması",
  32: "Diophantos şerhi ve İshak b. Yûnis'in kaydettiği cebir makaleleri",
  33: "Çap üzerindeki simetrik noktalardan kurulan kareler toplamı",
  34: "Ulaşılamayan yüksekliklerin ölçme problemi olarak ele alınışı",
  35: "Önermelerin ayrılması ve yeni ispat sırası",
  36: "Geometrik analiz ve sayısal belirlemeyle hesap problemleri",
 },
}

# Boş hedef sluglar (mevcut sluglarla tutarlı)
HEDEF = {
 ('ibn-sina', 'Ebû Abdullah en-Nâtilî'): 'ebu-abdullah-en-natili',
 ('ibn-sina', 'Ebû Mansûr el-Kumrî'): 'ebu-mansur-el-kumri',
 ('ibn-sina', 'Ebû Ubeyd el-Cûzecânî'): 'ebu-ubeyd-el-cuzecani',
 ('ibn-sina', 'Prenses Zerrîn'): 'zerrin',
 ('ibn-sina', 'Alâüddevle'): 'alauddevle',
 ('ibn-sina', 'İbnü’l-Cebbân'): 'ibnul-cebban',
 ('ibnul-heysem', 'Ebû Sehl el-Kûhî'): 'ebu-sehl-el-kuhi',
 ('ibnul-heysem', 'Benû Mûsâ'): 'benu-musa',
 ('ibnul-heysem', 'Kemâleddin el-Fârisî'): 'kemaleddin-el-farisi',
 ('ibnul-heysem', 'Ömer Hayyâm'): 'omer-hayyam',
 ('ibnul-heysem', 'İbn Ebî Usaybia'): 'ibn-ebi-usaybia',
 ('ibnul-heysem', 'Hâkim-Biemrillâh'): 'el-hakim-biemrillah',
}

# Tek tek karar verilen ilişkiler: (klasör, tur, ad başlangıcı) -> kategori
ILISKI = {
 ('abdulmelik-b-habib', 'Tıbbî Atıf İlişkisi (*en-Nevâdir*)', 'Huneyn'): 'islam-etki',
 ('abdulmelik-b-habib', 'İkinci Kuşak Râvîsi', ''): 'islam-etki',
 ('cabir-b-hayyan', 'Sonraki Çizgi', ''): 'islam-etki',
 ('ebu-said-ed-darir', 'Paralel Tanık (Analemma)', ''): 'islam-etki',
 ('ebu-said-ed-darir', 'Aynı Hesaplama Geleneğinde Anılan', ''): 'islam-etki',
 ('ebu-sehl-el-mesihi', 'İlmî Muhatap & Eser İthaf Ettiği/Aldığı Çağdaş', ''): 'aile-ogrenci',
 ('el-hattabi', "Yolunu Sürdüren Kuramcı (İ‘câzü'l-Kur’ân)", ''): 'islam-etki',
 ('el-hattabi', 'Selâs Resâ’il Ortağı', ''): 'islam-etki',
 ('el-mufaddal-b-seleme', 'Talebesinin Fâhir Notu', ''): 'islam-etki',
 ('el-mufaddal-b-seleme', "Fâhir'de Hakkında İntihal İddiası Aktarılan", ''): 'polemik',
 ('el-mufaddal-b-seleme', 'Kaynak & Yazma Nüsha Sahibi', ''): 'islam-etki',
 ('ibnus-serrac', 'Nüsha İlavesi Bağlantısı', ''): 'islam-etki',
 ('el-fergani', 'Metinler arası ilişki', 'Hârizmî'): 'oncul',
 ('el-fergani', 'Metinler arası ilişki', 'Bîrûnî'): 'islam-etki',
 ('el-fergani', 'Metinler arası ilişki', 'İbnü’n-Nedîm'): 'islam-etki',
 ('es-siczi', 'Metinler arası ilişki', 'Bîrûnî'): 'islam-etki',
 ('es-siczi', 'Metinler arası ilişki', 'Ebû Ma‘şer'): 'oncul',
 ('habes-el-hasib', 'Metinler arası ilişki', 'Bîrûnî'): 'islam-etki',
 ('el-hemdani', 'İktibas', 'Habeş'): 'oncul',
 ('ishak-b-huneyn', 'Tercümenin tashihi', ''): 'islam-etki',
 ('kusta-b-luka', 'Tercümenin düzenlenmesi', ''): 'islam-etki',
 ('ibnul-heysem', 'Önermelerini inceleyen müellif', 'Benû'): 'oncul',
 ('es-serahsi', 'Kaynak Aldı', ''): 'islam-etki',
 ('yakub-b-tarik', 'Temel Doksografik Kaynak', ''): 'islam-etki',
 ('yakub-b-tarik', 'Başlıca Doksografik Kaynak & Tenkitçi', ''): 'islam-etki',
 ('kusyar-b-lebban', 'Benzer Başlıklı Eser Mukayesesi', ''): 'oncul',
 ('kusyar-b-lebban', 'Aynı Sıfır Meridyeni Geleneği', 'Abraham'): 'bati',
 ('kusyar-b-lebban', 'Aynı Sıfır Meridyeni Geleneği', 'Ebü'): 'islam-etki',
 ('kusyar-b-lebban', 'Sıfır Meridyeni & Akdeniz Ekseni Düzeltmesi', ''): 'islam-etki',
 ('kusyar-b-lebban', 'Kök Alma Yönteminde Dolaylı Etki', ''): 'bati',
 ('kusyar-b-lebban', 'Boylam Sayım Yönü Mukayesesi', ''): 'oncul',
}

SABLON = {
 'ebu-hanife-ed-dineveri': 'polimat',          # botanik, astronomi/meteoroloji, filoloji, tarih
 'ebubekir-er-razi': 'polimat',                # tıp, felsefe, simya, optik
 'el-asmai': 'dil-edebiyat',
 'el-merzubani': 'dil-edebiyat',
 'el-mesudi': 'cografya',                      # tarihçi-coğrafyacı; harita/coğrafya katmanı ağırlıklı
 'huneyn-b-ishak': 'polimat',                  # mütercim-hekim; İshâk b. Huneyn ve Kustâ ile tutarlı
 'ibnu-n-nedim': 'dil-edebiyat',               # biyobibliyograf (edebî kültür, Fihrist)
}

# Eser statüleri: (klasör, no) -> (yeni statü, not türü)
# not türü: 'kayit' = özgün kayıt türü ozet başına eklenir; 'belirsiz' = akıbet notu eklenir
def statu_karar(d, e):
    s = e['statu']
    if d == 'ibnul-heysem':
        if s == 'Yazma kaydı': return 'Mevcut', 'kayit'
        if s == 'Fihrist kaydı': return 'Kayıp', 'kayit+bilinmez'
        if s == 'Kaynaklarda anılan':
            return ('İktibas', 'kayit') if e['no'] == 87 else ('Kayıp', 'kayit+bilinmez')
    if d == 'ibn-sina':
        m = {5:'Mevcut',6:'Mevcut',18:'Mevcut',32:'Mevcut',33:'Mevcut',16:'Mevcut',21:'Mevcut',
             27:'Mevcut',28:'Mevcut',29:'Mevcut',
             10:'Kayıp',11:'Kayıp',12:'Kayıp',13:'Kayıp',14:'Kayıp',15:'Kayıp',26:'Kayıp',
             20:'Şüpheli',22:'Şüpheli',24:'Şüpheli',
             30:'İktibas',31:'İktibas'}
        n = m[e['no']]
        return n, ('kayit+bilinmez' if n == 'Kayıp' else 'kayit')
    if d == 'el-asmai':
        m = {40:'İktibas',48:'İktibas',51:'İktibas',53:'İktibas',54:'Şüpheli'}
        n = m.get(e['no'], 'Kayıp')
        return n, 'belirsiz'
    if d == 'el-merzubani':
        n = 'İktibas' if e['no'] == 17 else 'Kayıp'
        return n, 'belirsiz'
    raise KeyError((d, e['no'], s))

NOT_BILINMEZ = "GAS bu eser için yazma bildirmez ve akıbetini ayrıca belirtmez; 'Kayıp' statüsü bu anlamda (bilinen nüshası yok) kullanılmıştır."
NOT_IKTIBAS = "Eser bağımsız bir yazmayla değil, sonraki müelliflerin kullanımı ve aktarımı yoluyla bilinir."
NOT_SUPHELI = "Nispeti GAS'ta kesin değildir."
