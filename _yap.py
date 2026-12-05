# -*- coding: utf-8 -*-
"""vinckirala.net.tr sayfa üretici. Çalıştır: python _yap.py"""
import json, os, datetime

KOK = os.path.dirname(os.path.abspath(__file__))
SITE = "https://vinckirala.net.tr"
AD = "Aslan Vinç Ağır Nakliyat"
TEL = "0545 339 97 86"
TEL_E164 = "+905453399786"
WA = "905453399786"
AW = "AW-10934840005"
BUGUN = datetime.date.today().isoformat()
SURUM = BUGUN.replace("-", "") + "b"
FV = "aslan1"  # görsel sürümü: fotoğraflar değişince artır

FOTO = {
    1: "Oto kurtarma aracı ile forklift taşıma",
    2: "Manitou ile cephe iskelesine malzeme verme",
    3: "Ağır nakliyat çekici ve dorse",
    4: "Sepetli platform ile çatı altında çalışma",
    5: "Kablo makarası sahasında ağır nakliyat",
    6: "Silo cephesinde vinç ile yüksekte çalışma",
    7: "Vinçli kamyon ile kablo makarası yükleme",
    8: "Makaslı manlift ile yüksekte çalışma",
    9: "Silo yanında vinç operasyonu",
    10: "Şantiyede uzun bomlu ağır vinç",
    11: "Sandviç panel yükleme",
    12: "Vinçli kamyon ile konteyner kaldırma",
    13: "Manitou ile fabrika cephesinde çalışma",
    14: "Enerji hattı direği montajı",
    15: "Gece manlift ve forklift sevkiyatı",
    16: "Manitou teleskopik yükleyici",
    17: "Fabrika cephesinde sepetli platform",
    18: "Fabrika montajında sepetli platform",
    19: "Oto kurtarma aracı ile traktör taşıma",
    20: "Gece kabin indirme operasyonu",
    21: "Çelik konstrüksiyon montajında vinç",
    22: "Sepetli platformlu kamyonet",
    23: "Eklemli manlift nakliyesi",
    24: "Vinçli kamyon ile tank taşıma",
    25: "Sanayi tesisinde ağır vinç",
    26: "Kapalı alanda eklemli manlift",
    27: "Eklemli (bomlu) manlift",
    28: "Yakıt tankının vinçle kaldırılması",
    29: "Uzun bomlu vinç ile kaldırma",
    30: "Dikey tankın vinçle yerleştirilmesi",
}
BOYUT = json.load(open(os.path.join(KOK, "img", "boyut.json"), encoding="utf-8"))

def foto(n, cls="", lazy=True, buyuk=False):
    w, h = BOYUT[f"{n}b" if buyuk else str(n)]
    src = f"/img/foto/vinc-{n:02d}{'' if buyuk else '-k'}.webp?v={FV}"
    ek = ' loading="lazy" decoding="async"' if lazy else ""
    if cls:
        ek += f' class="{cls}"'
    return f'<img src="{src}" alt="{FOTO[n]}" width="{w}" height="{h}"{ek}>'

IKON = {
    "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
}

LOGO = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="11" fill="#c8231b"/>'
        '<path d="M11 37V15h4v22M15 17l22-6v4l-22 6M33 13v13" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="29.5" y="26" width="7" height="5" rx="1" fill="#f2a516"/><path d="M7 37h12" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')

NAV = [("/#hizmetler", "Hizmetler"), ("/#ekipman", "Ekipman"), ("/galeri.html", "Fotoğraflar"),
       ("/#kurumsal", "Kurumsal"), ("/#bolge", "Hizmet Bölgesi"), ("/#sss", "SSS"), ("/#teklif", "Teklif Al")]


def bas(baslik, aciklama, yol, og_tip="website", ek_head="", robots="index,follow,max-image-preview:large"):
    url = SITE + yol
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{baslik}</title>
<meta name="description" content="{aciklama}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#15171c">
<meta name="geo.region" content="TR-42">
<meta name="geo.placename" content="Konya">
<meta property="og:type" content="{og_tip}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{AD}">
<meta property="og:title" content="{baslik}">
<meta property="og:description" content="{aciklama}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og.jpg?v={FV}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/site.css?v={SURUM}">
<script async src="https://www.googletagmanager.com/gtag/js?id={AW}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{AW}");</script>
{ek_head}</head>
<body>
<a class="vr-skip" href="#icerik">İçeriğe geç</a>
<div class="vr-strip"><div class="vr-wrap"><span>Konya'da 5–200 ton vinç, manlift, sepetli platform ve ağır nakliyat</span><span>Teklif hattı: <a href="tel:{TEL_E164}">{TEL}</a></span></div></div>
<header class="vr-top">
 <div class="vr-wrap">
  <a class="vr-brand" href="/" aria-label="{AD} ana sayfa">{LOGO}<span><b>{AD}</b><small>Vinç · Manitou · Platform · Nakliyat</small></span></a>
  <nav class="vr-nav" id="vr-nav" aria-label="Ana menü"><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></nav>
  <a class="vr-call" href="tel:{TEL_E164}">{IKON['tel'].replace('<svg ', '<svg width="18" height="18" ')}<span class="vr-call-t">{TEL}</span></a>
  <button class="vr-burger" type="button" aria-controls="vr-nav" aria-expanded="false" aria-label="Menüyü aç"><span></span><span></span><span></span></button>
 </div>
