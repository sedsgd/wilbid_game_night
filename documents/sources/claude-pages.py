"""Prépare les copies des pages publiées sur claude.ai (les « artefacts » du projet).

    python3 documents/sources/claude-pages.py <dossier de sortie>

Une page publiée sur claude.ai ne peut charger que ses propres fichiers : elle n'a ni le dossier fonts/ du site,
ni les dossiers parents, et elle ne peut pas joindre Supabase. Ce script copie donc chaque page avec ses images
dans un dossier à part, et y change quatre choses :
  1. le lien vers fonts/fonts.css devient un lien Google Fonts (autorisé sur claude.ai), et le préchargement des polices du site disparaît ;
  2. les chemins ../../ de la lettre pointent vers ses propres copies de data.js et des images ;
  3. le client Supabase n'est pas chargé : les pages s'affichent alors sans les données en direct ;
  4. la page d'entrée reçoit une courte description pour la recherche de claude.ai.
Le dépôt reste la référence : on ne modifie jamais ces copies à la main.
"""
import os, re, shutil, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else sys.exit(__doc__)

GF = '<link href="https://fonts.googleapis.com/css2?family={}&display=swap" rel="stylesheet">'
S1 = GF.format("Syne:wght@600;700;800&family=Manrope:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1")
ID = GF.format("Syne:wght@600;700;800&family=Manrope:wght@400;600;800&family=Unbounded:wght@500;700;900&family=Inter+Tight:wght@400;600&family=Archivo:wdth,wght@62..125,400;62..125,600;62..125,900")
FONT_LINK = re.compile(r'<link rel="stylesheet" href="(?:\.\./)*fonts/fonts\.css">')
PRELOAD = re.compile(r'<link rel="preload" href="(?:\.\./)*fonts/[^"]+" as="font"[^>]*>\n')

# nom du dossier de sortie : (dossier source, pages, autres fichiers, lien polices, description pour la recherche)
PAGES = {
 "site": ("", ["index.html", "classement.html", "inscription.html", "avis.html", "partenaires.html", "legal.html"], ["data.js", "joueurs.css", "assets"], S1,
  "Site de la Wilbid Game Night, une nuit de jeux de stratégie, en français et en anglais. On y lit le programme, les règles de sept jeux et de la finale, le système de points et le classement en direct, et on s'y inscrit. Fond indigo nuit, motifs de losanges blancs, accents jaunes et rouges, affiches illustrées. Aussi appelé livret de règles, site de soirée jeux ou game night."),
 "minuteurs": ("minuteurs", ["index.html"], ["assets"], S1,
  "Minuteurs de la Wilbid Game Night : un compte à rebours par jeu, à projeter. On choisit un jeu dans le programme de la nuit, puis on lance, met en pause ou saute ses phases ; une alerte sonne à 5 minutes, à 1 minute et à la fin. Fond indigo nuit, grand médaillon et chiffres géants. Aussi appelé timer, chronomètre ou horloge de jeu."),
 "identite": ("identite", ["index.html"], [], ID,
  "Trois directions d'identité visuelle proposées pour la Wilbid Game Night : Ndop Nuit, Toghu Velours et Code du Chef, avec celle qui a été retenue. On compare pour chacune la palette, les polices, un livret, des badges et un logo, et on copie les codes couleur. Trois grandes planches de couleur dans un cadre neutre. Aussi appelé planche de tendance, moodboard ou étude de marque."),
 "identite-s2": ("identite-s2", ["index.html"], [], None,   # cette page publiée garde son propre fonts/fonts.css, qui importe Google Fonts
  "Charte de l'identité visuelle de la saison 2 de la Wilbid Game Night, appelée Toghu. On y lit le symbole, la palette, la typographie, les huit emblèmes et des exemples d'application, et on copie les codes couleur. Velours noir brodé d'orange, d'or et de rouge. Aussi appelé guide de marque, brand guide ou style guide."),
 "dossier-mj": ("documents/dossier-mj", ["index.html"], ["assets"], S1,
  "Dossier du maître du jeu de la Wilbid Game Night, en 13 pages A4. On y lit le déroulé de la nuit, les règles et le barème de chaque jeu, le fil rouge Opération Kongossa, les points, la cagnotte, le matériel et le compte à rebours de préparation. Pages blanches à l'encre indigo, avec des médaillons illustrés. Aussi appelé livret d'animation, guide de l'animateur ou game master handbook."),
 "proposition": ("documents/proposition", ["index.html"], ["assets"], S1,
  "Dossier de partenariat de la Wilbid Game Night, en 8 diapositives. On y lit le projet, le public, les huit jeux, le déroulé d'une nuit, ce qu'un partenaire apporte et reçoit, et trois formules. Diapositives indigo et blanches, avec illustrations et affiches. Aussi appelé dossier de sponsoring, pitch deck ou plaquette."),
 "lettre-sponsoring": ("documents/lettre-sponsoring", ["index.html"], ["Wilbid-lettre-sponsoring-FR.pdf", "Wilbid-Sponsoringanfrage-DE.pdf", "../../data.js", "../../assets/pattern.jpg", "../../assets/em-njangi.jpg"], S1,
  "Lettre de demande de sponsoring de la Wilbid Game Night, en français et en allemand, avec deux pages d'annexe. On remplit ses coordonnées et l'adresse du destinataire, on adapte les paragraphes, on ajoute un logo pour l'aperçu des badges, puis on imprime. Lettre A4 blanche à l'encre indigo, au format DIN 5008. Aussi appelée Sponsoringanfrage ou courrier de partenariat."),
}

for name, (src, pages, extras, fonts, search) in PAGES.items():
    dst = os.path.join(OUT, name)
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(dst)
    for page in pages:
        html = open(os.path.join(ROOT, src, page), encoding="utf-8").read()
        if fonts:
            html, n = FONT_LINK.subn(fonts, html)
            assert n == 1, f"{name}/{page} : lien fonts.css introuvable"
        html = html.replace("../../data.js", "data.js").replace("../../assets/", "assets/")
        html = PRELOAD.sub("", html)
        html = html.replace('<script src="vendor/supabase.js"></script>\n', "")
        html = html.replace('<script src="vendor/supabase.js" async onload="WB_initLive()" onerror="WB_initLive()"></script>', "<script>WB_initLive()</script>")
        if page == "index.html":
            assert len(search) < 600 and '"' not in search
            html, n = re.subn(r"(<title>[^<]*</title>)", lambda m: m.group(1) + f'\n<meta name="claude:search" content="{search}">', html, count=1)
            assert n == 1, f"{name}/{page} : balise title introuvable"
        open(os.path.join(dst, page), "w", encoding="utf-8").write(html)
    for extra in extras:
        a = os.path.normpath(os.path.join(ROOT, src, extra))
        b = os.path.join(dst, re.sub(r"^(\.\./)+", "", extra))
        os.makedirs(os.path.dirname(b), exist_ok=True)
        shutil.copytree(a, b) if os.path.isdir(a) else shutil.copy(a, b)
    files = sorted(os.path.relpath(os.path.join(d, f), dst) for d, _, fs in os.walk(dst) for f in fs)
    print(f"{name} : {len(files)} fichiers")
