#!/usr/bin/env python3
"""Newsletter de Noël 2026 « À Noël, offrez un morceau de Vichy », pour le persona Camille.

    python3 newsletter/_noel.py

Pensée pour la problématique « séduire une nouvelle génération de clients connectés » et le persona
Camille (touriste de 32 ans, passée par la boutique historique, qui ne sait pas que l'e-shop existe).
Envoyée début décembre aux clients inscrits en boutique (QR code) : Camille, passée à Vichy en mai,
cherche ses cadeaux de Noël et ne sait pas que Moinet livre chez elle.

Écrit newsletter/noel-2026.html (à importer dans l'outil d'e-mailing, images dans img/) et
newsletter/noel-2026-demo.html (un seul fichier, images et police intégrées, pour l'écran).
Textes, dates, adresses et prix : site actuel de Moinet (prix vérifiés le 9 déc. 2026)."""
import base64, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://confiserie-moinet.fr/"
SHOP = SITE + "boutique-en-ligne/"
RED, CREAM, INK, BLUE, BODY, MUTE = "#d71535", "#faf5ec", "#221c19", "#2a4a96", "#3d3531", "#5b524c"
SERIF = "'Moinet Titres',Georgia,'Times New Roman',serif"
SANS = "Helvetica,Arial,sans-serif"
PRESTIGE_URL = SHOP + "chocolats/12521/"

LIONS = [  # parfum, couleur de la boîte, couleur du bouton, texte, adresse
    ("Menthe", "boîte bleue", "#2a4a96", "#ffffff", "pastilles/boite-bleu-lions-pastilles/"),
    ("Citron", "boîte jaune", "#f2c230", INK, "pastilles/boite-lions-jaune-pastilles-citron/"),
    ("Anis", "boîte verte", "#2f7d4f", "#ffffff", "pastilles/boite-lions-verte-pastilles-anis/"),
    ("Orange", "boîte rouge", RED, "#ffffff", "pastilles/boite-rouge-lions-pastilles-orange/"),
]
SPECIALITES = [  # photo, nom, l'histoire en une phrase (site de Moinet)
    ("v-pastilles", "La pastille du Bassin de Vichy",
     "En 1932, Rémi Moinet achète la Source Roger, à Hauterive, pour en extraire les sels minéraux : la pastille est née, et c’est encore 80&nbsp;% de notre production."),
    ("v-bonbons", "Le bonbon glacé",
     "Noisettes et amandes finement concassées, sous une fine couche de caramel : façonné un à un, à la main, dans notre atelier de Vichy."),
    ("v-sucres", "Le sucre d’orge de Vichy",
     "Citron, cassis, framboise ou prune : il accompagne la pastille dans nos boîtes « Enluminures »."),
]
CADEAUX_OLD = [  # photo, nom, détail, prix, adresse, lien
    ("f-donneuse", "Coffret « Donneuse d’Eau »", "Pastilles, sucre d’orge et bonbons glacés, chacun dans son écrin. 395&nbsp;g.", "24,90&nbsp;€",
     "pour-offrir/coffret-donneuse-deau-assortiment-de-specialites-mini-pastilles-sucres-dorge-bonbons-glaces/", "Voir le coffret"),
    ("f-enluminures", "Boîte « Enluminures »", "Pastilles et sucres d’orge, dans une boîte à garder ensuite.", "dès 14,80&nbsp;€",
     "pastilles/boite-art-deco-assortiment-de-specialites-moyen-modele/", "Voir la boîte"),
]


def button(label, url, bg=RED, fg="#ffffff"):
    return f'''<table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="background:{bg};">
      <a href="{url}" style="display:inline-block;padding:14px 26px;font-family:{SANS};font-size:16px;line-height:20px;font-weight:bold;color:{fg};text-decoration:none;">{label}</a>
    </td></tr></table>'''