</header>
<main id="icerik">
"""


def son(ek_govde=""):
    return f"""</main>
<section class="vr-band" aria-label="Hızlı iletişim">
 <div class="vr-wrap">
  <div><h2>Projeniz için doğru vinci birlikte belirleyelim</h2><p>Telefonla ya da WhatsApp üzerinden hızlıca teklif alın.</p></div>
  <div class="vr-hero-cta" style="margin:0"><a class="vr-btn vr-btn--white" href="tel:{TEL_E164}">{IKON['tel']}{TEL}</a><a class="vr-btn vr-btn--wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{IKON['wa']}WhatsApp</a></div>
 </div>
</section>
<footer class="vr-foot">
 <div class="vr-wrap">
  <div class="vr-foot-g">
   <div><a class="vr-brand" href="/" style="color:#fff">{LOGO}<span><b>{AD}</b></span></a><p style="margin-top:14px">Konya merkez ve ilçelerinde 5–200 ton vinç, forklift, Manitou, manlift, sepetli platform, oto kurtarma ve ağır nakliyat hizmetleri.</p></div>
   <div><h3>Hizmetler</h3><ul><li><a href="/#hizmetler">Ağır vinç (5–200 ton)</a></li><li><a href="/#hizmetler">Manitou ve forklift</a></li><li><a href="/#hizmetler">Manlift ve sepetli platform</a></li><li><a href="/#hizmetler">Oto kurtarma</a></li><li><a href="/#hizmetler">Ağır nakliyat</a></li></ul></div>
   <div><h3>Kurumsal</h3><ul><li><a href="/#kurumsal">Hakkımızda</a></li><li><a href="/galeri.html">Fotoğraflar</a></li><li><a href="/#bolge">Hizmet bölgesi</a></li><li><a href="/#sss">Sık sorulanlar</a></li></ul></div>
   <div><h3>İletişim</h3><ul><li><a href="tel:{TEL_E164}">{TEL}</a></li><li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li>Konya</li></ul></div>
  </div>
  <div class="vr-foot-b"><span>© <span data-yil>2026</span> {AD}. Tüm hakları saklıdır.</span><span><a href="/gizlilik-politikasi.html">Gizlilik Politikası</a> · <a href="/kvkk-aydinlatma-metni.html">KVKK Aydınlatma Metni</a> · <a href="/cerez-politikasi.html">Çerez Politikası</a></span></div>
 </div>
