# Wilbid Game Night

Le site, les outils et les documents de la Wilbid Game Night, une soirée de jeux de stratégie entre Camerounais de Bamberg, Erlangen et Nürnberg.

Tout est en HTML, CSS et JavaScript, sans dépendance à installer. Le dépôt peut être publié tel quel avec GitHub Pages.

## Contenu

| Dossier ou fichier | Ce que c'est |
| --- | --- |
| `index.html` | Le site : accueil, programme, livret de règles des 8 jeux et du jeu fil rouge (Opération Kongossa) en français et en anglais, système de points |
| `data.js` | Tous les textes du site et des règles, en `fr` et `en`. On corrige une règle ici, sans toucher au reste. Le fichier pose aussi les espaces insécables de la typographie française (avant `: ; ! ?`, dans « », entre un nombre et son unité) : on écrit donc des espaces normales |
| `classement.html` | L'appli du comptable : joueurs, tirage des équipes, missions Kongossa (tirage, cartes à imprimer, calcul des PW), saisie des PW, Kola, classement, écran projecteur, badges à imprimer |
| `minuteurs/` | Un minuteur par jeu pour le projecteur, avec les phases enchaînées et les alertes sonores (outil de l'espace organisation) |
| `inscription.html` | Le formulaire d'inscription des joueurs : prénom, affichage public, anecdotes pour « Qui est qui ? », plat, photos (FR/EN) |
| `avis.html` | Le formulaire d'avis après la soirée (FR/EN) |
| `joueurs.css` | Le style commun de ces deux pages |
| `partenaires.html` | La page « Devenir partenaire » : formules, contreparties et formulaire de contact (FR/EN) |
| `legal.html` | Mentions légales (Impressum), confidentialité (RGPD) et droits d'auteur, en français et en anglais |
| `404.html` | La page affichée par GitHub Pages pour une adresse inconnue (FR/EN), avec le retour vers l'accueil, les règles et l'inscription |
| `fonts/` | Les polices hébergées sur le site, sans appel à Google (RGPD) |
| `vendor/` | La bibliothèque supabase-js 2.45.4 (licence MIT) |
| `supabase/` | Le schéma de la base en ligne |
| `documents/dossier-mj/` | Le dossier du maître du jeu, en page web et en PDF A4 |
| `documents/proposition/` | Le dossier de partenariat, en page web et en PDF 16:9 |
| `documents/lettre-sponsoring/` | La lettre officielle de demande de sponsoring, en français et en allemand : page modifiable (nos coordonnées, adresse du destinataire, paragraphes, logo du partenaire sur l’aperçu des badges) et PDF prêts à joindre (3 pages) |
| `documents/presentation-jour-j/` | La présentation PowerPoint projetée pendant toute la soirée : accueil, programme, points, couverture et règles de chaque jeu, repas, pause, finalistes, podium, photo, remerciements, annonce de la saison 2 et au revoir. Un bouton « Minuteur » sur chaque slide de règles (et au repas, à la pause) ouvre le minuteur du bon jeu en ligne. Notes du MJ sous chaque slide |
| `documents/sources/` | Les scripts qui génèrent ces documents, voir « Régénérer les documents » plus bas |
| `identite/` | L'identité visuelle Ndop Nuit (saison 1) : les trois directions présentées, celle qui a été retenue, planches de tendance et maquettes. Ses polices sont dans `identite/fonts/` |
| `identite-s2/` | L'identité visuelle Toghu (saison 2) : charte, logo SVG et PNG, jetons `tokens.css`, visuel clé, motif, soleil et 8 emblèmes |
| `assets/` | Visuel clé, emblèmes des jeux (`em-<id>.jpg`), affiches des jeux (`art-<id>.jpg`, format 2:3), photo du matériel (`flatlay.jpg`) et motif ndop |

## Publier avec GitHub Pages

1. Dans le dépôt, ouvrir **Settings**, puis **Pages**.
2. Dans **Build and deployment**, choisir **Deploy from a branch**, la branche `main` et le dossier `/ (root)`.
3. Après une minute, le site est en ligne à l'adresse `https://<compte>.github.io/<dépôt>/`.

## L'appli de classement

### En ligne (GitHub Pages)

- Sur `sedsgd.github.io`, l'espace organisation passe par la base **Supabase** du projet (serveurs à Francfort, UE). Chaque organisateur se connecte avec son e-mail et son mot de passe ; seuls les e-mails de la table `organisers` ont accès à la soirée.
- Ajouter un organisateur : dans Supabase, **Table Editor** > `organisers` > ajouter l'e-mail en minuscules. La personne crée ensuite son compte depuis l'écran de connexion.
- La soirée est partagée entre les appareils des organisateurs et sauvegardée à chaque saisie. Le **classement public** (prénom, ville, total) s'affiche en direct sur la page d'accueil du site.
- **Nouvelle soirée** archive la soirée en cours et en ouvre une nouvelle.
- L'onglet **Inscrits** liste les inscriptions de la soirée en cours, les ajoute aux joueurs en un clic (avec le pseudo ou l'anonymat choisi pour le classement public, et un repère « pas de photo » sur le badge), imprime les anecdotes de « Qui est qui ? » mélangées avec une page de réponses, et résume les avis.
- L'onglet **Partenaires** liste les demandes envoyées depuis `partenaires.html`.
- Réglage à faire une fois dans Supabase : **Authentication** > **URL Configuration** > *Site URL* = `https://sedsgd.github.io/wilbid_game_night/classement.html`, pour que les liens de confirmation et de mot de passe oublié reviennent sur l'appli.

