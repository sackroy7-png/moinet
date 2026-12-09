#!/usr/bin/env python3
"""Newsletter « Cette année, offrez une boîte Moinet » (fêtes 2026).

    python3 newsletter/_fetes_cadeaux.py

Écrit newsletter/fetes-2026-cadeaux.html (à importer dans l'outil d'e-mailing, images dans img/)
et newsletter/fetes-2026-cadeaux-demo.html (un seul fichier, images et police intégrées, pour
la montrer à l'écran). Textes, contenus, poids et prix : fiches du site (vérifiés le 9 déc. 2026)."""
import base64, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://confiserie-moinet.fr/boutique-en-ligne/"
RED, CREAM, INK, BLUE, BODY, MUTE = "#d71535", "#faf5ec", "#221c19", "#2a4a96", "#3d3531", "#5b524c"
SERIF = "'Moinet Titres',Georgia,'Times New Roman',serif"
SANS = "Helvetica,Arial,sans-serif"

P = {  # id: (photo, nom, détail tiré de la fiche, prix, adresse)
    "prestige": ("f-prestige", "Boîte Prestige", "Chocolats, pâtes de fruit et tranches d’oranges confites. Le couvercle montre Vichy à l’époque romantique.", "62,80&nbsp;€", "chocolats/12521/"),
    "ballotin": ("f-ballotin", "Ballotin de chocolats", "Praliné, noir, lait, aux fruits, ganaches, gianduja. 250&nbsp;g, 375&nbsp;g ou 500&nbsp;g.", "dès 27,50&nbsp;€", "chocolats/ballotinpm/"),
    "marrons": ("f-marrons", "Boîte de marrons glacés", "Glacés dans notre atelier vichyssois. 350&nbsp;g.", "45,00&nbsp;€", "marrons-glaces/boite-marrons-glaces-350-g/"),
    "bourbonnaise": ("f-bourbonnaise", "Boîte « Bourbonnaise »", "Bonbons glacés. L’écrin en métal reproduit une publicité Moinet des années 1930.", "dès 27,20&nbsp;€", "bonbons-glaces/boite-ovale-bourbonnaise-bonbons-glaces/"),
    "lions": ("f-lions", "Boîte « Lions »", "500&nbsp;g de pastilles, une couleur par parfum. Réédition d’un décor des années 60.", "16,80&nbsp;€", "pastilles/boite-bleu-lions-pastilles/"),
    "enluminures": ("f-enluminures", "Boîte « Enluminures »", "Pastilles menthe et sucres d’orge citron, cassis, framboise et prune. Une boîte à réutiliser.", "dès 14,80&nbsp;€", "pastilles/boite-art-deco-assortiment-de-specialites-moyen-modele/"),
    "gouteuse": ("f-gouteuse", "Coffret « Goûteuse »", "Édition limitée pour les 200 ans de la pastille.", "7,50&nbsp;€", "pastilles/boite-gouteuse-%e2%98%80%ef%b8%8f%e2%9b%b2-200-ans-de-la-pastille/"),
    "source": ("f-source", "Boîte « Source »", "Mini pastilles menthe, boîte or et rouge.", "8,90&nbsp;€", "pastilles/boite-source-mini-pastilles/"),
    "magnet": ("f-magnet", "Magnet pastille", "La pastille du Bassin de Vichy, en aimant.", "5,00&nbsp;€", "pour-offrir/aimant-magnet-pastille-bassin-de-vichy/"),
}
DONNEUSE = SITE + "pour-offrir/coffret-donneuse-deau-assortiment-de-specialites-mini-pastilles-sucres-dorge-bonbons-glaces/"


LIEN = {"ballotin": "Voir le ballotin", "gouteuse": "Voir le coffret", "magnet": "Voir le magnet"}