</footer>
<nav class="vr-dock" aria-label="Hızlı iletişim"><a href="tel:{TEL_E164}">{IKON['tel']}Hemen Ara</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{IKON['wa']}WhatsApp</a></nav>
{ek_govde}<script src="/assets/site.js?v={SURUM}" defer></script>
</body>
</html>
"""


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>\n"


ISLETME = {
    "@type": "LocalBusiness",
    "@id": SITE + "/#isletme",
    "name": AD,
    "url": SITE + "/",
    "telephone": TEL_E164,
    "image": [SITE + "/img/og.jpg", SITE + "/img/foto/vinc-25.webp", SITE + "/img/foto/vinc-21.webp"],
    "logo": SITE + "/icon-512.png",
    "description": "Konya'da 5 tondan 200 tona ağır vinç hizmeti, forklift, Manitou (telehandler), 6–30 m manlift ve 30–60 m sepetli platform kiralama, oto kurtarma ve ağır nakliyat.",
    "address": {"@type": "PostalAddress", "addressLocality": "Konya", "addressRegion": "Konya", "addressCountry": "TR"},
    "areaServed": [{"@type": "City", "name": "Konya"}] + [{"@type": "AdministrativeArea", "name": i} for i in
                   ["Selçuklu", "Meram", "Karatay"]],
    "knowsAbout": ["Vinç kiralama", "Ağır vinç", "Hiyap", "Forklift kiralama", "Manitou kiralama", "Telehandler kiralama", "Manlift kiralama", "Sepetli platform kiralama", "Oto kurtarma", "Ağır nakliyat"],
}

SSS = [
    ("Vinç kiralama fiyatı neye göre belirlenir?",
     "Yükün ağırlığı, kaldırma yüksekliği, vincin yanaşabileceği mesafe, işin süresi ve adres fiyatı belirler. Bu bilgilerle kısa sürede teklif iletiyoruz."),
    ("Saatlik vinç kiralama yapıyor musunuz?",
     "Evet. Kısa işler için saatlik, montaj günleri için günlük, uzun projeler için haftalık ve aylık kiralama seçenekleri sunuyoruz."),
    ("Vinçli kamyon ile mobil vinç arasındaki fark nedir?",
     "Vinçli kamyon (hiyap) yükü kaldırır ve kendi kasasında taşır; yükleme, nakliye ve indirme tek araçla yapılır. Mobil vinç daha yüksek kaldırma ve daha uzun erişim sağlar; montaj ve yüksek kat işlerinde tercih edilir."),
    ("Gece operasyonu yapılabiliyor mu?",
     "Trafiğin ya da üretimin durması gereken işlerde gece operasyonu planlıyoruz. Tarih ve saat için bizimle görüşün."),
    ("Kaç tonluk vinçleriniz var?",
     "5 tondan 200 tona kadar kaldırma kapasitesinde vinç hizmeti veriyoruz. Yükün ağırlığına ve mesafesine göre uygun vinci belirliyoruz."),
    ("Manlift ve sepetli platform kaç metreye kadar çıkıyor?",
     "Manlift kiralamada 6 metreden 30 metreye, sepetli platform kiralamada 30 metreden 60 metreye kadar çalışma yüksekliği sunuyoruz."),
    ("Teklif için hangi bilgileri iletmeliyim?",
     "Yükün yaklaşık ağırlığı, kaldırma yüksekliği, iş adresi ve planlanan tarih yeterlidir. Yükün ve sahanın fotoğrafı değerlendirmeyi hızlandırır."),
]

HIZMET = [
    (25, "Ağır vinç hizmeti (5–200 ton)", "5 tondan 200 tona kadar kaldırma kapasitesiyle sanayi, enerji ve inşaat projelerinde ağır yük kaldırma ve montaj."),
    (30, "Vinçli kamyon (hiyap)", "Tank, trafo, jeneratör ve makineyi kaldırıp aynı araçla taşıyan çözüm; yükleme, nakliye ve indirme tek operasyonda."),
    (24, "Ağır nakliyat", "Tank, makine, kablo makarası ve iş makinelerinin çekici, dorse ve vinçli kamyonla taşınması."),
    (2, "Manitou (telehandler) kiralama", "Teleskopik yükleyici ile şantiyede yükseğe malzeme verme, palet taşıma ve cephe işleri."),
    (15, "Forklift kiralama", "Depo, fabrika ve şantiyede yükleme ve boşaltma için forklift; gerektiğinde sahaya nakliyesiyle."),
    (26, "Manlift kiralama (6–30 m)", "6 metreden 30 metreye kadar makaslı ve eklemli manlift; kapalı alan, cephe, bakım ve montaj işleri."),
    (17, "Sepetli platform kiralama (30–60 m)", "30 metreden 60 metreye kadar sepetli platform ile yüksek cephe, çatı, aydınlatma ve tabela işleri."),
    (19, "Oto kurtarma", "Arızalı ya da hasarlı araç, traktör ve iş makinelerinin kurtarıcı ile güvenli taşınması."),
    (12, "Konteyner ve makine taşıma", "Konteyner, kabin ve fabrika makinelerinin vinçle kaldırılıp yeni yerine yerleştirilmesi."),
]

EKIPMAN = [
    ("Ağır vinç (5–200 ton)", "Yüksek tonaj ve uzun bom gerektiren kaldırma ve montajlar."),
    ("Vinçli kamyon (hiyap)", "Kaldırma ve nakliyenin aynı araçla yapıldığı işler."),
    ("Manitou / telehandler", "Şantiyede yükseğe malzeme verme ve palet taşıma."),
    ("Forklift", "Depo, fabrika ve şantiyede yükleme ve boşaltma."),
    ("Manlift (6–30 m)", "Makaslı ve eklemli modellerle iç ve dış mekânda yüksekte çalışma."),
    ("Sepetli platform (30–60 m)", "Yüksek cephe, çatı ve bakım işleri."),
    ("Çekici, dorse ve lowbed", "Ağır yük ve iş makinesi nakliyatı."),
    ("Oto kurtarıcı", "Araç, traktör ve iş makinesi kurtarma ve taşıma."),
    ("Konteyner taşıma ekipmanı", "Konteyner ve kabinlerin kaldırılması ve yerleştirilmesi."),
]

YORUM = [
    ("Vinç kiralama hizmetinden çok memnun kaldık. Ekip zamanında geldi, vinç oldukça bakımlıydı ve işimizi kısa sürede tamamladılar.", "Vinç kiralama"),
    ("İnşaat projemiz için vinç kiraladık. Operatör işinde tecrübeli ve oldukça dikkatliydi. Hem fiyat hem de hizmet açısından memnun kaldık.", "İnşaat projesi"),
    ("Çatı ve inşaat malzemelerinin kaldırılması için hizmet aldık. Vinç ve ekipmanlar gayet iyi durumdaydı. İşimizi güvenli ve hızlı şekilde tamamladılar.", "Çatı ve malzeme kaldırma"),
]

LB = """<dialog class="vr-lb" id="vr-lb" aria-label="Fotoğraf görüntüleyici"><img src="" alt=""><p></p>
<button class="vr-lb-x" type="button" aria-label="Kapat">×</button><button class="vr-lb-p" type="button" aria-label="Önceki">‹</button><button class="vr-lb-n" type="button" aria-label="Sonraki">›</button></dialog>
"""


def galeri_ogeleri(numaralar, buyuk_kucuk=True):
    return "".join(
        f'<a href="/img/foto/vinc-{n:02d}.webp?v={FV}" data-lb>{foto(n)}<span>{FOTO[n]}</span></a>' for n in numaralar)


def ana_sayfa():
    baslik = "Aslan Vinç Ağır Nakliyat | Konya 5–200 Ton Vinç, Manlift, Sepetli Platform – 0545 339 97 86"
    aciklama = "Aslan Vinç Ağır Nakliyat: Konya'da 5–200 ton vinç, forklift, Manitou, 6–30 m manlift, 30–60 m sepetli platform kiralama, oto kurtarma ve ağır nakliyat. Hemen arayın: 0545 339 97 86."
    sema = jsonld({"@context": "https://schema.org", "@graph": [
        ISLETME,
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": AD, "inLanguage": "tr-TR", "publisher": {"@id": SITE + "/#isletme"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in SSS]},
        {"@type": "OfferCatalog", "name": "Vinç kiralama hizmetleri", "provider": {"@id": SITE + "/#isletme"},
         "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": h[1], "description": h[2], "areaServed": "Konya"}} for h in HIZMET]},
    ]})
    ek_head = (f'<link rel="preload" as="image" href="/img/hero-m.webp?v={FV}" media="(max-width:760px)" fetchpriority="high">\n'
               f'<link rel="preload" as="image" href="/img/hero.webp?v={FV}" media="(min-width:761px)" fetchpriority="high">\n' + sema)
    h = bas(baslik, aciklama, "/", ek_head=ek_head)
    h += f"""<section class="vr-hero">
 <picture><source media="(max-width:760px)" srcset="/img/hero-m.webp?v={FV}"><img src="/img/hero.webp?v={FV}" alt="Aslan Vinç vinçli kamyon ile yakıt tankı kaldırma" width="1600" height="1000" fetchpriority="high"></picture>
 <div class="vr-wrap">
  <span class="vr-kicker">Konya · Aslan Vinç Ağır Nakliyat</span>
  <h1>Aslan Vinç: <em>5 tondan 200 tona</em> vinç ve ağır nakliyat</h1>
  <p class="vr-lead">Ağır vinç, forklift, Manitou (telehandler), 6–30 m manlift ve 30–60 m sepetli platform kiralama; oto kurtarma ve ağır nakliyat. Saatlik, günlük, haftalık ve aylık hizmet.</p>
  <div class="vr-hero-cta">
   <a class="vr-btn vr-btn--red" href="tel:{TEL_E164}">{IKON['tel']}Hemen Ara: {TEL}</a>
   <a class="vr-btn vr-btn--wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">{IKON['wa']}WhatsApp'tan Yaz</a>
   <a class="vr-btn vr-btn--ghost" href="#teklif">Teklif Formu</a>
  </div>
  <div class="vr-rent" role="list">
   <div role="listitem"><b>Saatlik</b><span>Kısa süreli kaldırma ve indirme</span></div>
   <div role="listitem"><b>Günlük</b><span>Montaj ve taşıma operasyonları</span></div>
   <div role="listitem"><b>Haftalık</b><span>Şantiye iş programına göre</span></div>
   <div role="listitem"><b>Aylık</b><span>Uzun süreli projeler</span></div>
  </div>
 </div>