def h2(text, color=INK, size=32):
    return f'<h2 style="margin:0 0 10px;font-family:{SERIF};font-weight:normal;font-size:{size}px;line-height:{size + 6}px;color:{color};">{text}</h2>'


def para(text, color=BODY, size=16, margin="0 0 22px"):
    return f'<p style="margin:{margin};font-family:{SANS};font-size:{size}px;line-height:{round(size * 1.55)}px;color:{color};">{text}</p>'



IDEES = [  # étiquette, titre, photo, nom, histoire en une phrase (fiche du site), prix, adresse, lien
    ("Pour votre mère", "Le coffret qui raconte Vichy", "n-donneuse", "Coffret « Donneuse d’Eau »",
     "Pastilles dans un écrin à carreaux Vichy, sucre d’orge dans un écrin doré, bonbons glacés du Pays Bourbonnais. 395&nbsp;g.",
     "24,90&nbsp;€", "pour-offrir/coffret-donneuse-deau-assortiment-de-specialites-mini-pastilles-sucres-dorge-bonbons-glaces/", "Voir le coffret"),
    ("Pour les gourmands", "Les amateurs de chocolat", "f-prestige", "Boîte Prestige",
     "Chocolats, pâtes de fruit et tranches d’oranges confites, faits à Vichy. Le couvercle montre Vichy à l’époque romantique.",
     "62,80&nbsp;€", "chocolats/12521/", "Voir la boîte"),
    ("Pour le réveillon", "La table de fête", "f-marrons", "Boîte de marrons glacés",
     "Des marrons sélectionnés puis glacés dans notre atelier vichyssois. 350&nbsp;g.",
     "45,00&nbsp;€", "marrons-glaces/boite-marrons-glaces-350-g/", "Voir la boîte"),
    ("Pour les collectionneurs", "Ceux qui gardent les boîtes", "f-bourbonnaise", "Boîte « Bourbonnaise »",
     "Des bonbons glacés, dans un écrin en métal qui reproduit une publicité Moinet des années 1930.",
     "dès 27,20&nbsp;€", "bonbons-glaces/boite-ovale-bourbonnaise-bonbons-glaces/", "Voir la boîte"),
]
PETITS = [
    ("f-gouteuse", "Coffret « Goûteuse »", "Édition limitée des 200 ans de la pastille.", "7,50&nbsp;€", "pastilles/boite-gouteuse-%e2%98%80%ef%b8%8f%e2%9b%b2-200-ans-de-la-pastille/", "Voir le coffret"),
    ("f-source", "Boîte « Source »", "Mini pastilles menthe, boîte or et rouge.", "8,90&nbsp;€", "pastilles/boite-source-mini-pastilles/", "Voir la boîte"),
    ("f-magnet", "Magnet pastille", "La pastille du Bassin de Vichy, en aimant.", "5,00&nbsp;€", "pour-offrir/aimant-magnet-pastille-bassin-de-vichy/", "Voir le magnet"),
]


def idee(tag, title, img, name, story, price, url, link):
    u = SHOP + url
    return f"""<tr><td class="px" style="padding:30px 48px 6px;">
    <table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="background:{RED};padding:6px 14px;font-family:{SANS};font-size:13px;line-height:18px;font-weight:bold;color:#ffffff;">{tag}</td></tr></table>
  </td></tr>
  <tr><td class="px" style="padding:12px 48px 26px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
    <td class="col" width="220" valign="top" style="padding-right:20px;"><a href="{u}"><img src="img/{img}.jpg" width="220" alt="{re.sub('&nbsp;', ' ', name)}" style="width:220px;max-width:100%;height:auto;"></a></td>
    <td class="col" valign="top">
      <p style="margin:0 0 4px;font-family:{SANS};font-size:13px;line-height:18px;color:{MUTE};">{title}</p>
      <h3 style="margin:0 0 8px;font-family:{SERIF};font-weight:normal;font-size:22px;line-height:27px;color:{INK};">{name}</h3>
      <p style="margin:0 0 12px;font-family:{SANS};font-size:15px;line-height:23px;color:{BODY};">{story}</p>
      <p style="margin:0;font-family:{SANS};font-size:17px;line-height:22px;font-weight:bold;color:{INK};">{price} &nbsp;<a href="{u}" style="font-weight:normal;color:{RED};">{link}</a></p>
    </td>
  </tr></table></td></tr>"""