### Hors ligne (artefact Claude ou fichier local sans base)

- L'espace organisation est protégé par un code propre à chaque appareil. À la première ouverture, on choisit le code ; ensuite il est demandé à chaque nouvelle session du navigateur. Le bouton **Verrouiller** referme l'accès. Seule une empreinte SHA-256 du code est enregistrée.
- Les données restent dans le navigateur de l'appareil du comptable (localStorage).
- Code oublié : **Effacer cet appareil** supprime le code et les données de la soirée sur cet appareil.

### Opération Kongossa, le jeu fil rouge

- Toute la nuit, chaque joueur mène 3 missions secrètes (Mot, Action, Secret) sur 3 autres joueurs, et chaque joueur est la cible d'un chasseur de chaque type. Les règles et les 72 missions (24 par type, FR/EN) sont dans `WB_FIL` de `data.js`.
- Onglet **Kongossa** : **Tirer les missions** quand la liste des joueurs est définitive, puis **Imprimer les cartes** (une ligne de 3 cartes par joueur, à glisser dans son enveloppe).
- Les joueurs déposent les cartes paraphées ou grillées dans la boîte Kongossa (fermeture à 02h40). Le comptable la vide à chaque pause et coche chaque mission **Accomplie** ou **Grillée** : la colonne Kong. du classement se calcule seule (4 PW par mission, +3 PW pour les 3, +2 PW par chasseur démasqué, 15 PW au plus).
- Le tirage évite qu'un joueur chasse son propre chasseur (dès 7 joueurs) et qu'un Mot soit la ville d'origine de sa cible.

### Dans les deux cas

- **Minuteurs** ouvre les minuteurs des jeux, depuis la barre de l'espace organisation.
- **Écran** ouvre le classement en grand pour le vidéoprojecteur. Ouvert dans un deuxième onglet ou une deuxième fenêtre du même navigateur, il se met à jour tout seul à chaque saisie.
- **Exporter** télécharge la soirée en JSON, pour la sauvegarder ou la reprendre sur un autre appareil avec **Importer**.
- **Badges** imprime les badges 54 × 86 mm : blanc pour les joueurs, rouge pour le MJ, jaune pour l'organisation.

## Les affiches des jeux

Un jeu qui a son affiche dans `assets/art-<id>.jpg` la montre en haut de sa page, avec un bouton « Voir l'affiche ». Pour en ajouter une :

1. Exporter l'affiche du fichier Figma de la saison en JPEG 720 × 1080 px, sous le nom `assets/art-<id>.jpg` (l'`id` du jeu dans `data.js`).
2. Dans `data.js`, ajouter `art:'50% 35%'` au jeu : c'est le cadrage du détail montré dans le bandeau (position horizontale et verticale, comme `object-position` en CSS).