</section>

<section class="vr-sec" id="hizmetler">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Hizmetler</span><h2>Vinç, platform ve ağır nakliyat hizmetleri</h2><p>5 tonluk bir yükten 200 tonluk kaldırmaya kadar, işin kapsamına göre ekipman ve ekip planlıyoruz.</p></div>
  <div class="vr-svc">
{''.join(f'''   <article><figure>{foto(n)}</figure><div class="vr-svc-b"><h3>{t}</h3><p>{d}</p></div></article>
''' for n, t, d in HIZMET)}  </div>
 </div>
</section>

<section class="vr-sec vr-sec--white" id="kurumsal">
 <div class="vr-wrap vr-about">
  <div>
   <span class="vr-tag">Kurumsal</span>
   <h2>Her operasyon, sahaya çıkmadan önce planlanır</h2>
   <p>Aslan Vinç Ağır Nakliyat olarak Konya ve çevresinde inşaat, sanayi, enerji ve lojistik firmalarına vinç, platform ve ağır nakliyat hizmeti veriyoruz. Yükün ağırlığını, kaldırma yüksekliğini ve sahanın koşullarını değerlendirerek işe en uygun ekipmanı belirliyoruz.</p>
   <p>Amacımız, iş programınızı aksatmadan yükün güvenle yerine ulaşması.</p>
   <div class="vr-vals">
    <div><i>01</i><p style="margin:0"><b>Güvenilirlik</b><span>Söz verilen saatte sahada, planlanan şekilde operasyon.</span></p></div>
    <div><i>02</i><p style="margin:0"><b>Esneklik</b><span>Projeye özel ekipman seçimi ve saatlikten aylığa kiralama modelleri.</span></p></div>
    <div><i>03</i><p style="margin:0"><b>İş güvenliği</b><span>Kaldırma öncesi saha ve yük değerlendirmesi, güvenlik kurallarına uygun çalışma.</span></p></div>
   </div>
  </div>
  <figure>{foto(21)}<figcaption>{FOTO[21]}</figcaption></figure>
 </div>
