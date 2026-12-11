#!/usr/bin/env python3
"""Generator strony Górska Zatoka.
Składa wspólny nagłówek/stopkę z treścią podstron i zapisuje gotowe pliki HTML.
Struktura adresów jest taka sama jak na starym WordPressie, więc stare linki działają:
  /  /nasza-oferta/  /galeria-zdjec/  /atrakcje/  /kontakt/
Uruchom:  python3 build.py   (zapisuje do folderu site/)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
# W repozytorium (css/ obok skryptu) strony powstają na miejscu; inaczej w folderze site/.
OUT = HERE if os.path.isdir(os.path.join(HERE, "css")) else os.path.join(HERE, "site")

def ver(rel):
    """Krótki skrót zawartości pliku – dopisywany do linku (?v=...), żeby przeglądarki
    nie trzymały starej wersji CSS/JS (hosting ustawia cache na rok)."""
    import hashlib
    try:
        with open(os.path.join(OUT, rel), "rb") as f:
            return hashlib.md5(f.read()).hexdigest()[:8]
    except OSError:
        return "1"

TEL = "667 704 872"
TEL_LINK = "+48667704872"
MAIL = "gorskazatoka57550@gmail.com"
IG = "https://www.instagram.com/gorskazatoka/"
ADR1 = "Stary Gierałtów 6 e, f, g"
ADR2 = "57-550 Stronie Śląskie"
DOMAIN = "https://gorskazatoka.pl"

# ---------- ikony (proste, liniowe SVG) ----------
def ic(name):
    p = {
        "house": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
        "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.4 3-5.4 6-5.4s5.4 2 6 5.4"/><circle cx="17" cy="9" r="2.4"/><path d="M16.5 14.2c2.4.2 4 1.9 4.5 4.8"/>',
        "tub": '<path d="M3 12h18v2a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6z"/><path d="M8 8c0-1.2 1-1.6 1-2.8S8 3.6 8 3.6M12 8c0-1.2 1-1.6 1-2.8S12 3.6 12 3.6M16 8c0-1.2 1-1.6 1-2.8s-1-1.6-1-1.6"/>',
        "fire": '<path d="M12 3c1 3.2 5 5 5 10a5 5 0 0 1-10 0c0-2.6 1.4-3.8 2.4-5 .3 1.6 1 2.6 2 3 0-3 .6-5.4.6-8z"/><path d="M5 21h14"/>',
        "fish": '<path d="M3 12c3-4.5 8-6 12-3.5L20 5v14l-5-3.5C11 18 6 16.5 3 12z"/><circle cx="8" cy="11" r=".8" fill="currentColor"/>',
        "tree": '<path d="M12 3 6 11h3l-4 6h14l-4-6h3z"/><path d="M12 17v4"/>',
        "mountain": '<path d="M2 20 9 7l4 6 2.5-3.5L22 20z"/><path d="m7.6 9.6 1.4 1.4 1.6-1.6"/>',
        "snow": '<path d="M12 2v20M4.2 6.5l15.6 11M4.2 17.5l15.6-11"/><path d="m9.5 3.5 2.5 2 2.5-2M9.5 20.5l2.5-2 2.5 2"/>',
        "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1" fill="currentColor"/>',
        "kitchen": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M8 6h.01M11 6h.01M8 13v4"/>',
        "tv": '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M8 21h8M12 17v4"/>',
        "shower": '<path d="M5 21V7a4 4 0 0 1 8 0"/><path d="M10 10h6"/><path d="M11 14v.01M13 16v.01M15 14v.01M17 16v.01M13 19v.01M17 19v.01"/>',
        "dish": '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 6h3"/>',
        "view": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
        "heat": '<path d="M12 14V4a2 2 0 0 0-4 0v10a4 4 0 1 0 4 0z"/><path d="M16 6h4M16 10h4M16 14h3"/>',
        "boat": '<path d="M3 15h18l-2.5 4.5h-13z"/><path d="M12 3v12M12 4l6 9H12"/>',
        "play": '<path d="M4 21V5M20 21V5M4 5h16"/><path d="M9 5v8M15 5v8"/><path d="M8 13h2v3H8zM14 13h2v3h-2z"/>',
        "ball": '<circle cx="12" cy="12" r="9"/><path d="M3.5 9.5c3 1 6 .6 8.5-1.5M12 3c-1 3 .2 6.6 2.2 9M7 20c.4-3.6 3-6.6 6.6-7.6M20.6 14c-2.6-.6-5.6.4-7.4 2.6"/>',
        "grill": '<path d="M4 9h16a8 8 0 0 1-16 0z"/><path d="M8 17l-2 4M16 17l2 4M12 17v4M9 5c0-1 1-1 1-2M14 5c0-1 1-1 1-2"/>',
        "heart": '<path d="M12 20s-7.5-4.6-9.2-9.4C1.7 7.4 3.8 4.5 7 4.5c2 0 3.4 1.2 5 3 1.6-1.8 3-3 5-3 3.2 0 5.3 2.9 4.2 6.1C19.5 15.4 12 20 12 20z"/>',
        "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
        "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
        "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".9" fill="currentColor"/>',
        "bike": '<circle cx="6" cy="16" r="3.5"/><circle cx="18" cy="16" r="3.5"/><path d="M6 16l4-8h5l3 8M10 8l2 8h-6M14 5h2"/>',
        "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
        "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    }[name]
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>')

ARR = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

LOGO_SVG = ('<svg viewBox="0 0 60 36" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M2 26 17 6l8 10 6-7 13 17"/><path d="m13 11.5 4 3 3.5-3"/>'
            '<path d="M2 31c4 0 4-2.5 8-2.5s4 2.5 8 2.5 4-2.5 8-2.5 4 2.5 8 2.5 4-2.5 8-2.5 4 2.5 8 2.5"/>'
            '</svg>')

NAV = [
    ("", "Strona główna", "home"),
    ("nasza-oferta/", "Oferta", "oferta"),
    ("galeria-zdjec/", "Galeria", "galeria"),
    ("atrakcje/", "Atrakcje w okolicy", "atrakcje"),
    ("kontakt/", "Kontakt", "kontakt"),
]

def btn(href, label, cls=""):
    return f'<a class="btn {cls}" href="{href}">{label}<span class="arr">{ARR}</span></a>'

def page(key, p, title, desc, body, path, og_img="img/z-gory.jpg"):
    menu = "".join(
        f'<li><a href="{p}{h or "./"}"{" aria-current=\"page\"" if k == key else ""}>{t}</a></li>'
        for h, t, k in NAV
    )
    return f'''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/{og_img}">
<meta property="og:url" content="{DOMAIN}/{path}">
<meta name="theme-color" content="#191200">
<link rel="icon" href="{p}favicon.ico?v=2" sizes="any">
<link rel="icon" href="{p}img/favicon-32-bursztyn.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{p}img/apple-touch-icon-bursztyn.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400&family=Inter:wght@400;500;600&display=swap&subset=latin-ext" rel="stylesheet">
<link rel="stylesheet" href="{p}css/style.css?v={ver("css/style.css")}">
</head>
<body>
<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="logo" href="{p}./"><img src="{p}img/logo-gorska-zatoka-bursztyn.png" width="950" height="201" alt="Górska Zatoka – Twoja przystań w sercu gór"></a>
    <nav aria-label="Menu główne"><ul class="menu">{menu}</ul></nav>
    <a class="btn btn--solid nav-cta" href="{p}kontakt/">Zarezerwuj pobyt</a>
    <button class="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
  </div>
</header>
<main id="tresc">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="logo logo--foot" href="{p}./"><img src="{p}img/logo-gorska-zatoka-bursztyn.png" width="950" height="201" alt="Górska Zatoka – Twoja przystań w sercu gór" loading="lazy"></a>
        <p style="margin-top:18px">Trzy całoroczne domki nad stawem w Starym Gierałtowie, w otoczeniu Gór Złotych, Gór Bialskich i Masywu Śnieżnika.</p>
      </div>
      <div><h4>Strona</h4><ul>{"".join(f'<li><a href="{p}{h or "./"}">{t}</a></li>' for h, t, k in NAV)}</ul></div>
      <div><h4>Kontakt</h4><ul>
        <li><a href="tel:{TEL_LINK}">{TEL}</a></li>
        <li><a href="mailto:{MAIL}">{MAIL}</a></li>
        <li><a href="{IG}" target="_blank" rel="noopener">Instagram @gorskazatoka</a></li>
      </ul></div>
      <div><h4>Adres</h4><ul><li>Domki Górska Zatoka</li><li>{ADR1}</li><li>{ADR2}</li></ul></div>
    </div>
    <div class="foot-bottom"><span>© <span id="rok">2026</span> Górska Zatoka</span><span>Odkryj Sudety. Odpocznij w Górskiej Zatoce.</span></div>
  </div>
</footer>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Podgląd zdjęcia">
  <button class="lb-btn lb-close" aria-label="Zamknij">✕</button>
  <button class="lb-btn lb-prev" aria-label="Poprzednie">‹</button>
  <img alt="">
  <button class="lb-btn lb-next" aria-label="Następne">›</button>
  <figcaption></figcaption>
</div>
{'<script src="' + p + 'js/galeria-dane.js?v=' + ver('js/galeria-dane.js') + '"></script>' if key == "galeria" else ""}
<script src="{p}js/main.js?v={ver("js/main.js")}"></script>
</body>
</html>
'''

def page_hero(p, img, eyebrow, title, lead):
    return f'''<section class="page-hero">
  <img src="{p}img/{img}" alt="">
  <div class="wrap">
    <span class="eyebrow">{eyebrow}</span>
    <h1>{title}</h1>
    <p>{lead}</p>
  </div>
</section>'''

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# =====================================================================
# STRONA GŁÓWNA
# =====================================================================
def home():
    p = ""
    body = f'''
<section class="hero">
  <div class="hero-bg">
    <img class="is-active" src="img/panorama-lato.jpg" alt="Górska Zatoka latem — staw, wiata i góry">
    <img src="img/otoczenie-duzego-domku.jpg" alt="Zielony ogród i staw przy dużym domku" loading="lazy">
    <img src="img/z-gory.jpg" alt="Górska Zatoka z lotu ptaka — domki nad stawem" loading="lazy">
    <img src="img/wiata-grillowa-zima.jpg" alt="Słoneczna zima nad zamarzniętym stawem" loading="lazy">
  </div>
  <div class="wrap hero-inner">
    <h1>Twoja przystań w sercu gór</h1>
    <p class="hero-lead">Trzy całoroczne domki nad stawem w Starym Gierałtowie — z prywatną balią, ogniskiem i lasem tuż za rogiem.</p>
    <div class="hero-bottom">
      <ul class="hero-feats">
        <li>{ic("tub")}Balia przy każdym domku</li>
        <li>{ic("fish")}Staw z łódką i rowerkami</li>
        <li>{ic("tree")}Wejście prosto do lasu</li>
        <li>{ic("snow")}Otwarte cały rok</li>
      </ul>
      <a class="feat-card" href="nasza-oferta/">
        <img src="img/thumbs/duzy-domek.jpg" alt="">
        <span><small>Dla dużej grupy</small><b>Domek 12-osobowy</b><span class="loc">Stary Gierałtów, Sudety</span></span>
        <span class="arr">{ARR}</span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split intro">
    <div class="reveal">
      <span class="eyebrow">O nas</span>
      <h2>Czas płynie tu nieco wolniej</h2>
      <p class="small">Wyobraź sobie poranek z filiżanką kawy na tarasie nad wodą, dzień pełen górskich przygód i wieczór spędzony w gorącej balii pod rozgwieżdżonym niebem. Z dala od miejskiego zgiełku, w otoczeniu lasów, gór i natury.</p>
      {btn("nasza-oferta/", "Poznaj ofertę")}
    </div>
    <div class="reveal">
      <p class="big">Kameralny kompleks trzech komfortowych domków nad brzegiem stawu, w sercu Sudetów Wschodnich — dla aktywnych i dla tych, którzy chcą po prostu odpocząć.</p>
      <div class="stats">
        <div>{ic("house")}<b>3</b><span>całoroczne domki</span></div>
        <div>{ic("users")}<b>24</b><span>miejsca noclegowe</span></div>
        <div>{ic("tub")}<b>3</b><span>prywatne balie</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap duo">
    <div class="cream-card reveal">
      <h2>Dlaczego Górska Zatoka?</h2>
      <ul class="why">
        <li><span class="ic">{ic("tub")}</span><div><b>Balia i ognisko na wyłączność</b><p>Przy każdym domku gorąca balia i miejsce na ognisko — w cenie pobytu, o każdej porze roku.</p></div></li>
        <li><span class="ic">{ic("boat")}</span><div><b>Staw tuż pod tarasem</b><p>Pomosty, łódka, tratwy, rowerki wodne i wędkowanie w zarybionym stawie.</p></div></li>
        <li><span class="ic">{ic("heart")}</span><div><b>Miejsce do bycia razem</b><p>Do 24 osób na miejscu — idealnie na rodzinne wakacje, wyjazd z przyjaciółmi czy kilka rodzin naraz.</p></div></li>
      </ul>
    </div>
    <a class="photo reveal" href="img/brzeg-przy-duzym.jpg" data-lightbox>
      <img src="img/brzeg-przy-duzym.jpg" alt="Brzeg stawu przy dużym domku jesienią" loading="lazy">
    </a>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">Domki</span><h2>Przytulnie, cicho, po swojemu</h2></div>
      <p>Naturalne drewno, przestrzeń do wspólnego spędzania czasu i bliskość przyrody. Łącznie możemy gościć aż 24 osoby.</p>
    </div>
    <div class="houses">
      <article class="house reveal">
        <div class="house-img"><img src="img/domki-nad-stawem-lato.jpg" alt="Domki 6-osobowe nad stawem latem" loading="lazy"><span class="house-badge">2 domki</span></div>
        <div class="house-body">
          <h3>Domki 6-osobowe</h3>
          <p>Dwa przytulne domki z tarasem z widokiem na staw i góry, w pełni wyposażoną kuchnią i własną balią.</p>
          <ul class="chips"><li>do 6 osób</li><li>taras nad wodą</li><li>balia</li><li>miejsce na ognisko</li></ul>
        </div>
      </article>
      <article class="house reveal">
        <div class="house-img"><img src="img/duzy-domek.jpg" alt="Duży domek 12-osobowy latem" loading="lazy" style="object-position:50% 45%"><span class="house-badge">1 domek</span></div>
        <div class="house-body">
          <h3>Domek 12-osobowy</h3>
          <p>Przestronny domek dla większej rodziny lub paczki przyjaciół — dużo miejsca przy wspólnym stole i własna balia.</p>
          <ul class="chips"><li>do 12 osób</li><li>przestronny salon</li><li>balia</li><li>miejsce na ognisko</li></ul>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">W każdym domku</span><h2>Wszystko, czego potrzebujesz</h2></div>
    </div>
    <div class="amen reveal">
      <div>{ic("wifi")}<b>Bezpłatne Wi-Fi</b><p>Internet w każdym domku.</p></div>
      <div>{ic("kitchen")}<b>Wyposażona kuchnia</b><p>W pełni umeblowana, ze zmywarką.</p></div>
      <div>{ic("shower")}<b>Łazienka</b><p>Prysznic i toaleta na parterze, toaleta na piętrze.</p></div>
      <div>{ic("tv")}<b>Telewizja</b><p>Odbiornik w części jadalnianej.</p></div>
      <div>{ic("view")}<b>Taras z widokiem</b><p>Na Śnieżnik, Góry Złote i Góry Bialskie.</p></div>
      <div>{ic("heat")}<b>Własne ogrzewanie</b><p>Niezależne ogrzewanie elektryczne.</p></div>
      <div>{ic("tub")}<b>Balia ogrodowa</b><p>Na wyłączność gości domku, w cenie.</p></div>
      <div>{ic("fire")}<b>Miejsce na ognisko</b><p>Przy każdym domku.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">Na miejscu</span><h2>Więcej niż nocleg</h2></div>
      <p>Nie musisz planować każdej chwili. Dzieci odkrywają zabawę na świeżym powietrzu, dorośli odpoczywają nad wodą.</p>
    </div>
    <div class="tiles">
      <a class="tile t-a reveal" href="img/z-gory.jpg" data-lightbox><img src="img/thumbs/z-gory.jpg" alt="Staw z pomostami z lotu ptaka" loading="lazy"><span>Staw z pomostami</span></a>
      <a class="tile t-b reveal" href="img/rowerek-staw.jpg" data-lightbox><img src="img/thumbs/rowerek-staw.jpg" alt="Rowerek wodny na stawie" loading="lazy" style="object-position:50% 38%"><span>Łódka i rowerki wodne</span></a>
      <a class="tile t-c reveal" href="img/plac-zabaw-2.jpg" data-lightbox><img src="img/thumbs/plac-zabaw-2.jpg" alt="Plac zabaw" loading="lazy"><span>Dwa place zabaw</span></a>
      <a class="tile t-d reveal" href="img/wiata-grillowa.jpg" data-lightbox><img src="img/thumbs/wiata-grillowa.jpg" alt="Wiata grillowa" loading="lazy"><span>Wiata grillowa</span></a>
      <a class="tile t-e reveal" href="img/gra-na-boisku.jpg" data-lightbox><img src="img/thumbs/gra-na-boisku.jpg" alt="Boisko" loading="lazy" style="object-position:50% 60%"><span>Boisko</span></a>
      <a class="tile t-f reveal" href="img/ognisko-zima.jpg" data-lightbox><img src="img/thumbs/ognisko-zima.jpg" alt="Balia i ognisko przy domku zimą" loading="lazy"><span>Balie i ogniska</span></a>
      <a class="tile t-g reveal" href="img/lodka-staw.jpg" data-lightbox><img src="img/thumbs/lodka-staw.jpg" alt="Wędkowanie z łódki" loading="lazy" style="object-position:50% 70%"><span>Wędkowanie</span></a>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">Cały rok</span><h2>Każda pora roku jest dobra</h2></div>
      <p>Wakacje nad wodą, złota jesień, ferie na nartach czy święta w drewnianym domku.</p>
    </div>
    <div class="seasons">
      <div class="season reveal"><img src="img/thumbs/balon-nad-stawem.jpg" alt="Lato nad stawem" loading="lazy"><div><b>Lato</b><p>Staw, łódka, rowerki wodne i długie wieczory przy ognisku.</p></div></div>
      <div class="season reveal"><img src="img/thumbs/domki-kwiaty.jpg" alt="Jesień w Górskiej Zatoce" loading="lazy"><div><b>Jesień</b><p>Złote lasy i górskie szlaki bez tłumów.</p></div></div>
      <div class="season reveal"><img src="img/thumbs/wiata-grillowa-zima.jpg" alt="Zima w Górskiej Zatoce" loading="lazy"><div><b>Zima</b><p>Stoki Czarnej Góry, biegówki i gorąca balia po powrocie.</p></div></div>
      <div class="season reveal"><img src="img/thumbs/swieta.jpg" alt="Święta w domku" loading="lazy"><div><b>Święta</b><p>Rodzinne chwile w ciepłym, drewnianym wnętrzu.</p></div></div>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap cta reveal">
    <p>Z dala od zgiełku, w otoczeniu gór i lasów. Przyjedź i poczuj, jak dobrze być bliżej natury.</p>
    <h2>Obudź się nad wodą, a dzień zakończ w balii pod gwiazdami.</h2>
    {btn("kontakt/", "Sprawdź dostępność")}
  </div>
</section>
'''
    return page("home", p, "Górska Zatoka — całoroczne domki z balią nad stawem w Sudetach",
                "Trzy całoroczne domki na wynajem nad stawem w Starym Gierałtowie (Stronie Śląskie). Prywatna balia, ognisko, łódka, place zabaw. Do 24 osób.",
                body, "")

# =====================================================================
# NASZA OFERTA
# =====================================================================
def oferta():
    p = "../"
    body = page_hero(p, "z-gory.jpg", "Nasza oferta", "Górska Zatoka – Twoja przystań w sercu gór",
                     "Kameralny kompleks trzech komfortowych, całorocznych domków nad brzegiem stawu w Starym Gierałtowie.") + f'''
<section class="section">
  <div class="wrap">
    <div class="block reveal">
      <div class="prose">
        <span class="eyebrow">Witaj w Górskiej Zatoce</span>
        <h2>Z dala od miejskiego zgiełku</h2>
        <p>Wyobraź sobie poranek z filiżanką kawy na tarasie nad wodą, dzień pełen górskich przygód i wieczór spędzony w gorącej balii pod rozgwieżdżonym niebem. Z dala od miejskiego zgiełku, w otoczeniu lasów, gór i natury, czas płynie nieco wolniej.</p>
        <p>Górska Zatoka to kameralny kompleks trzech komfortowych, całorocznych domków na wynajem, położony w malowniczym Starym Gierałtowie, w sercu Sudetów Wschodnich, w otoczeniu Gór Złotych, Gór Bialskich i Masywu Śnieżnika. Wyjątkowe położenie nad brzegiem stawu sprawia, że jest to idealne miejsce zarówno na aktywny wypoczynek, jak i błogi relaks.</p>
      </div>
      <a class="block-img" href="{p}img/ksiazka-na-tarasie.jpg" data-lightbox><img src="{p}img/ksiazka-na-tarasie.jpg" alt="Poranek z książką na tarasie nad stawem" loading="lazy"></a>
    </div>

    <div class="block rev reveal">
      <div class="prose">
        <span class="eyebrow">Domki</span>
        <h2>Komfortowe domki w górach</h2>
        <p>Do dyspozycji naszych gości oddajemy trzy przytulne, komfortowo urządzone domki:</p>
        {ul(["<strong>dwa domki 6-osobowe,</strong>", "<strong>jeden przestronny domek 12-osobowy.</strong>"])}
        <p>Łącznie możemy gościć aż 24 osoby, dlatego Górska Zatoka doskonale sprawdzi się podczas rodzinnych wakacji, weekendów z przyjaciółmi czy wspólnych wyjazdów kilku rodzin.</p>
        <p>Przytulne wnętrza, naturalne drewno, przestrzeń do wspólnego spędzania czasu oraz bliskość przyrody pozwolą Ci poczuć się swobodnie i odpocząć na własnych zasadach.</p>
      </div>
      <a class="block-img wide" href="{p}img/salon-maly-f.jpg" data-lightbox><img src="{p}img/salon-maly-f.jpg" alt="Drewniane wnętrze domku z salonem i jadalnią" loading="lazy"></a>
    </div>

    <div class="block reveal">
      <div class="prose">
        <span class="eyebrow">Balia</span>
        <h2>Prywatna balia – relaks o każdej porze roku</h2>
        <p>Po całym dniu na górskich szlakach, rowerowych trasach czy stokach narciarskich zanurz się w gorącej wodzie i pozwól sobie na chwilę odprężenia.</p>
        <p>Przy każdym domku znajduje się balia ogrodowa na wyłączność oraz miejsce na ognisko. To idealne warunki do długich rozmów, wspólnych wieczorów i odpoczynku na świeżym powietrzu, niezależnie od pory roku.</p>
        <span class="note">Korzystanie z balii oraz miejsca na ognisko jest wliczone w cenę pobytu.</span>
      </div>
      <a class="block-img wide" href="{p}img/ognisko-zima.jpg" data-lightbox><img src="{p}img/ognisko-zima.jpg" alt="Gorąca balia i ognisko przy domku zimą" loading="lazy" style="object-position:50% 55%"></a>
    </div>

    <div class="block rev reveal">
      <div class="prose">
        <span class="eyebrow">Atrakcje na miejscu</span>
        <h2>Więcej niż nocleg – atrakcje na wyciągnięcie ręki</h2>
        <p>Górska Zatoka to miejsce, w którym nie musisz planować każdej chwili. Na terenie naszego obiektu znajdziesz mnóstwo możliwości spędzania wolnego czasu – zarówno dla dzieci, jak i dorosłych. Do dyspozycji naszych gości są:</p>
        {ul(["malowniczy staw z rybami i pomostami,", "łódka, tratwy i rowerki wodne,", "możliwość wędkowania,", "dwa place zabaw dla dzieci,", "boisko do gier i zabaw,", "wiata grillowa,", "miejsca na ognisko,", "balie ogrodowe na wyłączność,", "przestrzeń zielona do wypoczynku na świeżym powietrzu."])}
        <p>Podczas gdy najmłodsi odkrywają uroki zabawy na świeżym powietrzu, dorośli mogą odpocząć nad wodą, oddać się wędkowaniu lub po prostu cieszyć się pięknem otaczającej przyrody.</p>
      </div>
      <a class="block-img" href="{p}img/rowerek-staw.jpg" data-lightbox><img src="{p}img/rowerek-staw.jpg" alt="Rowerek wodny na stawie" loading="lazy"></a>
    </div>

    <div class="block reveal">
      <div class="prose">
        <span class="eyebrow">Razem</span>
        <h2>Miejsce stworzone do bycia razem</h2>
        <p>Rodzinne wakacje, weekend z przyjaciółmi, aktywny urlop w górach, ferie zimowe czy spontaniczna ucieczka od codzienności – każda okazja jest dobra, by odwiedzić Górską Zatokę.</p>
        <p>To miejsce, w którym dzieci odkrywają świat poza ekranem, dorośli zapominają o codziennym pośpiechu, a wspólnie spędzony czas zamienia się w piękne wspomnienia.</p>
        <p><strong>Przyjedź, odpocznij i poczuj, jak dobrze jest być bliżej natury.</strong></p>
        <div style="margin-top:26px">{btn(p + "kontakt/", "Zapytaj o termin")}</div>
      </div>
      <a class="block-img" href="{p}img/sniadanie.jpg" data-lightbox><img src="{p}img/sniadanie.jpg" alt="Wspólne śniadanie z bliskimi" loading="lazy"></a>
    </div>
  </div>
</section>
'''
    return page("oferta", p, "Nasza oferta — domki 6- i 12-osobowe z balią | Górska Zatoka",
                "Dwa domki 6-osobowe i domek 12-osobowy nad stawem w Starym Gierałtowie. Prywatna balia i ognisko w cenie, łódka, rowerki wodne, place zabaw.",
                body, "nasza-oferta/", "img/ognisko-zima.jpg")

# =====================================================================
# GALERIA
# =====================================================================
def galeria():
    p = "../"
    cats = [("wszystkie", "Wszystkie"), ("domki", "Domki"), ("wnetrza", "Wnętrza"),
            ("teren", "Staw i teren"), ("zima", "Zima"), ("chwile", "Chwile")]
    filt = "".join(f'<button type="button" data-kat="{k}" aria-pressed="{"true" if k == "wszystkie" else "false"}">{t}</button>' for k, t in cats)
    body = page_hero(p, "staw-z-gory-lato.jpg", "Galeria zdjęć", "Zobacz Górską Zatokę",
                     "Domki, wnętrza, staw i okolica — o każdej porze roku. Kliknij zdjęcie, aby je powiększyć.") + f'''
<section class="section">
  <div class="wrap">
    <div class="filters" role="group" aria-label="Filtruj zdjęcia">{filt}</div>
    <div class="masonry" id="galeria" data-base="{p}"></div>
    <noscript><p class="muted">Galeria wymaga włączonej obsługi JavaScript.</p></noscript>
  </div>
</section>
'''
    return page("galeria", p, "Galeria zdjęć | Górska Zatoka — domki nad stawem w Sudetach",
                "Zdjęcia domków, wnętrz, stawu i okolicy Górskiej Zatoki w Starym Gierałtowie — latem, jesienią i zimą.",
                body, "galeria-zdjec/", "img/z-gory.jpg")

# =====================================================================
# ATRAKCJE W OKOLICY
# =====================================================================
def atrakcje():
    p = "../"
    def card(title, text, alt=""):
        a = f'<span class="alt">{alt}</span>' if alt else ""
        return f'<article class="card reveal">{a}<h3>{title}</h3><p>{text}</p></article>'

    peaks = "".join([
        card("Czernica", "Szczyt z wieżą widokową, na który prowadzą szlaki ze Starego Gierałtowa.", "1083 m n.p.m."),
        card("Łysiec", "Nasza ulubiona góra, która spogląda dumnie na Górską Zatokę. Trasę znajdziesz na naszych social mediach.", "964 m n.p.m."),
        card("Śnieżnik", "Najwyższy szczyt polskiej części Sudetów Wschodnich, z charakterystyczną wieżą widokową i piękną panoramą okolicy.", "1425 m n.p.m."),
        card("Kowadło i Rudawiec", "Dwa szczyty należące do Korony Gór Polski, doskonałe na wycieczkę z pobliskich Bielic.", "Korona Gór Polski"),
        card("Trojak", "Malownicze formacje skalne i platforma widokowa górująca nad Lądkiem-Zdrojem.", "Skałki i widoki"),
        card("Bielice i Góry Bialskie", "Kraina rozległych lasów i urokliwych szlaków, nazywana niekiedy sudeckimi Bieszczadami.", "Dzika przyroda"),
    ])
    sights = "".join([
        card("Jaskinia Niedźwiedzia w Kletnie", "Jedna z najpiękniejszych jaskiń w Polsce, zachwycająca niezwykłymi formacjami skalnymi, bogatą szatą naciekową i tajemniczym podziemnym światem. To obowiązkowy punkt podczas pobytu w naszej okolicy. Ze względu na duże zainteresowanie warto wcześniej zarezerwować bilety.", "Kletno"),
        card("Stara Kopalnia Uranu w Kletnie", "Podziemna trasa turystyczno-edukacyjna, podczas której można poznać historię dawnego górnictwa oraz zobaczyć naturalnie występujące minerały. Fascynująca wyprawa w głąb ziemi dla małych i dużych odkrywców.", "Kletno"),
        card("Muzeum Ziemi w Kletnie", "Miejsce pełne geologicznych ciekawostek, minerałów i skamieniałości, które pozwala poznać niezwykłą historię naszej planety.", "Kletno"),
        card("Zalew w Starej Morawie", "Malowniczy zbiornik wodny otoczony górami, doskonały na letni wypoczynek, plażowanie, spacery i aktywności nad wodą. To świetna propozycja na ciepłe, słoneczne dni.", "Stara Morawa"),
        card("Wapiennik Łaskawy Kamień", "Zabytkowy piec wapienniczy, w którym historia przemysłu spotyka się ze sztuką i przyrodą. Wyjątkowy obiekt z artystycznym klimatem i ogrodem japońskim.", "Stara Morawa"),
        card("Czarna Góra Resort", "Miejsce atrakcyjne nie tylko zimą. W sezonie letnim można skorzystać z kolei linowej, tras rowerowych oraz zjeżdżalni grawitacyjnej Czarna Żmija, która dostarcza emocji zarówno dzieciom, jak i dorosłym.", "Sienna"),
        card("Lądek-Zdrój", "Jedno z najstarszych uzdrowisk w Polsce, zachwycające zabytkową architekturą, klimatycznymi uliczkami i terenami spacerowymi. Warto odwiedzić część zdrojową, charakterystyczny Zakład Przyrodoleczniczy Wojciech, zabytkowy rynek oraz arboretum.", "Uzdrowisko"),
    ])
    body = page_hero(p, "jesien.jpg", "Atrakcje w okolicy", "Odkryj uroki Sudetów",
                     "Dzika przyroda, górskie krajobrazy, bogata historia i liczne atrakcje — każdy dzień możesz spędzić inaczej.") + f'''
<section class="section">
  <div class="wrap">
    <div class="block reveal">
      <div class="prose">
        <span class="eyebrow">Dolina Białej Lądeckiej</span>
        <h2>Wyjątkowy zakątek Sudetów Wschodnich</h2>
        <p>Górska Zatoka położona jest w malowniczej dolinie Białej Lądeckiej, w otoczeniu Gór Złotych, Gór Bialskich i Masywu Śnieżnika. To wyjątkowy zakątek Sudetów Wschodnich, w którym dzika przyroda, górskie krajobrazy, bogata historia i liczne atrakcje turystyczne tworzą idealne warunki do wypoczynku.</p>
        <p>Niezależnie od tego, czy jesteś miłośnikiem górskich wędrówek, rowerowych przygód, sportów zimowych, czy szukasz ciekawych miejsc na rodzinne wycieczki – tutaj każdy dzień możesz spędzić inaczej.</p>
      </div>
      <a class="block-img wide" href="{p}img/z-gory.jpg" data-lightbox><img src="{p}img/z-gory.jpg" alt="Górska Zatoka w dolinie Białej Lądeckiej" loading="lazy"></a>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">Szlaki</span><h2>Górskie wędrówki i bliskość natury</h2></div>
      <p>Odkryj mniej znane, a niezwykle urokliwe zakątki Sudetów. Rozległe lasy, malownicze doliny, górskie potoki i kameralne szlaki pozwalają odpocząć od tłumów.</p>
    </div>
    <div class="cards">{peaks}</div>
    <p class="muted reveal" style="margin-top:26px">W okolicy znajdziesz zarówno krótkie trasy odpowiednie na rodzinne spacery, jak i wymagające szlaki dla doświadczonych piechurów.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="block rev reveal">
      <div class="prose">
        <span class="eyebrow">Rower</span>
        <h2>Sudety na dwóch kółkach</h2>
        <p>Ziemia Kłodzka to prawdziwy raj dla miłośników rowerów. Zróżnicowany teren, leśne drogi, malownicze podjazdy i specjalnie przygotowane trasy pozwalają odkrywać region na wiele sposobów.</p>
        {ul(["<strong>Singletrack Glacensis</strong> – rozbudowana sieć jednokierunkowych tras rowerowych wijących się wśród sudeckich lasów.",
             "<strong>Bike Park Czarna Góra</strong> – propozycja dla miłośników kolarstwa górskiego i bardziej wymagających zjazdów.",
             "<strong>Rychlebské stezky</strong> – popularne trasy MTB po czeskiej stronie granicy.",
             "<strong>Lokalne trasy rowerowe</strong> – spokojniejsze wycieczki przez Stary i Nowy Gierałtów, Bielice oraz okoliczne górskie doliny."])}
        <p>Niezależnie od tego, czy wybierasz rower górski, elektryczny, czy preferujesz rekreacyjną jazdę, w naszej okolicy nie zabraknie inspiracji na kolejne wyprawy.</p>
      </div>
      <a class="block-img" href="{p}img/lezak-nad-stawem.jpg" data-lightbox><img src="{p}img/lezak-nad-stawem.jpg" alt="Leżak nad stawem latem" loading="lazy"></a>
    </div>

    <div class="block reveal">
      <div class="prose">
        <span class="eyebrow">Zima</span>
        <h2>Zimowe szaleństwo w górach</h2>
        <p>Zimą okolica Górskiej Zatoki zamienia się w malowniczą, śnieżną krainę. To doskonałe miejsce zarówno dla miłośników narciarstwa zjazdowego, jak i osób preferujących spokojniejsze zimowe aktywności.</p>
        {ul(["<strong>Czarna Góra Resort</strong> – jeden z największych ośrodków narciarskich w regionie, oferujący trasy o różnym stopniu trudności.",
             "<strong>Stacja Narciarska Kamienica</strong> – propozycja dla rodzin i osób rozpoczynających przygodę z narciarstwem.",
             "<strong>Narciarstwo biegowe w Górach Bialskich</strong> – rozległa sieć tras prowadzących przez zaśnieżone lasy i polsko-czeskie pogranicze.",
             "<strong>Paprsek w Czechach</strong> – popularny cel wycieczek na nartach biegowych, dostępny trasami z okolic Bielic.",
             "<strong>Zimowe wędrówki, sanki i skitury</strong> – dla wszystkich, którzy chcą odkrywać góry również poza stokami narciarskimi."])}
        <p>A po dniu spędzonym na śniegu? Powrót do przytulnego domku i rozgrzewająca kąpiel w prywatnej balii to idealne zakończenie zimowej przygody.</p>
      </div>
      <a class="block-img" href="{p}img/male-domki-zima.jpg" data-lightbox><img src="{p}img/male-domki-zima.jpg" alt="Domki zimą w słońcu" loading="lazy"></a>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap">
    <div class="sec-head reveal">
      <div><span class="eyebrow">W pobliżu</span><h2>Najciekawsze atrakcje turystyczne</h2></div>
    </div>
    <div class="cards">{sights}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="block rev reveal">
      <div class="prose">
        <span class="eyebrow">Z dziećmi</span>
        <h2>Rodzinne przygody i atrakcje dla dzieci</h2>
        <p>Sudety to świetny kierunek na rodzinny urlop. W naszej okolicy nie brakuje miejsc, w których nauka łączy się z zabawą, a wspólne odkrywanie świata dostarcza niezapomnianych wrażeń. Na rodzinne wycieczki szczególnie polecamy:</p>
        {ul(["<strong>Kopalnię Złota w Złotym Stoku</strong> – podziemne korytarze, wodospad, kolejkę górniczą i fascynujące opowieści o poszukiwaczach złota.",
             "<strong>SOWA w Złotym Stoku</strong> – interaktywną przestrzeń odkrywania, eksperymentowania i nauki poprzez zabawę.",
             "<strong>Czarną Żmiję na Czarnej Górze</strong> – zjeżdżalnię grawitacyjną dla miłośników mocniejszych wrażeń.",
             "<strong>Ogród Bajek w Międzygórzu</strong> – urokliwe miejsce pełne drewnianych postaci i bajkowych motywów."])}
        <p>A jeśli któregoś dnia nie będziecie mieli ochoty na wycieczkę, również na terenie Górskiej Zatoki czekają na Was place zabaw, boisko, łódka, tratwy, rowerki wodne i wiele przestrzeni do wspólnego spędzania czasu.</p>
      </div>
      <a class="block-img" href="{p}img/plac-zabaw-2.jpg" data-lightbox><img src="{p}img/plac-zabaw-2.jpg" alt="Plac zabaw w Górskiej Zatoce" loading="lazy"></a>
    </div>

    <div class="block reveal">
      <div class="prose">
        <span class="eyebrow">Dalej</span>
        <h2>Odkryj Ziemię Kłodzką i czeskie pogranicze</h2>
        <p>Górska Zatoka to również doskonała baza wypadowa do dalszych zakątków regionu. Planując dłuższy pobyt, warto uwzględnić w swoich wycieczkach:</p>
        {ul(["Międzygórze i Wodospad Wilczki,", "Twierdzę Kłodzko i Podziemną Trasę Turystyczną,", "Pałac Marianny Orańskiej w Kamieńcu Ząbkowickim,", "Twierdzę Srebrna Góra,", "Park Narodowy Gór Stołowych, Szczeliniec Wielki i Błędne Skały,", "czeską miejscowość Dolní Morava z licznymi atrakcjami i mostem Sky Bridge."])}
        <p>Każde z tych miejsc ma swój wyjątkowy charakter i jest kolejnym powodem, by zostać w Sudetach nieco dłużej.</p>
      </div>
      <a class="block-img" href="{p}img/balon-nad-stawem.jpg" data-lightbox><img src="{p}img/balon-nad-stawem.jpg" alt="Balon nad stawem" loading="lazy"></a>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap closing reveal">
    <span class="eyebrow">W swoim rytmie</span>
    <h2>Odkrywaj góry w swoim rytmie</h2>
    <p class="muted">Nie musisz wybierać pomiędzy aktywnym urlopem a spokojnym wypoczynkiem. W Górskiej Zatoce możesz połączyć jedno z drugim. Zdobywaj górskie szczyty, odkrywaj tajemnice Sudetów, próbuj nowych aktywności, a później wracaj do swojej małej przystani nad wodą.</p>
    <p class="muted">Chętnie podpowiemy Ci, które miejsca warto odwiedzić i pomożemy znaleźć atrakcje dopasowane do Twoich zainteresowań.</p>
    <p style="font-family:var(--serif);font-size:1.5rem;margin:30px 0">Odkryj Sudety. Odpocznij w Górskiej Zatoce.</p>
    {btn(p + "kontakt/", "Zaplanuj pobyt")}
  </div>
</section>
'''
    return page("atrakcje", p, "Atrakcje w okolicy — Sudety, Śnieżnik, Czarna Góra | Górska Zatoka",
                "Co zobaczyć w okolicy Starego Gierałtowa: szlaki na Czernicę i Śnieżnik, Jaskinia Niedźwiedzia, Czarna Góra, Singletrack Glacensis, atrakcje dla dzieci.",
                body, "atrakcje/", "img/jesien.jpg")

# =====================================================================
# KONTAKT
# =====================================================================
def kontakt():
    p = "../"
    body = page_hero(p, "otoczenie-duzego-domku.jpg", "Kontakt", "Zaplanuj swój pobyt",
                     "Skontaktuj się z nami, aby sprawdzić dostępność domków i poznać szczegóły oferty.") + f'''
<section class="section">
  <div class="wrap contact-grid">
    <div class="cream-card reveal">
      <h2>Domki Górska Zatoka</h2>
      <p style="color:var(--ink-muted);margin:0">Zadzwoń, napisz albo wyślij zapytanie przez formularz — odpowiemy najszybciej, jak to możliwe.</p>
      <ul class="contact-list">
        <li><a href="tel:{TEL_LINK}">{ic("phone")}<span><small>Telefon</small><b>{TEL}</b></span></a></li>
        <li><a href="mailto:{MAIL}">{ic("mail")}<span><small>E-mail</small><b>{MAIL}</b></span></a></li>
        <li><a href="{IG}" target="_blank" rel="noopener">{ic("ig")}<span><small>Instagram</small><b>@gorskazatoka</b></span></a></li>
        <li><a href="https://www.google.com/maps/search/?api=1&query=Stary+Giera%C5%82t%C3%B3w+6+Stronie+%C5%9Al%C4%85skie" target="_blank" rel="noopener">{ic("pin")}<span><small>Adres</small><b>{ADR1}, {ADR2}</b></span></a></li>
      </ul>
    </div>

    <form class="form reveal" id="zapytanie" data-mail="{MAIL}">
      <h2>Zapytaj o termin</h2>
      <div class="row">
        <div class="field"><label for="imie">Imię i nazwisko</label><input id="imie" name="imie" required autocomplete="name"></div>
        <div class="field"><label for="telefon">Telefon</label><input id="telefon" name="telefon" type="tel" autocomplete="tel"></div>
      </div>
      <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" required autocomplete="email"></div>
      <div class="row">
        <div class="field"><label for="przyjazd">Przyjazd</label><input id="przyjazd" name="przyjazd" type="date"></div>
        <div class="field"><label for="wyjazd">Wyjazd</label><input id="wyjazd" name="wyjazd" type="date"></div>
      </div>
      <div class="row">
        <div class="field"><label for="osoby">Liczba osób</label><input id="osoby" name="osoby" type="number" min="1" max="24"></div>
        <div class="field"><label for="domek">Domek</label>
          <select id="domek" name="domek"><option>Bez znaczenia</option><option>Domek 6-osobowy</option><option>Domek 12-osobowy</option><option>Kilka domków / cały obiekt</option></select></div>
      </div>
      <div class="field"><label for="wiadomosc">Wiadomość</label><textarea id="wiadomosc" name="wiadomosc" placeholder="Np. przyjedziemy z psem, pytanie o ferie..."></textarea></div>
      <button class="btn btn--solid" type="submit">Wyślij zapytanie</button>
      <small class="hint">Po kliknięciu otworzy się Twój program pocztowy z gotową wiadomością.</small>
    </form>
  </div>
  <div class="wrap">
    <div class="map reveal">
      <iframe src="https://www.google.com/maps?q=Stary+Giera%C5%82t%C3%B3w+6,+57-550+Stronie+%C5%9Al%C4%85skie&z=14&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mapa dojazdu do Górskiej Zatoki"></iframe>
    </div>
  </div>
</section>
'''
    return page("kontakt", p, "Kontakt i rezerwacja | Górska Zatoka — Stary Gierałtów",
                "Zarezerwuj domek w Górskiej Zatoce: tel. 667 704 872, gorskazatoka57550@gmail.com. Stary Gierałtów 6 e, f, g, 57-550 Stronie Śląskie.",
                body, "kontakt/", "img/otoczenie-duzego-domku.jpg")


def write(rel, html):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

if __name__ == "__main__":
    write("index.html", home())
    write("nasza-oferta/index.html", oferta())
    write("galeria-zdjec/index.html", galeria())
    write("atrakcje/index.html", atrakcje())
    write("kontakt/index.html", kontakt())
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{DOMAIN}/{u}</loc></url>\n" for u in ["", "nasza-oferta/", "galeria-zdjec/", "atrakcje/", "kontakt/"]) + "</urlset>\n")
    print("OK ->", OUT)