idees = "".join(idee(*i) for i in IDEES)
petits = "".join(f"""<td class="col" width="174" valign="top" style="padding:0 10px 10px;">
          <a href="{SHOP + url}"><img src="img/{img}.jpg" width="154" alt="{re.sub('&nbsp;', ' ', name)}" style="width:100%;max-width:154px;height:auto;"></a>
          <h3 style="margin:12px 0 6px;font-family:{SERIF};font-weight:normal;font-size:18px;line-height:23px;color:{INK};">{name}</h3>
          <p style="margin:0 0 8px;font-family:{SANS};font-size:13px;line-height:19px;color:{MUTE};">{detail}</p>
          <p style="margin:0;font-family:{SANS};font-size:15px;line-height:21px;font-weight:bold;color:{INK};">{price} <a href="{SHOP + url}" style="font-weight:normal;color:{RED};">{link}</a></p>
        </td>""" for img, name, detail, price, url, link in PETITS)
lions = "".join(f"""<td class="col4" width="25%" valign="top" style="padding:0 5px 10px;">
          <a href="{SHOP + url}" style="display:block;background:{bg};padding:14px 6px;text-align:center;font-family:{SANS};font-size:15px;line-height:19px;font-weight:bold;color:{fg};text-decoration:none;">{taste}<br><span style="font-weight:normal;font-size:12px;">{box}</span></a>
        </td>""" for taste, box, bg, fg, url in LIONS)