</section>

<section class="vr-sec vr-sec--dark" id="ekipman">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Ekipman</span><h2>Ekipman parkı</h2><p>İşin gerektirdiği kaldırma kapasitesine ve erişime göre doğru ekipmanı yönlendiriyoruz.</p></div>
  <div class="vr-eq">
{''.join(f'   <div><em>{i:02d}</em><h3>{t}</h3><p>{d}</p></div>\n' for i, (t, d) in enumerate(EKIPMAN, 1))}  </div>
 </div>
</section>

<section class="vr-sec" id="fotograflar">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Sahadan</span><h2>Operasyonlarımızdan fotoğraflar</h2><p>Şantiye, sanayi ve şehir içi işlerden kendi ekibimizin çektiği kareler.</p></div>
  <div class="vr-gal">{galeri_ogeleri([28, 10, 8, 14, 7, 20, 16, 23])}</div>
  <p class="vr-more"><a class="vr-btn vr-btn--line" href="/galeri.html">Tüm fotoğrafları görün ({len(FOTO)})</a></p>
 </div>
</section>

<section class="vr-sec vr-sec--white" id="calisma">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Çalışma şekli</span><h2>Talepten teslime üç adım</h2></div>
  <ol class="vr-steps">
   <li><h3>Talep ve bilgi</h3><p>Yükün ağırlığı, kaldırma yüksekliği, adres ve iş tarihi bize iletilir. Fotoğraf değerlendirmeyi hızlandırır.</p></li>
   <li><h3>Değerlendirme ve teklif</h3><p>Uygun ekipman belirlenir, gerekirse saha keşfi yapılır ve teklif iletilir.</p></li>
   <li><h3>Operasyon</h3><p>Ekipman belirlenen saatte sahada olur; kaldırma ve taşıma planlandığı şekilde tamamlanır.</p></li>
  </ol>
 </div>
</section>

<section class="vr-sec" id="yorumlar">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Müşteri yorumları</span><h2>Hizmet alan müşterilerimiz ne diyor</h2></div>
  <div class="vr-rev">
{''.join(f'   <blockquote><p>“{y}”</p><cite>Müşteri yorumu · {k}</cite></blockquote>\n' for y, k in YORUM)}  </div>
 </div>
</section>

<section class="vr-sec vr-sec--white" id="bolge">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Hizmet bölgesi</span><h2>Konya merkez ve ilçeleri</h2></div>
  <div class="vr-area">
   <div><b>Selçuklu</b><span>Merkez ilçe</span></div>
   <div><b>Meram</b><span>Merkez ilçe</span></div>
   <div><b>Karatay</b><span>Merkez ilçe</span></div>
   <div><b>Konya OSB</b><span>Organize sanayi ve Büsan</span></div>
  </div>
  <p>Konya Organize Sanayi Bölgesi, Büsan ve il genelinde Akşehir, Beyşehir, Çumra, Ereğli, Ilgın, Kadınhanı, Karapınar, Kulu, Sarayönü, Seydişehir, Cihanbeyli ve diğer ilçelerde operasyon planlıyoruz.</p>
 </div>
</section>

<section class="vr-sec" id="sss">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Sık sorulan sorular</span><h2>Vinç kiralama hakkında</h2></div>
  <div class="vr-faq">
{''.join(f'   <details><summary>{s}</summary><p>{c}</p></details>\n' for s, c in SSS)}  </div>
 </div>
</section>