def card(key, width):
    img, name, detail, price, url = P[key]
    voir = LIEN.get(key, "Voir la boîte")
    u = SITE + url
    return f'''<td class="col" width="{width}" valign="top" style="padding:0 10px 28px;">
          <a href="{u}"><img src="img/{img}.jpg" width="{width - 20}" alt="{re.sub('&nbsp;', ' ', name)}" style="width:100%;max-width:{width - 20}px;height:auto;"></a>
          <h3 style="margin:14px 0 6px;font-family:{SERIF};font-weight:normal;font-size:20px;line-height:25px;color:{INK};">{name}</h3>
          <p style="margin:0 0 10px;font-family:{SANS};font-size:14px;line-height:21px;color:{MUTE};">{detail}</p>
          <p style="margin:0;font-family:{SANS};font-size:16px;line-height:22px;font-weight:bold;color:{INK};">{price} &nbsp;<a href="{u}" style="font-weight:normal;color:{RED};">{voir}</a></p>
        </td>'''


def tag(text, sub):
    """étiquette cadeau : pastille rouge et titre"""
    return f'''<tr><td class="px" style="padding:44px 48px 20px;">
    <table role="presentation" cellpadding="0" cellspacing="0"><tr>
      <td style="background:{RED};padding:7px 16px;font-family:{SANS};font-size:13px;line-height:18px;font-weight:bold;color:#ffffff;">{sub}</td>
    </tr></table>
    <h2 style="margin:14px 0 0;font-family:{SERIF};font-weight:normal;font-size:30px;line-height:36px;color:{INK};">{text}</h2>
  </td></tr>'''


def row(*keys):
    w = 262 if len(keys) == 2 else 174   # 524 px utiles (600 - 2 x 38)
    return f'''<tr><td class="px" style="padding:0 38px 6px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        {"".join(card(k, w) for k in keys)}
      </tr></table></td></tr>'''


def item(n, what, weight, case):
    return f'''<tr>
      <td width="52" valign="top" style="padding:0 0 18px;"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td width="38" height="38" align="center" style="background:{CREAM};border-radius:10px;font-family:{SERIF};font-size:20px;line-height:38px;color:{RED};">{n}</td></tr></table></td>
      <td valign="top" style="padding:2px 0 18px;font-family:{SANS};font-size:16px;line-height:24px;color:#ffffff;"><strong>{what}</strong>, {weight}<br><span style="color:#ffd9df;">{case}</span></td>
    </tr>'''


