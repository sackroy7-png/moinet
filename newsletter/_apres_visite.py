#!/usr/bin/env python3
"""Newsletter « Votre boîte est vide ? Vichy se livre chez vous » : l'e-mail d'après visite.

    python3 newsletter/_apres_visite.py

Pensée pour la problématique « séduire une nouvelle génération de clients connectés » et le persona
Camille (touriste de 32 ans, passée par la boutique historique, qui ne sait pas que l'e-shop existe).
Envoyée à qui s'inscrit en boutique avec le QR code de la carte glissée dans le sac.

Écrit newsletter/apres-visite.html (à importer dans l'outil d'e-mailing, images dans img/) et
newsletter/apres-visite-demo.html (un seul fichier, images et police intégrées, pour l'écran).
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
CADEAUX = [  # photo, nom, détail, prix, adresse, lien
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


lions = "".join(f'''<td class="col4" width="25%" valign="top" style="padding:0 5px 10px;">
          <a href="{SHOP + url}" style="display:block;background:{bg};padding:14px 6px;text-align:center;font-family:{SANS};font-size:15px;line-height:19px;font-weight:bold;color:{fg};text-decoration:none;">{taste}<br><span style="font-weight:normal;font-size:12px;">{box}</span></a>
        </td>''' for taste, box, bg, fg, url in LIONS)

specs = "".join(f'''<tr><td style="padding:0 0 22px;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        <td class="col" width="170" valign="top" style="padding-right:18px;"><img src="img/{img}.jpg" width="170" alt="" style="width:170px;max-width:100%;height:auto;"></td>
        <td class="col" valign="top">
          <h3 style="margin:2px 0 6px;font-family:{SERIF};font-weight:normal;font-size:21px;line-height:26px;color:{INK};">{name}</h3>
          <p style="margin:0;font-family:{SANS};font-size:15px;line-height:23px;color:{BODY};">{story}</p>
        </td>
      </tr></table>
    </td></tr>''' for img, name, story in SPECIALITES)

gifts = "".join(f'''<td class="col" width="262" valign="top" style="padding:0 10px 10px;">
          <a href="{SHOP + url}"><img src="img/{img}.jpg" width="242" alt="{re.sub('&nbsp;', ' ', name)}" style="width:100%;max-width:242px;height:auto;"></a>
          <h3 style="margin:14px 0 6px;font-family:{SERIF};font-weight:normal;font-size:20px;line-height:25px;color:{INK};">{name}</h3>
          <p style="margin:0 0 10px;font-family:{SANS};font-size:14px;line-height:21px;color:{MUTE};">{detail}</p>
          <p style="margin:0;font-family:{SANS};font-size:16px;line-height:22px;font-weight:bold;color:{INK};">{price} &nbsp;<a href="{SHOP + url}" style="font-weight:normal;color:{RED};">{link}</a></p>
        </td>''' for img, name, detail, price, url, link in CADEAUX)

html = f'''<!doctype html>
<html lang="fr" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>Votre boîte est vide ? Vichy se livre chez vous</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style>
  /* Newsletter Maison Moinet : l'e-mail d'après visite. Généré par newsletter/_apres_visite.py.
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
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#efe7d8;">Oui, Moinet vend en ligne : vos pastilles livrées chez vous, et l’histoire de chaque spécialité en une phrase.&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#efe7d8;">
<tr><td align="center" style="padding:24px 10px;">
<table role="presentation" class="w" width="600" cellpadding="0" cellspacing="0" style="width:600px;background:{CREAM};">

  <tr><td align="center" style="padding:10px 20px;background:#efe7d8;font-family:{SANS};font-size:12px;line-height:18px;color:{MUTE};">
    Ce message ne s’affiche pas bien&nbsp;? <a href="{{{{ mirror }}}}" style="color:{MUTE};">Le lire dans le navigateur</a>
  </td></tr>

  <!-- 1. ouverture : le besoin de Camille, racheter sans revenir à Vichy -->
  <tr><td class="full" style="background:{RED};"><a href="{SHOP}"><img src="img/v-hero.jpg" width="600" alt="Votre boîte est vide ? Vichy se livre chez vous. Les pastilles goûtées en boutique sont aussi sur notre site, livrées à domicile." style="width:600px;height:auto;"></a></td></tr>
  <tr><td class="px" style="padding:36px 48px 40px;">
    {para("Merci d’être passé nous voir à Vichy. Vous êtes reparti avec une boîte de pastilles ou un coffret&nbsp;? Bonne nouvelle&nbsp;: tout ce que vous avez goûté en boutique se commande aussi sur notre site.", BODY, 17)}
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:26px;"><tr>
      <td class="col" width="33%" valign="top" style="padding:0 10px 0 0;font-family:{SANS};font-size:14px;line-height:21px;color:{BODY};"><strong style="display:block;font-size:15px;color:{INK};">Livraison à domicile</strong>en Colissimo Suivi</td>
      <td class="col" width="33%" valign="top" style="padding:0 10px 0 0;font-family:{SANS};font-size:14px;line-height:21px;color:{BODY};"><strong style="display:block;font-size:15px;color:{INK};">Paiement sécurisé</strong>sur confiserie-moinet.fr</td>
      <td class="col" width="33%" valign="top" style="font-family:{SANS};font-size:14px;line-height:21px;color:{BODY};"><strong style="display:block;font-size:15px;color:{INK};">Les mêmes produits</strong>qu’en boutique, fabriqués à Vichy</td>
    </tr></table>
    {button("Commander en ligne", SHOP)}
  </td></tr>

  <!-- 2. racheter sa boîte « Lions » en un clic -->
  <tr><td class="px" style="padding:40px 48px 34px;background:#ffffff;border-top:1px solid #e6dccb;">
    {h2("Reprendre votre boîte « Lions »")}
    {para("500&nbsp;g de pastilles du Bassin de Vichy, 16,80&nbsp;€. Une couleur de boîte par parfum&nbsp;: choisissez le vôtre.", MUTE, 16, "0 0 20px")}
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        {lions}
    </tr></table>
  </td></tr>

  <!-- 3. savoir en 5 secondes ce qui est typique, et pourquoi -->
  <tr><td class="px" style="padding:44px 48px 22px;">
    {h2("Ce que les Vichyssois offrent, en une phrase")}
    {para("Trois spécialités, et leur histoire, pour savoir quoi rapporter (ou recommander).", MUTE, 16, "0 0 26px")}
  </td></tr>
  <tr><td class="px" style="padding:0 48px 22px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">
    {specs}
  </table></td></tr>
  <tr><td class="full"><img src="img/f-vichy.png" width="600" alt="" style="width:600px;height:auto;"></td></tr>

  <!-- 4. offrir : de beaux souvenirs, pas des gadgets -->
  <tr><td class="px" style="padding:44px 48px 22px;">
    {h2("Un souvenir à offrir, et une boîte à garder")}
    {para("Nos boîtes illustrées se gardent une fois vides. De quoi faire plaisir, et raconter votre séjour.", MUTE, 16, "0 0 6px")}
  </td></tr>
  <tr><td class="px" style="padding:0 38px 34px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        {gifts}
  </tr></table></td></tr>

  <!-- 5. une maison familiale depuis 1852 -->
  <tr><td class="full" style="background:{INK};"><img src="img/v-facade.jpg" width="600" alt="Photographie d’archive de la façade de la confiserie Moinet, rue de la Source de l’Hôpital, vers 1900." style="width:600px;height:auto;"></td></tr>
  <tr><td class="px" style="padding:36px 48px 40px;background:{INK};">
    {h2("Un morceau d’histoire de Vichy", CREAM, 30)}
    {para("En 1852, Jules Rondepierre et Marie Madeleine Moinet s’installent rue de la Source de l’Hôpital, dans l’actuelle boutique historique. La maison est toujours dirigée par la même famille, aujourd’hui à la septième génération.", "#e9e0d2", 16)}
    {button("Lire l’histoire de la maison", SITE + "maison-moinet/", CREAM, RED)}
  </td></tr>

  <!-- 6. revenir, et partager -->
  <tr><td class="px" style="padding:40px 48px 40px;">
    {h2("À votre prochain passage", INK, 30)}
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
      <td class="col" width="50%" valign="top" style="padding:0 12px 0 0;">
        <img src="img/v-pastillerie.jpg" width="250" alt="Entrée de la Pastillerie Moinet, rue Président Roosevelt à Vichy." style="width:100%;max-width:250px;height:auto;margin-bottom:12px;">
        <p style="margin:0;font-family:{SANS};font-size:14px;line-height:22px;color:{BODY};"><strong style="color:{INK};font-size:15px;">Nouveau&nbsp;: la Pastillerie Moinet</strong><br>Une boutique dédiée aux pastilles et à l’univers Moinet, ouverte en mars 2026 au 2, rue Président Roosevelt à Vichy.</p>
      </td>
      <td class="col" width="50%" valign="top" style="padding:0 0 0 12px;">
        <img src="img/v-vichy.jpg" width="250" alt="Devanture rouge de la Confiserie Moinet, rue de la Source de l’Hôpital à Vichy." style="width:100%;max-width:250px;height:auto;margin-bottom:12px;">
        <p style="margin:0;font-family:{SANS};font-size:14px;line-height:22px;color:{BODY};"><strong style="color:{INK};font-size:15px;">Partagez votre Vichy</strong><br>Une photo de votre boîte ou de la devanture&nbsp;? Retrouvez-nous sur <a href="https://www.instagram.com/maisonmoinet/" style="color:{RED};">Instagram</a> et <a href="https://www.facebook.com/maisonmoinet/" style="color:{RED};">Facebook</a>.</p>
      </td>
    </tr></table>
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
(HERE / "apres-visite.html").write_text(html, encoding="utf-8")

MIME = {".jpg": "image/jpeg", ".png": "image/png"}
demo = re.sub(r'src="img/([^"]+)"', lambda m: 'src="data:%s;base64,%s"' % (MIME[pathlib.Path(m.group(1)).suffix], base64.b64encode((HERE / "img" / m.group(1)).read_bytes()).decode()), html)
font = base64.b64encode((HERE.parent / "assets/fonts/adobe-devanagari-bold-latin.woff2").read_bytes()).decode()
demo = demo.replace("<style>", '<style>\n  @font-face { font-family: "Moinet Titres"; src: url(data:font/woff2;base64,%s) format("woff2"); }' % font, 1)
(HERE / "apres-visite-demo.html").write_text(demo, encoding="utf-8")
print("apres-visite.html et apres-visite-demo.html", round(len(demo) / 1e6, 1), "Mo")