<section class="vr-sec vr-sec--dark" id="teklif">
 <div class="vr-wrap">
  <div class="vr-head"><span class="vr-tag">Teklif talebi</span><h2>Projeniz için teklif alın</h2><p>Formu doldurup gönderin; talebiniz hazır bir WhatsApp mesajı olarak açılır, tek dokunuşla bize iletilir. Dilerseniz doğrudan arayabilirsiniz.</p></div>
  <div class="vr-quote">
   <div class="vr-contact">
    <a href="tel:{TEL_E164}">{IKON['tel']}<span><small>Telefon</small><b>{TEL}</b></span></a>
    <a href="https://wa.me/{WA}" target="_blank" rel="noopener">{IKON['wa']}<span><small>WhatsApp</small><b>{TEL}</b></span></a>
    <div>{IKON['pin']}<span><small>Hizmet bölgesi</small><b>Konya ve ilçeleri</b></span></div>
   </div>
   <form class="vr-form" id="vr-teklif" novalidate>
    <label>Ad soyad / Firma<input name="ad" autocomplete="name"></label>
    <label>Telefon<input name="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="05xx xxx xx xx"><span class="vr-err">Lütfen geçerli bir cep telefonu girin (05xx xxx xx xx).</span></label>
    <label class="vr-full">Hizmet<select name="hizmet">
     <option>Ağır vinç (5–200 ton)</option><option>Vinçli kamyon (hiyap)</option><option>Ağır nakliyat</option><option>Manitou (telehandler)</option><option>Forklift</option><option>Manlift (6–30 m)</option><option>Sepetli platform (30–60 m)</option><option>Oto kurtarma</option><option>Konteyner / makine taşıma</option>
    </select></label>
    <label class="vr-unit">Yük ağırlığı<input name="ton" inputmode="decimal"><i>ton</i></label>
    <label class="vr-unit">Kaldırma yüksekliği<input name="metre" inputmode="decimal"><i>m</i></label>
    <label>İlçe<select name="ilce"><option value="">Seçin</option><option>Selçuklu</option><option>Meram</option><option>Karatay</option><option>Konya OSB</option><option>Diğer ilçe</option></select></label>
    <label>Planlanan tarih<input name="tarih" type="date"></label>
    <label class="vr-full">İş tanımı<textarea name="is" rows="3" placeholder="Örn. 3 tonluk jeneratörün çatıya kaldırılması"></textarea></label>
    <div class="vr-full vr-form-act"><button class="vr-btn vr-btn--wa" type="submit">{IKON['wa']}WhatsApp ile Teklif Gönder</button><a class="vr-btn vr-btn--line" href="tel:{TEL_E164}">{IKON['tel']}Telefonla Görüşün</a></div>
    <p class="vr-full vr-note">Bilmediğiniz alanları boş bırakabilirsiniz; ayrıntıları görüşmede netleştiririz.</p>
   </form>
  </div>
 </div>
</section>
"""
    h += son(LB)
    return h


def galeri():
    baslik = "Vinç ve Platform Fotoğrafları | Aslan Vinç Ağır Nakliyat"
    aciklama = f"Aslan Vinç Ağır Nakliyat'ın Konya'daki vinç, Manitou, manlift, sepetli platform, oto kurtarma ve ağır nakliyat operasyonlarından {len(FOTO)} fotoğraf."
    sema = jsonld({"@context": "https://schema.org", "@graph": [
        {"@type": "ImageGallery", "name": AD + " fotoğrafları", "url": SITE + "/galeri.html",
         "about": {"@id": SITE + "/#isletme"},
         "image": [{"@type": "ImageObject", "contentUrl": f"{SITE}/img/foto/vinc-{n:02d}.webp", "caption": FOTO[n]} for n in FOTO]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Fotoğraflar", "item": SITE + "/galeri.html"}]},
    ]})
    h = bas(baslik, aciklama, "/galeri.html", ek_head=sema)
    h += f"""<section class="vr-page-h"><div class="vr-wrap"><p class="vr-crumb"><a href="/">Ana sayfa</a> / Fotoğraflar</p><h1>Sahadan fotoğraflar</h1><p>Vinç, Manitou, manlift, sepetli platform, oto kurtarma ve ağır nakliyat operasyonlarımızdan kareler. Büyütmek için fotoğrafa dokunun.</p></div></section>
<section class="vr-sec"><div class="vr-wrap"><div class="vr-gal vr-gal--full">{galeri_ogeleri(list(FOTO))}</div></div></section>
"""
    h += son(LB)
    return h


def belge(yol, baslik, h1, govde):
    h = bas(f"{baslik} | {AD}", f"{AD} {baslik.lower()}.", yol, robots="noindex,follow")
    h += f"""<section class="vr-page-h"><div class="vr-wrap"><p class="vr-crumb"><a href="/">Ana sayfa</a> / {h1}</p><h1>{h1}</h1><p>Son güncelleme: {datetime.date.today().strftime('%d.%m.%Y')}</p></div></section>