html = f'''<!doctype html>
<html lang="fr" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>Cette année, offrez une boîte Moinet</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<style>
  /* Newsletter Maison Moinet, fêtes 2026 : « Cette année, offrez une boîte Moinet ».
     Généré par newsletter/_fetes_cadeaux.py. Tableaux et styles en ligne pour Brevo, Mailchimp…
     Avant l'envoi : héberger les images de img/, remplacer {{{{ unsubscribe }}}} et {{{{ mirror }}}},
     revérifier les prix sur le site. */
  body {{ margin: 0; padding: 0; background: #efe7d8; }}
  table {{ border-collapse: collapse; }}
  img {{ border: 0; display: block; line-height: 100%; outline: none; text-decoration: none; }}
  @media (max-width: 620px) {{
    .w {{ width: 100% !important; }}
    .px {{ padding-left: 22px !important; padding-right: 22px !important; }}
    .col {{ display: block !important; width: 100% !important; padding: 0 0 28px 0 !important; }}
    .full img {{ width: 100% !important; height: auto !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#efe7d8;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#efe7d8;">Un coffret ouvert, quatre idées selon la personne, et des petits cadeaux à moins de 10 €.&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#efe7d8;">
<tr><td align="center" style="padding:24px 10px;">
<table role="presentation" class="w" width="600" cellpadding="0" cellspacing="0" style="width:600px;background:{CREAM};">

  <tr><td align="center" style="padding:10px 20px;background:#efe7d8;font-family:{SANS};font-size:12px;line-height:18px;color:{MUTE};">
    Ce message ne s’affiche pas bien&nbsp;? <a href="{{{{ mirror }}}}" style="color:{MUTE};">Le lire dans le navigateur</a>
  </td></tr>

  <!-- ouverture -->
  <tr><td class="full" style="background:{RED};"><a href="{SITE}"><img src="img/f-hero.jpg" width="600" alt="Cette année, offrez une boîte Moinet. Pastilles, bonbons glacés, chocolats, marrons glacés : nos idées cadeaux pour les fêtes." style="width:600px;height:auto;"></a></td></tr>
  <tr><td class="px" style="padding:36px 48px 40px;">
    <p style="margin:0 0 24px;font-family:{SANS};font-size:17px;line-height:27px;color:{BODY};">Depuis 1852, la Maison Moinet remplit des boîtes en fer de pastilles du Bassin de Vichy, de sucres d’orge et de bonbons glacés façonnés à la main. Une fois vides, elles se gardent. Voici celles que nous vous conseillons d’offrir, selon la personne.</p>
    <table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="background:{RED};">
      <a href="{SITE}" style="display:inline-block;padding:15px 30px;font-family:{SANS};font-size:16px;line-height:20px;font-weight:bold;color:#ffffff;text-decoration:none;">Choisir une boîte</a>
    </td></tr></table>
  </td></tr>

  <!-- dans la boîte -->
  <tr><td class="full" style="background:{RED};"><a href="{DONNEUSE}"><img src="img/f-donneuse-large.jpg" width="600" alt="Le coffret « Donneuse d’Eau » ouvert : une boîte à carreaux Vichy de pastilles, une boîte dorée de sucres d’orge et un sachet de bonbons glacés." style="width:600px;height:auto;"></a></td></tr>
  <tr><td class="px" style="padding:34px 48px 40px;background:{RED};">
    <h2 style="margin:0 0 8px;font-family:{SERIF};font-weight:normal;font-size:32px;line-height:38px;color:#ffffff;">On ouvre le coffret « Donneuse d’Eau »</h2>
    <p style="margin:0 0 24px;font-family:{SANS};font-size:16px;line-height:25px;color:#ffe9ec;">Une boîte cartonnée illustrée d’une donneuse d’eau, et trois spécialités de Vichy à l’intérieur.</p>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
      {item(1, "Pastilles du Bassin de Vichy", "150&nbsp;g", "dans un écrin métal à carreaux Vichy")}
      {item(2, "Sucre d’orge de Vichy", "145&nbsp;g", "dans un écrin métal doré")}
      {item(3, "Bonbons glacés du Pays Bourbonnais", "100&nbsp;g", "faits à la main à Vichy")}
    </table>
    <table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:8px;"><tr>
      <td style="font-family:{SANS};font-size:22px;line-height:28px;font-weight:bold;color:#ffffff;padding-right:20px;">24,90&nbsp;€</td>
      <td style="background:{CREAM};"><a href="{DONNEUSE}" style="display:inline-block;padding:13px 24px;font-family:{SANS};font-size:15px;line-height:20px;font-weight:bold;color:{RED};text-decoration:none;">Offrir ce coffret</a></td>
    </tr></table>
  </td></tr>
  <tr><td class="full"><img src="img/f-vichy.png" width="600" alt="" style="width:600px;height:auto;"></td></tr>

  <!-- à chacun sa boîte -->
  <tr><td class="px" style="padding:46px 48px 0;">
    <h2 style="margin:0;font-family:{SERIF};font-weight:normal;font-size:36px;line-height:42px;color:{INK};">À chacun sa boîte</h2>
    <p style="margin:10px 0 0;font-family:{SANS};font-size:16px;line-height:25px;color:{MUTE};">Quatre idées, selon la personne à qui vous l’offrez.</p>
  </td></tr>
  {tag("Les amateurs de chocolat", "Pour les gourmands")}
  {row("prestige", "ballotin")}
  {tag("La table du réveillon", "Pour recevoir")}
  {row("marrons", "bourbonnaise")}
  {tag("Ceux qui gardent les boîtes", "Pour les collectionneurs")}
  {row("lions", "enluminures")}
  {tag("Les petites attentions", "À moins de 10&nbsp;€")}
  {row("gouteuse", "source", "magnet")}

  <!-- boutiques -->
  <tr><td class="full"><img src="img/f-vichy.png" width="600" alt="" style="width:600px;height:auto;"></td></tr>
  <tr><td class="px" style="padding:40px 48px 42px;background:{INK};">
    <h2 style="margin:0 0 10px;font-family:{SERIF};font-weight:normal;font-size:30px;line-height:36px;color:{CREAM};">Ou venez les choisir en boutique</h2>
    <p style="margin:0 0 22px;font-family:{SANS};font-size:15px;line-height:24px;color:#e9e0d2;">Six boutiques à Vichy, Clermont-Ferrand et Paris.</p>
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
      <td class="col" width="50%" valign="top" style="padding:0 16px 20px 0;font-family:{SANS};font-size:14px;line-height:22px;color:#e9e0d2;">
        <strong style="color:#ffffff;font-size:15px;">Confiserie historique, Vichy</strong><br>4, rue de la Source de l’Hôpital<br>Du lundi au samedi, 9h30–12h et 14h30–19h<br><a href="tel:+33470323177" style="color:#ffb3bf;">04 70 32 31 77</a>
      </td>
      <td class="col" width="50%" valign="top" style="padding:0 0 20px 0;font-family:{SANS};font-size:14px;line-height:22px;color:#e9e0d2;">
        <strong style="color:#ffffff;font-size:15px;">Maison Moinet, Paris</strong><br>45, rue Saint-Louis-en-l’Île<br>Du mardi au samedi, 11h–13h30 et 14h30–19h<br><a href="tel:+33142028718" style="color:#ffb3bf;">01 42 02 87 18</a>
      </td>
    </tr></table>
    <a href="https://confiserie-moinet.fr/nos-magasins/" style="font-family:{SANS};font-size:15px;line-height:22px;font-weight:bold;color:#ffffff;">Toutes les adresses et horaires</a>
  </td></tr>

  <!-- pied -->
  <tr><td class="px" align="center" style="padding:30px 48px 34px;background:{RED};font-family:{SANS};font-size:13px;line-height:20px;color:#ffffff;">
    <strong style="font-size:15px;">Maison Moinet</strong>, confiserie artisanale à Vichy, en famille depuis 1852<br>
    4, rue de la Source de l’Hôpital, 03200 Vichy<br>
    <a href="https://www.facebook.com/maisonmoinet/" style="color:#ffffff;">Facebook</a> &nbsp;&nbsp; <a href="https://www.instagram.com/maisonmoinet/" style="color:#ffffff;">Instagram</a> &nbsp;&nbsp; <a href="https://confiserie-moinet.fr/" style="color:#ffffff;">confiserie-moinet.fr</a><br><br>
    Vous recevez ce message car vous êtes inscrit à la lettre de la Maison Moinet.<br>
    <a href="{{{{ unsubscribe }}}}" style="color:#ffffff;">Se désinscrire</a>
  </td></tr>
</table>
</td></tr>
</table>
</body>
</html>
'''
(HERE / "fetes-2026-cadeaux.html").write_text(html, encoding="utf-8")

# version de démonstration : un seul fichier, images et police intégrées
MIME = {".jpg": "image/jpeg", ".png": "image/png"}
demo = re.sub(r'src="img/([^"]+)"', lambda m: 'src="data:%s;base64,%s"' % (MIME[pathlib.Path(m.group(1)).suffix], base64.b64encode((HERE / "img" / m.group(1)).read_bytes()).decode()), html)
font = base64.b64encode((HERE.parent / "assets/fonts/adobe-devanagari-bold-latin.woff2").read_bytes()).decode()
demo = demo.replace("<style>", '<style>\n  @font-face { font-family: "Moinet Titres"; src: url(data:font/woff2;base64,%s) format("woff2"); }' % font, 1)
(HERE / "fetes-2026-cadeaux-demo.html").write_text(demo, encoding="utf-8")
print("fetes-2026-cadeaux.html et fetes-2026-cadeaux-demo.html", round(len(demo) / 1e6, 1), "Mo")