La présentation du jour J reprend l'affiche sur la couverture du jeu à la prochaine génération.

Les huit jeux et le fil rouge (Opération Kongossa, dans `WB_FIL`) ont chacun leur affiche.

## Régénérer les documents

Les pages et fichiers de `documents/` sont produits par des scripts. On modifie le script ou sa feuille de style, jamais le résultat.

| Document | Commande |
| --- | --- |
| Dossier du maître du jeu (page web) | `python3 documents/sources/build.py` |
| Dossier de partenariat (page web) | `python3 documents/sources/pitch.py` |
| Les quatre PDF (dossier du MJ, dossier de partenariat, lettres FR et DE) | `node documents/sources/pdf.js`, ou seulement `mj`, `proposition` ou `lettre` en argument |
| Présentation du jour J (PowerPoint) | `node documents/sources/presentation/build.js` |

Pour `pdf.js`, installer une fois Playwright : `npm install playwright` puis `npx playwright install chromium`. Pour la présentation : `npm install pptxgenjs sharp qrcode`. Les règles et le programme de la présentation viennent de `data.js` ; ceux du dossier du maître du jeu sont dans `build.py`, à corriger aux deux endroits.

Les lettres PDF sortent sans destinataire et datées du jour. Pour une lettre adressée, ouvrir `documents/lettre-sponsoring/`, remplir l'adresse, puis imprimer en PDF depuis le navigateur.

### Les copies sur claude.ai

Sept pages du projet existent aussi comme artefacts sur claude.ai : le site, les minuteurs, les deux identités, le dossier du maître du jeu, le dossier de partenariat et la lettre. Une page publiée là-bas ne charge que ses propres fichiers. `python3 documents/sources/claude-pages.py <dossier>` prépare donc une copie de chacune avec ses images : les polices passent par Google Fonts, le client Supabase est retiré (les pages s'affichent sans les données en direct) et la page d'entrée reçoit sa description pour la recherche. Ces copies se régénèrent après chaque modification du dépôt et ne se corrigent jamais à la main.

## Mentions légales

Remplir `WB_LEGAL` dans `data.js` (nom, adresse, e-mail de la personne responsable). Tant qu'un champ est vide, `legal.html` affiche « à compléter ».

## Identité visuelle

Palette : indigo nuit `#141E4A`, indigo ndop `#2B3F9E`, craie `#F4F3EF`, rouge kola `#E0452F`, jaune palmiste `#F2B705`, safou `#7A4FA3` (finale uniquement).
Polices : Syne (titres et scores), Manrope (texte), Instrument Serif italique (accents), sous licence libre OFL et hébergées dans `fonts/`, sans appel à Google.

Les planches de `identite/canvas/` viennent de Claude Design et chargent leurs images depuis cet outil : elles servent de référence et ne s'affichent pas entièrement hors de Claude. Les illustrations sources (visuel clé, motif, emblèmes, affiches des huit jeux et du fil rouge, photo du matériel) sont dans le fichier Figma de la saison.

### Saison 2, Toghu

Velours noir brodé du Grassfield. Palette : velours `#17110E`, coton `#F6EBD9`, orange toghu `#F07A1A` (accent), fil d'or `#F2B705`, rouge kola `#E0452F` (MJ), raphia `#1E8A5A` (finale uniquement).
Polices : Syne et Manrope comme en saison 1, Gloock pour les accents. Le symbole est la noix de kola entourée de seize rayons, huit longs et huit courts ; sans rayons sous 32 px.
Charte : `identite-s2/index.html`. Logo et symbole prêts à l'emploi dans `identite-s2/logo/` (SVG au texte vectorisé et PNG transparents), régénérés par `identite-s2/sources/logo.py` puis `logo-png.js`.
Illustrations et logo modifiable dans le fichier Figma « Wilbid Game Night, saison 2, identité Toghu ». Les polices de la charte sont hébergées dans `identite-s2/fonts/`.