<section class="vr-sec"><div class="vr-wrap"><div class="vr-doc">{govde}</div></div></section>
"""
    return h + son()


ILETISIM = f'<p>Telefon ve WhatsApp: <a href="tel:{TEL_E164}">{TEL}</a><br>Web: vinckirala.net.tr<br>Hizmet bölgesi: Konya</p>'

KVKK = f"""<p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun ("KVKK") 10. maddesi uyarınca, veri sorumlusu sıfatıyla {AD} tarafından hazırlanmıştır.</p>
<h2>1. Veri sorumlusu</h2>{ILETISIM}
<h2>2. İşlenen kişisel veriler</h2>
<table><tr><th>Kategori</th><th>Veriler</th></tr>
<tr><td>Kimlik</td><td>Ad soyad, firma adı</td></tr>
<tr><td>İletişim</td><td>Telefon numarası, WhatsApp yazışmaları, iş adresi</td></tr>
<tr><td>Talep bilgisi</td><td>Talep edilen hizmet, yük bilgileri, iş tarihi ve tanımı</td></tr>
<tr><td>İşlem güvenliği</td><td>IP adresi, tarayıcı/cihaz bilgisi (barındırma sağlayıcısının sunucu kayıtları)</td></tr></table>
<h2>3. İşleme amaçları</h2>
<ul><li>Teklif verilmesi, sözleşmenin kurulması ve hizmetin ifası,</li><li>Müşteri ile iletişim ve talep yönetimi,</li><li>Bilgi ve işlem güvenliğinin sağlanması,</li><li>Hukuki yükümlülüklerin yerine getirilmesi.</li></ul>
<h2>4. Hukuki sebepler</h2>
<p>Kişisel verileriniz KVKK m.5/2 uyarınca; (c) bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması, (ç) veri sorumlusunun hukuki yükümlülüğünü yerine getirmesi ve (f) ilgili kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla veri sorumlusunun meşru menfaati hukuki sebeplerine dayanılarak işlenir.</p>
<h2>5. Toplama yöntemi</h2>
<p>Veriler; telefon görüşmeleri, WhatsApp yazışmaları ve web sitesindeki teklif formu aracılığıyla, kısmen otomatik ve kısmen otomatik olmayan yollarla toplanır.</p>
<h2>6. Aktarım</h2>
<p>Kişisel verileriniz yukarıdaki amaçlarla sınırlı olarak; hizmet aldığımız barındırma, iletişim (WhatsApp/Meta) ve reklam ölçümü (Google) sağlayıcılarına ve yetkili kamu kurum ve kuruluşlarına aktarılabilir. Bu sağlayıcıların bir kısmının sunucuları yurt dışında bulunduğundan, söz konusu aktarımlar KVKK m.9'a uygun olarak gerçekleştirilir.</p>
<h2>7. Haklarınız (KVKK m.11)</h2>
<ul><li>Kişisel verilerinizin işlenip işlenmediğini öğrenme ve işlenmişse bilgi talep etme,</li><li>İşlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme,</li><li>Yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme,</li><li>Eksik veya yanlış işlenmişse düzeltilmesini isteme,</li><li>KVKK m.7 çerçevesinde silinmesini veya yok edilmesini isteme,</li><li>Düzeltme ve silme işlemlerinin aktarılan üçüncü kişilere bildirilmesini isteme,</li><li>Münhasıran otomatik sistemlerle analiz edilmesi sonucu aleyhinize bir sonucun ortaya çıkmasına itiraz etme,</li><li>Kanuna aykırı işleme nedeniyle zarara uğramanız hâlinde zararın giderilmesini talep etme.</li></ul>
<h2>8. Başvuru</h2>
<p>Haklarınıza ilişkin taleplerinizi yukarıdaki iletişim kanallarından bize iletebilirsiniz. Başvurular en geç 30 gün içinde ücretsiz olarak sonuçlandırılır.</p>"""

GIZLILIK = f"""<p>Bu politika, vinckirala.net.tr web sitesini ziyaret ettiğinizde ve bizimle telefon ya da WhatsApp üzerinden iletişime geçtiğinizde kişisel verilerinizin nasıl işlendiğini açıklar.</p>
<h2>Hangi bilgileri topluyoruz</h2>
<p><b>Sizin ilettiğiniz bilgiler:</b> Teklif formunu doldurduğunuzda ad soyad veya firma adı, talep edilen hizmet, yük ağırlığı, kaldırma yüksekliği, ilçe, tarih ve iş tanımı. Form bu bilgileri sunucumuzda saklamaz; bilgiler cihazınızda bir WhatsApp mesajına dönüştürülür ve yalnızca siz gönderirseniz bize ulaşır.</p>
<p><b>İletişim kayıtları:</b> Bizi aradığınızda veya WhatsApp'tan yazdığınızda telefon numaranız ve yazışma içeriği.</p>
<p><b>Sunucu kayıtları:</b> Siteyi barındıran sağlayıcının güvenlik amacıyla tuttuğu IP adresi ve tarayıcı bilgileri.</p>
<h2>Bilgileri ne için kullanıyoruz</h2>
<ul><li>Teklif hazırlamak, iş planlamak ve sizinle iletişim kurmak,</li><li>Hizmetin ifası ve faturalandırma,</li><li>Yasal yükümlülüklerimizi yerine getirmek.</li></ul>
<h2>Bilgileri kimlerle paylaşıyoruz</h2>
<p>Kişisel verilerinizi satmıyoruz. Veriler yalnızca hizmetin sunulması için gerekli ölçüde barındırma (hosting) sağlayıcısı, WhatsApp (Meta), reklam ölçümü için Google ve yasal olarak yetkili kamu kurumlarıyla paylaşılabilir.</p>
<h2>Saklama süresi</h2>
<p>Veriler, işlendikleri amaç için gerekli süre ve ilgili mevzuatta öngörülen süreler boyunca saklanır, ardından silinir veya anonim hâle getirilir.</p>
<h2>Haklarınız</h2>
<p>6698 sayılı Kanun kapsamındaki haklarınız ve başvuru yolu <a href="/kvkk-aydinlatma-metni.html">KVKK Aydınlatma Metni</a>'nde açıklanmıştır.</p>
<h2>İletişim</h2>{ILETISIM}"""

CEREZ = f"""<p>Bu politika, vinckirala.net.tr sitesinde kullanılan çerezleri açıklar.</p>
<h2>Çerez nedir</h2>
<p>Çerezler, bir web sitesini ziyaret ettiğinizde tarayıcınıza kaydedilen küçük metin dosyalarıdır.</p>
<h2>Kullandığımız çerezler</h2>
<p>Sitemizde Google Ads dönüşüm ölçümü (Google etiketi) kullanılır. Bu etiket, reklamlarımızı tıklayarak gelen ziyaretçilerin telefon, WhatsApp veya teklif formu ile bize ulaşıp ulaşmadığını ölçmek için Google'a ait çerezler (ör. _gcl_au) yerleştirebilir. Bu bilgiler kimliğinizi doğrudan belirlemek için kullanılmaz. Ayrıntılar: <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">Google reklam teknolojileri</a>.</p>
<h2>Tercihlerinizi yönetme</h2>
<p>Tarayıcı ayarlarınızdan çerezleri dilediğiniz zaman görüntüleyebilir ve silebilirsiniz.</p>
<h2>İletişim</h2>{ILETISIM}"""


def hata404():
    h = bas(f"Sayfa bulunamadı | {AD}", "Aradığınız sayfa bulunamadı.", "/404.html", robots="noindex")
    h += f"""<section class="vr-page-h"><div class="vr-wrap"><h1>Sayfa bulunamadı</h1><p>Aradığınız sayfa taşınmış ya da kaldırılmış olabilir.</p><div class="vr-hero-cta"><a class="vr-btn vr-btn--red" href="/">Ana sayfaya dönün</a><a class="vr-btn vr-btn--ghost" href="tel:{TEL_E164}">{TEL}</a></div></div></section>