html = f'''<!doctype html>
<html lang="fr" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>À Noël, offrez un morceau de Vichy</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style>
  /* Newsletter Maison Moinet : Noël 2026, persona Camille. Généré par newsletter/_noel.py.
     Avant l'envoi : héberger les images de img/, remplacer {{{{ unsubscribe }}}} et {{{{ mirror }}}},
     revérifier les prix sur le site. */
  body {{ margin: 0; padding: 0; background: #efe7d8; }}
  table {{ border-collapse: collapse; }}
  img {{ border: 0; display: block; line-height: 100%; outline: none; text-decoration: none; }}
  @media (max-width: 620px) {{
    .w {{ width: 100% !important; }}
    .px {{ padding-left: 22px !important; padding-right: 22px !important; }}
    .col {{ display: block !important; width: 100% !important; padding: 0 0 18px 0 !important; }}
    .col4 {{ display: inline-block !important; width: 48% !important; padding: 0 1% 8px !important; }}
    .full img {{ width: 100% !important; height: auto !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#efe7d8;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#efe7d8;">Nos boîtes et coffrets livrés chez vous pour Noël, une idée par personne, et des petits cadeaux à moins de 10 €.&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#efe7d8;">
<tr><td align="center" style="padding:24px 10px;">
<table role="presentation" class="w" width="600" cellpadding="0" cellspacing="0" style="width:600px;background:{CREAM};">

  <tr><td align="center" style="padding:10px 20px;background:#efe7d8;font-family:{SANS};font-size:12px;line-height:18px;color:{MUTE};">
    Ce message ne s’affiche pas bien&nbsp;? <a href="{{{{ mirror }}}}" style="color:{MUTE};">Le lire dans le navigateur</a>
  </td></tr>

  <!-- 1. ouverture : Noël + l'e-shop existe -->
  <tr><td class="full" style="background:{RED};"><a href="{SHOP}"><img src="img/n-hero.jpg" width="600" alt="À Noël, offrez un morceau de Vichy. Les spécialités goûtées en boutique, à offrir ou à vous offrir, livrées chez vous." style="width:600px;height:auto;"></a></td></tr>
  <tr><td class="px" style="padding:36px 48px 40px;">
    {para("Vous êtes passé nous voir à Vichy cette année&nbsp;? Pour vos cadeaux de Noël, pas besoin de refaire la route&nbsp;: nos boîtes et coffrets se commandent en ligne et sont livrés chez vous.", BODY, 17)}
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:26px;"><tr>
      <td class="col" width="33%" valign="top" style="padding:0 10px 0 0;font-family:{SANS};font-size:14px;line-height:21px;color:{BODY};"><strong style="display:block;font-size:15px;color:{INK};">Livraison à domicile</strong>en Colissimo Suivi</td>
      <td class="col" width="33%" valign="top" style="padding:0 10px 0 0;font-family:{SANS};font-size:14px;line-height:21px;color:{BODY};"><strong style="display:block;font-size:15px;color:{INK};">Paiement sécurisé</strong>sur confiserie-moinet.fr</td>
      <td class="col" width="33%" valign="top" style="font-family:{SANS};font-size:14px;line-height:21px;color:{BODY};"><strong style="display:block;font-size:15px;color:{INK};">Les mêmes spécialités</strong>qu’en boutique, faites à Vichy</td>
    </tr></table>
    {button("Choisir mes cadeaux", SHOP)}
  </td></tr>
  <tr><td class="full"><img src="img/f-vichy.png" width="600" alt="" style="width:600px;height:auto;"></td></tr>

  <!-- 2. guide cadeaux : une boîte par personne, l'histoire en une phrase -->
  <tr><td class="px" style="padding:44px 48px 0;">
    {h2("À chacun sa boîte", INK, 36)}
    {para("Une idée par personne, et l’histoire de chaque spécialité en une phrase&nbsp;: de quoi raconter votre séjour en l’offrant.", MUTE, 16, "0")}
  </td></tr>
  {idees}

  <!-- 3. petits cadeaux -->
  <tr><td class="px" style="padding:30px 48px 18px;background:#ffffff;border-top:1px solid #e6dccb;">
    {h2("Les petites attentions, à moins de 10&nbsp;€", INK, 28)}
    {para("Pour les collègues, les amis, ou glisser dans un paquet.", MUTE, 15, "0")}
  </td></tr>
  <tr><td class="px" style="padding:10px 38px 30px;background:#ffffff;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        {petits}
  </tr></table></td></tr>

  <!-- 4. et pour vous : racheter sa boîte, et le Nouvel An -->
  <tr><td class="px" style="padding:40px 48px 36px;background:{RED};">
    {h2("Et pour vous, après le réveillon", "#ffffff", 30)}
    {para("Les pastilles du Bassin de Vichy sont rafraîchissantes et favorisent la digestion grâce aux sels minéraux qu’elles contiennent. Votre boîte «&nbsp;Lions&nbsp;» est vide&nbsp;? Reprenez votre parfum&nbsp;: 500&nbsp;g, 16,80&nbsp;€.", "#ffe9ec", 16, "0 0 20px")}
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        {lions.replace('background:#d71535', 'background:#221c19')}
    </tr></table>
  </td></tr>

  <!-- 5. une maison familiale depuis 1852 -->
  <tr><td class="full" style="background:{INK};"><img src="img/v-facade.jpg" width="600" alt="Photographie d’archive de la façade de la confiserie Moinet, rue de la Source de l’Hôpital, vers 1900." style="width:600px;height:auto;"></td></tr>
  <tr><td class="px" style="padding:36px 48px 40px;background:{INK};">
    {h2("Offrir un morceau d’histoire", CREAM, 30)}
    {para("Depuis 1852, la confiserie est rue de la Source de l’Hôpital, à Vichy. La maison est toujours dirigée par la même famille, aujourd’hui à la septième génération.", "#e9e0d2", 16)}
    {button("Lire l’histoire de la maison", SITE + "maison-moinet/", CREAM, RED)}
  </td></tr>

  <!-- 6. boutiques et partage -->
  <tr><td class="px" style="padding:40px 48px 40px;">
    {h2("Vous êtes près de Vichy pendant les fêtes&nbsp;?", INK, 28)}
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
      <td class="col" width="50%" valign="top" style="padding:0 12px 0 0;">
        <img src="img/v-pastillerie.jpg" width="250" alt="Entrée de la Pastillerie Moinet, rue Président Roosevelt à Vichy." style="width:100%;max-width:250px;height:auto;margin-bottom:12px;">
        <p style="margin:0;font-family:{SANS};font-size:14px;line-height:22px;color:{BODY};"><strong style="color:{INK};font-size:15px;">La Pastillerie Moinet</strong><br>Notre boutique dédiée aux pastilles, ouverte en mars 2026 au 2, rue Président Roosevelt.</p>
      </td>
      <td class="col" width="50%" valign="top" style="padding:0 0 0 12px;">
        <img src="img/v-vichy.jpg" width="250" alt="Devanture rouge de la Confiserie Moinet, rue de la Source de l’Hôpital à Vichy." style="width:100%;max-width:250px;height:auto;margin-bottom:12px;">
        <p style="margin:0;font-family:{SANS};font-size:14px;line-height:22px;color:{BODY};"><strong style="color:{INK};font-size:15px;">Six boutiques</strong><br>À Vichy, Clermont-Ferrand et Paris. Horaires susceptibles d’évoluer pendant les fêtes&nbsp;: <a href="{SITE}nos-magasins/" style="color:{RED};">voir les horaires</a>.</p>
      </td>
    </tr></table>
    <p style="margin:24px 0 0;font-family:{SANS};font-size:15px;line-height:23px;color:{BODY};">Votre boîte Moinet sous le sapin&nbsp;? Partagez-la avec nous sur <a href="https://www.instagram.com/maisonmoinet/" style="color:{RED};">Instagram</a> et <a href="https://www.facebook.com/maisonmoinet/" style="color:{RED};">Facebook</a>.</p>
  </td></tr>

  <!-- pied -->
  <tr><td class="px" align="center" style="padding:30px 48px 34px;background:{RED};font-family:{SANS};font-size:13px;line-height:20px;color:#ffffff;">
    <strong style="font-size:15px;">Maison Moinet</strong>, confiserie artisanale à Vichy, en famille depuis 1852<br>
    4, rue de la Source de l’Hôpital, 03200 Vichy<br>
    <a href="{SITE}" style="color:#ffffff;">confiserie-moinet.fr</a> &nbsp;&nbsp; <a href="{SITE}nos-magasins/" style="color:#ffffff;">Nos six boutiques</a><br><br>
    Vous recevez ce message car vous vous êtes inscrit en boutique ou sur notre site.<br>
    <a href="{{{{ unsubscribe }}}}" style="color:#ffffff;">Se désinscrire</a>
  </td></tr>
</table>
</td></tr>
</table>
</body>
</html>
'''
(HERE / "noel-2026.html").write_text(html, encoding="utf-8")

MIME = {".jpg": "image/jpeg", ".png": "image/png"}
demo = re.sub(r'src="img/([^"]+)"', lambda m: 'src="data:%s;base64,%s"' % (MIME[pathlib.Path(m.group(1)).suffix], base64.b64encode((HERE / "img" / m.group(1)).read_bytes()).decode()), html)
font = base64.b64encode((HERE.parent / "assets/fonts/adobe-devanagari-bold-latin.woff2").read_bytes()).decode()
demo = demo.replace("<style>", '<style>\n  @font-face { font-family: "Moinet Titres"; src: url(data:font/woff2;base64,%s) format("woff2"); }' % font, 1)
(HERE / "noel-2026-demo.html").write_text(demo, encoding="utf-8")
print("noel-2026.html et noel-2026-demo.html", round(len(demo) / 1e6, 1), "Mo")
