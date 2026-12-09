# Newsletter « Les boîtes Moinet pour les fêtes »

`fetes-2026.html` : e-mail prêt à importer dans Brevo, Mailchimp ou un autre outil d'e-mailing
(tableaux et styles en ligne, 600 px, version téléphone). Textes, prix, adresses et horaires
viennent du site actuel (prix relevés le 7 novembre 2026).

Avant l'envoi :
1. Importer les images de `img/` dans l'outil et remplacer les chemins `img/...` par leurs adresses.
2. Revérifier les prix sur confiserie-moinet.fr (surtout la réduction sur les sacs Vichy).
3. Remplacer `{{ unsubscribe }}` et `{{ mirror }}` par les balises de l'outil
   (Brevo : `{{ unsubscribe }}` et `{{ mirror }}` ; Mailchimp : `*|UNSUB|*` et `*|ARCHIVE|*`).
4. Objet proposé : « Les boîtes Moinet pour les fêtes ». Le texte d'aperçu est déjà dans l'e-mail.
5. N'envoyer qu'aux personnes qui ont accepté de recevoir la lettre (RGPD).

Maquette Figma modifiable (fichier « Maison Moinet — Newsletter fêtes 2026 ») :
https://www.figma.com/design/FlAD7jRyXFBXs6mvzEf5Zw
La carte produit y est un composant : changer sa mise en page met à jour les quatre produits.

## Deuxième newsletter : « Cette année, offrez une boîte Moinet » (fêtes)

Plus créative, pensée comme un guide cadeaux : bandeau rouge dans la police de Moinet, le coffret
« Donneuse d'Eau » ouvert avec ce qu'il contient, puis « À chacun sa boîte » (gourmands, réveillon,
collectionneurs, moins de 10 €) et les boutiques. Contenus, poids et prix relevés sur les fiches du
site le 9 décembre 2026.

- `fetes-2026-cadeaux.html` : l'e-mail à importer (images dans `img/`, préfixe `f-`).
- `fetes-2026-cadeaux-demo.html` : un seul fichier, images et police intégrées, pour la montrer à l'écran.
- `_fetes_cadeaux.py` : régénère les deux fichiers.

## Troisième newsletter : « Votre boîte est vide ? Vichy se livre chez vous » (après visite)

Adaptée à la problématique (séduire une nouvelle génération de clients connectés) et au persona
Camille, touriste de 32 ans passée par la boutique historique, qui ne sait pas que l'e-shop existe.
E-mail envoyé à qui s'inscrit en boutique grâce au QR code d'une carte glissée dans le sac.
Sections : l'e-shop existe (livraison Colissimo Suivi, paiement sécurisé) ; racheter sa boîte « Lions »
par parfum ; trois spécialités et leur histoire en une phrase ; un souvenir à offrir ; l'histoire de
la maison depuis 1852 ; la Pastillerie et les réseaux sociaux.

- `apres-visite.html` : l'e-mail à importer (images dans `img/`, préfixes `v-` et `f-`).
- `apres-visite-demo.html` : un seul fichier, images et police intégrées, pour l'écran.
- `_apres_visite.py` : régénère les deux fichiers.

## Newsletter retenue : « À Noël, offrez un morceau de Vichy » (Noël 2026, persona Camille)

Réunit les deux précédentes : la problématique (faire acheter en ligne une nouvelle génération de
clients, découverte en boutique) et les fêtes. Envoi début décembre aux clients inscrits en boutique
grâce au QR code. Sections : l'e-shop existe et livre chez vous ; « À chacun sa boîte » (une idée par
personne, l'histoire du produit en une phrase) ; petites attentions à moins de 10 € ; « Et pour vous,
après le réveillon » (racheter sa boîte « Lions ») ; l'histoire depuis 1852 ; boutiques et partage.

- `noel-2026.html` : l'e-mail à importer (images dans `img/`).
- `noel-2026-demo.html` : un seul fichier, images et police intégrées, pour l'écran.
- `_noel.py` : régénère les deux fichiers.
La photo du coffret « Donneuse d'Eau » est recadrée pour masquer une ancienne étiquette (22,90 €),
le prix actuel étant 24,90 €.