"""
    return h + son()


def yaz(ad, icerik):
    with open(os.path.join(KOK, ad), "w", encoding="utf-8", newline="\n") as f:
        f.write(icerik)
    print("yazıldı:", ad)


SAYFALAR = [("/", 1.0, "weekly"), ("/galeri.html", 0.7, "monthly"),
            ("/gizlilik-politikasi.html", 0.2, "yearly"), ("/kvkk-aydinlatma-metni.html", 0.2, "yearly"), ("/cerez-politikasi.html", 0.2, "yearly")]

if __name__ == "__main__":
    yaz("index.html", ana_sayfa())
    yaz("galeri.html", galeri())
    yaz("kvkk-aydinlatma-metni.html", belge("/kvkk-aydinlatma-metni.html", "KVKK Aydınlatma Metni", "KVKK Aydınlatma Metni", KVKK))
    yaz("gizlilik-politikasi.html", belge("/gizlilik-politikasi.html", "Gizlilik Politikası", "Gizlilik Politikası", GIZLILIK))
    yaz("cerez-politikasi.html", belge("/cerez-politikasi.html", "Çerez Politikası", "Çerez Politikası", CEREZ))
    yaz("404.html", hata404())
    img_xml = "".join(f"<image:image><image:loc>{SITE}/img/foto/vinc-{n:02d}.webp</image:loc></image:image>" for n in FOTO)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for yol, pr, fr in SAYFALAR:
        if "politika" in yol or "kvkk" in yol:
            continue
        ek = img_xml if yol == "/galeri.html" else f"<image:image><image:loc>{SITE}/img/og.jpg</image:loc></image:image>"
        sm.append(f"  <url><loc>{SITE}{yol}</loc><lastmod>{BUGUN}</lastmod><changefreq>{fr}</changefreq><priority>{pr}</priority>{ek}</url>")
    sm.append("</urlset>\n")
    yaz("sitemap.xml", "\n".join(sm))
    yaz("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    yaz("llms.txt", f"""# {AD}

> Konya merkez ve ilçelerinde 5–200 ton vinç hizmeti, vinçli kamyon (hiyap), forklift, Manitou (telehandler), 6–30 m manlift ve 30–60 m sepetli platform kiralama, oto kurtarma ve ağır nakliyat. Saatlik, günlük, haftalık ve aylık kiralama.

- Telefon / WhatsApp: {TEL} (https://wa.me/{WA})
- Hizmet bölgesi: Konya (Selçuklu, Meram, Karatay, Konya OSB, Büsan ve il genelindeki ilçeler)

## Sayfalar
- [Ana sayfa]({SITE}/): hizmetler, ekipman parkı, çalışma şekli, hizmet bölgesi, sık sorulan sorular, teklif formu
- [Fotoğraflar]({SITE}/galeri.html): sahadan {len(FOTO)} operasyon fotoğrafı

## Hizmetler
""" + "".join(f"- {t}: {d}\n" for _, t, d in HIZMET) + "\n## Sık sorulan sorular\n" + "".join(f"- S: {s}\n  C: {c}\n" for s, c in SSS))
    yaz("site.webmanifest", json.dumps({"name": AD, "short_name": "Aslan Vinç", "start_url": "/", "display": "standalone",
                                        "background_color": "#15171c", "theme_color": "#c8231b",
                                        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                                                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]},
                                       ensure_ascii=False, indent=1))
    yaz("logo.svg", '<svg xmlns="http://www.w3.org/2000/svg" ' + LOGO[5:])
    yaz("CNAME", "vinckirala.net.tr\n")
    yaz(".nojekyll", "")
