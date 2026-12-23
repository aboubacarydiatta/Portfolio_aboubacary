"""
Générateur de portfolio statique pour GitHub Pages
Auteur : Aboubacary Diatta
Usage : python generate_portfolio.py
Produit : docs/index.html, docs/style.css, docs/images/ (à remplir avec vos cartes)
"""

from pathlib import Path
import html
import shutil

# ==============================================================================
# 1. DONNÉES DU PORTFOLIO (issues de PORTFOLIO.pdf)
# ==============================================================================

PROFILE = {
    "name": "Aboubacary Diatta",
    "title": "Master 1 Observation de la Terre et Géomatique (OTG) — Université de Strasbourg",
    "subtitle": "Cartographie • Télédétection • Analyse spatiale • Géostatistiques",
    "map_name": "you_be_you",
    "bio": [
        "Je suis Aboubacary Diatta, étudiant en Master 1 Observation de la Terre et Géomatique (OTG) à l'Université de Strasbourg, après une Licence de Géographie, Aménagement et Environnement à l'Université Jean Jaurès de Toulouse.",
        "Mon parcours m'a permis de développer des compétences en cartographie, télédétection, analyse spatiale, géostatistiques, ainsi qu'en synthétisation et problématisation de données géographiques. Je souhaite aujourd'hui mettre ces savoir-faire au service de projets territoriaux et environnementaux à fort impact."
    ],
    "github_url": "https://github.com/aboubacarydiatta",
    "linkedin_url": "https://www.linkedin.com/in/aboubacary-diatta-34819824b",
    "email": "aboubacarydiatta@gmail.com",
}

SECTIONS = [
    {
        "id": "master1",
        "title": "Projets Master 1 Observation de la Terre et Géomatique",
        "intro": "Cette rubrique rassemble mes travaux d'analyse spatiale avancée, de spatialisation et de géostatistiques réalisés dans le cadre du Master 1 à l'Université de Strasbourg.",
        "projects": [
            {
                "title": "Spatialisation des températures moyennes estivales en 2050 par régression linéaire et analyse des résidus (Aveyron)",
                "map_name": "spat_aveyron",
                "categorie": "Climat",
                "court": "Spatialisation des températures estivales",
                "images": ["Clusters_map", "spat_aveyron"],
                "tags": ["SAGA GIS", "QGIS", "Régression linéaire", "LISA", "TRACC-2023"],
                "contexte": "À partir des projections TRACC-2023 (ALADIN-CLIMAT, +2,7 °C sur 2046-2065), ce projet modélise les températures estivales 2050 dans l'Aveyron et vérifie l'indépendance spatiale des résidus du modèle.",
                "methodologie": "Croisement des données Météo-France/DRIAS, BD Admin Express 2025 et BD ALTI IGN (250 m) via une régression linéaire multiple (altitude, latitude) sous SAGA GIS et QGIS, suivie d'une analyse d'autocorrélation spatiale (indice de Moran et LISA).",
                "resultats": "Les températures varient de 17,00 °C à 23,34 °C selon le relief et la latitude (R² ajusté = 0,855 ; RMSEcv = 0,486 °C). L'analyse LISA révèle toutefois une structuration des erreurs : sous-estimation à l'ouest/sud (zones plus chaudes que prévu) et surestimation à l'est/nord (zones plus fraîches que prévu), avec une anomalie locale isolée."
            },
            {
                "title": "Typologie de résilience de la forêt amazonienne face à El Niño 2015-2016",
                "map_name": "LAI_nino",
                "categorie": "Télédétection",
                "court": "Typologie de résilience territoriale",
                "tags": ["QGIS", "MODIS", "LAI", "Séries temporelles"],
                "contexte": "Évaluation de la réponse et de la capacité de récupération de la forêt amazonienne à la suite de l'épisode climatique extrême El Niño de 2015-2016.",
                "methodologie": "Analyse de séries temporelles d'indice foliaire (LAI, produit NASA LP DAAC MODIS MCD15A2H v061, 500 m, composite 8 jours, tuile h12v09, 2013-2018) sous QGIS (EPSG:4326) et classification de la superficie par type de résilience.",
                "resultats": "Cartographie et quantification en hectares de quatre états forestiers : forêt résistante à la sécheresse, forêt résiliente après le choc, forêt dégradée et forêt à effet legacy (impact différé)."
            },
            {
                "title": "Diagnostic territorial de la vulnérabilité des bâtiments face au risque de glissement de terrain (La Valette)",
                "map_name": "valette_gliss",
                "categorie": "Risques naturels",
                "court": "Vulnérabilité des bâtiments",
                "annee": "2026",
                "tags": ["SIG", "Risques naturels", "BD Topo", "Vulnérabilité"],
                "contexte": "Évaluation de l'exposition et de la vulnérabilité du bâti et des infrastructures routières face au risque de glissement de terrain à La Valette.",
                "methodologie": "Croisement des données BD Topo 2004 et orthophotographies 2008 (IGN) sous SIG, délimitation de la zone à risque (avec tampon de 100 m) et calcul d'un indice synthétique pondéré de vulnérabilité des bâtiments (score de 1 à 5 : enjeu humain 50 %, usage 30 %, hauteur 20 %).",
                "resultats": "Hiérarchisation cartographique du bâti (de vulnérabilité très faible à très forte) et identification des axes de communication (routes départementales et locales) traversant directement la zone exposée."
            },
            {
                "title": "Occupation du sol par classification supervisée d'imagerie Sentinel-2A (piémont vosgien et plaine d'Alsace)",
                "map_name": "classif_spervis",
                "categorie": "Occupation du sol",
                "court": "Classification Sentinel-2A",
                "tags": ["Sentinel-2A", "Télédétection", "Classification supervisée"],
                "contexte": "Cartographie de l'occupation du sol à l'interface entre le piémont vosgien et la plaine d'Alsace pour distinguer les différents types de milieux naturels, agricoles et artificialisés.",
                "methodologie": "Traitement d'une image satellite Sentinel-2A (niveau L2A) du 29 juillet 2017 (Copernicus Open Access Hub / ESA) et application d'une classification supervisée.",
                "resultats": "Carte thématique identifiant 6 classes principales : sols nus, forêt, vignes, cultures arables, zones artificielles et eau."
            },
            {
                "title": "Densité de population en Haute-Savoie en 1860",
                "map_name": "ht_savoie_pop",
                "categorie": "Démographie",
                "court": "Densité de population en Haute-Savoie en 1860",
                "tags": ["INSEE", "Carroyage", "Démographie historique"],
                "contexte": "Représentation spatiale historique de la répartition démographique en Haute-Savoie en 1860 sur une grille régulière.",
                "methodologie": "Croisement et agrégation des données historiques de population (INSEE, 1860) sur un carroyage géographique (Grilles INSEE, 2026) et discrétisation en 5 classes de densité (de 11–50 à 400–8 497 hab./km²).",
                "resultats": "Visualisation nette des contrastes de peuplement historiques entre les fonds de vallées/pôles urbains densément peuplés et les secteurs d'altitude faiblement occupés."
            },
            {
                "title": "Interpolation des températures moyennes projetées en Bretagne à l'horizon 2100",
                "map_name": "temper_bretagne",
                "categorie": "Climat",
                "court": "Températures en Bretagne 2100",
                "tags": ["QGIS", "SAGA GIS", "IDW", "RCP8.5"],
                "contexte": "Étude du « réduit breton » visant à évaluer si la Bretagne restera un îlot de fraîcheur face au changement climatique (scénario RCP8.5, modèle ALADIN-CLIMAT / DRIAS-2020).",
                "methodologie": "Filtrage des données climatiques sous QGIS puis spatialisation continue sous SAGA GIS par pondération inverse à la distance (IDW, puissance 1) sur une grille de 1 000 m.",
                "resultats": "La carte révèle un fort gradient ouest-est : le littoral occidental reste relativement préservé (≤ 23 °C), tandis que le sud-est subit une surchauffe estivale dépassant les 30 °C."
            },
        ],
    },
    {
        "id": "licence",
        "title": "Projets Licence Géographie",
        "intro": "Cette rubrique présente les projets académiques, travaux dirigés et études de cas réalisés durant ma Licence de Géographie à l'Université Jean Jaurès de Toulouse, illustrant ma maîtrise progressive des outils SIG et de la télédétection.",
        "projects": [
            {
                "title": "Contraintes d'aménagement liées à la forêt des Landes (SIG - Semestre 5)",
                "map_name": "evo_arti",
                "categorie": "Aménagement",
                "court": "Forêt des Landes",
                "images": ["evo_arti", "ineg_access"],
                "tags": ["SIG", "BD CARTO", "INSEE", "Aménagement"],
                "contexte": "Analyse de l'influence du massif forestier sur l'organisation du territoire, la densité de population et l'accès aux services de proximité.",
                "methodologie": "Croisement des données BD CARTO (IGN, 2025) et INSEE sous SIG : occupation du sol, zones tampons d'artificialisation (7 km autour des pôles urbains, 3 km autour des axes routiers) et part de la population à plus de 20 min des soins.",
                "resultats": "Mise en évidence d'une fracture territoriale marquée entre les zones urbanisées/axes de communication et les communes forestières éloignées des services de santé."
            },
            {
                "title": "Les inondations en Afrique de l'Ouest : région de Matam",
                "map_name": "bakel_apres_inond",
                "categorie": "Risques naturels",
                "court": "Inondations à Matam",
                "images": ["occup_matam_avant_apres_crues", "avant_apres_crues", "bakel_avant_inond", "bakel_apres_inond"],
                "tags": ["Sentinel-2A", "NDWI", "Classification", "Risque inondation"],
                "contexte": "Analyse des inondations d'octobre 2024 liées aux crues du fleuve Sénégal (entre Waoundé et Moudérie) pour quantifier l'extension des eaux et la vulnérabilité du territoire.",
                "methodologie": "Traitement d'images Sentinel-2A avant (01/09/2024) et après (22/10/2024) la crue, calcul de l'indice d'eau NDWI, création de masques d'eau et classification supervisée.",
                "resultats": "Estimation d'une surface inondée de 128,56 km² et production de cartes comparatives croisant l'aléa (la crue) avec les enjeux exposés (bâti, cultures, végétation)."
            },
            {
                "title": "Extension urbaine sous influence métropolitaine : Colomiers (Photo-interprétation)",
                "map_name": "colomiers_urb_avant",
                "categorie": "Urbanisation",
                "court": "Extension urbaine de Colomiers",
                "images": ["colomiers_urb_avant", "colomiers_urb_apres"],
                "tags": ["Photo-interprétation", "QGIS", "GIMP", "Inkscape"],
                "contexte": "Étude diachronique (1960-2013) de l'étalement urbain de Colomiers lié à la métropolisation toulousaine.",
                "methodologie": "Prétraitement de photos aériennes IGN sous GIMP, géoréférencement sous QGIS (Lambert 93) et création de croquis de synthèse sous Inkscape.",
                "resultats": "Deux croquis comparatifs illustrant le passage d'une urbanisation planifiée au début des années 1960 à une vaste extension urbaine structurée par les transports et l'industrie aéronautique en 2013."
            },
        ],
    },
    {
        "id": "senegal",
        "title": "Projets territoriaux & initiatives locales (Sénégal)",
        "intro": "Cette rubrique regroupe les projets de cartographie, d'analyse spatiale et de télédétection que je développe sur mon pays et mes territoires d'origine.",
        "projects": [
            {
                "title": "Autocorrélation spatiale des populations par départements au Sénégal",
                "map_name": "sn_pop",
                "categorie": "Analyse spatiale",
                "court": "Population du Sénégal",
                "tags": ["GeoDa", "ANSD 2023", "Moran", "EPSG:31028"],
                "contexte": "Analyse de la répartition démographique afin d'identifier les zones d'homogénéité (clusters) et les ruptures spatiales entre départements.",
                "methodologie": "Traitement des données du recensement 2023 (ANSD) sous GeoDa (projection EPSG:31028), matrice de contiguïté Queen d'ordre 3 et seuil de significativité p = 0,05.",
                "resultats": "Forte polarisation du peuplement : les départements densément peuplés se regroupent sur la façade occidentale (autocorrélation positive), face à un vaste ensemble moins peuplé au centre et à l'est ponctué de quelques discontinuités locales."
            },
        ],
    },
]

# ==============================================================================
# 2. APPARENCE (CSS)
# ==============================================================================

CSS = """
/* Couleurs : modifiez-les ici, elles servent partout */
:root { --bg:#f6f7f9; --surface:#fff; --panel:#eef1f6; --text:#1c2430;
        --muted:#556275; --accent:#1d4ed8; --accent-dark:#1e3fae; --soft:#eef2ff; --border:#e2e6ed; }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--text); line-height:1.5;
       font-family: -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }

/* La page occupe exactement la hauteur de la fenêtre (100dvh) :
   en-tête + carte + onglets tiennent donc sans faire défiler la page.
   .pret est ajoutée par le JavaScript ; sans lui, la page défile normalement. */
.page { max-width:1540px; margin:0 auto; padding:.75rem 1.5rem; }
.pret .page { height:100dvh; display:flex; flex-direction:column; }

/* En-tête : titre à gauche, formation + bouton "Qui suis-je ?" à droite */
.top { display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:.5rem 1rem; margin-bottom:.75rem; }
.top h1 { margin:0; font-size:1.5rem; }
.top .droite { display:flex; align-items:center; gap:1rem; color:var(--muted); }
.btn-profil { font:inherit; font-weight:600; color:var(--accent); background:var(--soft);
              border:1px solid var(--accent); border-radius:999px; padding:.35rem 1rem; cursor:pointer; }

main { flex:1; min-height:0; display:flex; }   /* prend toute la place restante */

/* Grande carte : image (58 %) à gauche, texte (42 %) à droite */
.slide { display:grid; grid-template-columns:58% 42%; grid-template-rows:minmax(0,1fr);
         width:100%; background:var(--surface); border:1px solid var(--border);
         border-radius:16px; overflow:hidden; margin-bottom:1rem; }
.pret .slide { display:none; margin-bottom:0; }  /* un seul projet visible... */
.pret .slide.active { display:grid; }            /* ...celui qui est actif */

.galerie { position:relative; background:var(--panel); min-height:320px; }
.galerie img { position:absolute; top:1rem; left:1rem; width:calc(100% - 2rem); height:calc(100% - 3rem);
               object-fit:contain; cursor:zoom-in; }
.galerie img:not(.visible) { display:none; }   /* seule l'image choisie est affichée */

/* Flèches et compteur des images */
.img-btn { position:absolute; top:50%; width:40px; height:40px; border:0; border-radius:50%;
           background:rgba(10,15,22,.6); color:#fff; font-size:1.3rem; cursor:pointer; }
.img-prev { left:.75rem; }
.img-next { right:.75rem; }
.img-counter { position:absolute; bottom:.4rem; left:50%; transform:translateX(-50%); color:var(--muted); font-size:.9rem; }

/* Colonne de texte : le contenu défile À L'INTÉRIEUR (.info-scroll),
   les boutons Précédent / Suivant (.nav) restent toujours visibles en bas */
.info { display:flex; flex-direction:column; min-height:0; padding:1.5rem 1.75rem 1.25rem; }
.info-scroll { flex:1; min-height:0; overflow-y:auto; padding-right:.25rem; }
.categorie { color:var(--accent); font-weight:700; letter-spacing:.04em; text-transform:uppercase; font-size:.9rem; }
.info h2 { margin:.3rem 0 .75rem; font-size:1.4rem; line-height:1.3; }
.info p { color:var(--muted); margin:0 0 .85rem; font-size:1rem; }
.tags { display:flex; flex-wrap:wrap; gap:.5rem; margin-bottom:1rem; }
.tag { background:var(--soft); color:var(--accent); font-weight:600; font-size:.9rem; padding:.2rem .75rem; border-radius:999px; }

/* Bouton de dépliage : plein, bleu, avec une flèche qui tourne à l'ouverture */
summary { display:flex; align-items:center; justify-content:space-between; gap:1rem;
          list-style:none; cursor:pointer; background:var(--accent); color:#fff;
          font-weight:700; padding:.8rem 1.1rem; border-radius:10px; }
summary::-webkit-details-marker { display:none; }   /* retire le triangle par défaut */
summary:hover { background:var(--accent-dark); }
/* Flèche dessinée en CSS (deux bordures) : vers le bas fermé, vers le haut ouvert */
.chevron { width:.7rem; height:.7rem; flex:none; margin-right:.3rem;
           border-right:3px solid #fff; border-bottom:3px solid #fff;
           transform:rotate(45deg); transition:transform .2s; }
details[open] .chevron { transform:rotate(-135deg) translate(-2px,-2px); }
.lbl-ouvert { display:none; }                              /* texte quand c'est ouvert */
details[open] .lbl-ouvert { display:inline; }
details[open] .lbl-ferme { display:none; }
details + details { margin-top:.6rem; }   /* espace entre les deux boutons */
.contenu-methode { margin-top:.75rem; padding:.9rem 1rem 0; background:var(--soft); border-radius:10px; }

/* Bas de la carte : numéro et boutons */
.nav { padding-top:.9rem; margin-top:.5rem; border-top:1px solid var(--border);
       display:flex; align-items:center; gap:.75rem; color:var(--muted); }
.nav .numero { margin-right:auto; }
.nav button, .onglet { font:inherit; background:var(--surface); border:1px solid var(--border);
                       border-radius:8px; padding:.5rem 1rem; cursor:pointer; }

/* Onglets : une seule ligne, qui défile sur le côté s'il y en a trop */
.onglets { display:flex; flex-wrap:nowrap; gap:.6rem; overflow-x:auto; padding:.75rem 0 .25rem; }
.onglet { flex:none; white-space:nowrap; color:var(--muted); font-size:.92rem; padding:.4rem .9rem; }
.onglet.active { color:var(--accent); border-color:var(--accent); font-weight:700; }

/* Fenêtres par-dessus la page : "Qui suis-je ?" et agrandissement d'image */
.lightbox, .profil { display:none; position:fixed; inset:0; background:rgba(10,15,22,.85);
                     justify-content:center; align-items:center; z-index:9; padding:1rem; }
.lightbox.open, .profil.open { display:flex; }
.lightbox img { max-width:95vw; max-height:92vh; }
.profil-boite { background:#fff; border-radius:14px; padding:1.75rem; max-width:680px; max-height:90vh; overflow-y:auto; }
.profil-boite h2 { margin-top:0; }
.profil-boite a { color:var(--accent); margin-right:1rem; font-weight:600; }

/* Téléphone / petit écran : la page défile normalement, image au-dessus du texte */
@media (max-width:900px) {
  .pret .page { height:auto; display:block; }
  .slide, .pret .slide.active { grid-template-columns:1fr; grid-template-rows:auto; }
  .galerie { min-height:380px; }
  .info-scroll { overflow:visible; }
}
"""

# ==============================================================================
# 3. INTERACTIONS (JavaScript)
# ==============================================================================

JS = """
const projets = document.querySelectorAll(".slide");
const onglets = document.querySelectorAll(".onglet");
let actuel = 0;                               // 0 = premier projet

// Affiche le projet n (le % fait revenir au début après le dernier)
function afficher(n) {
  actuel = (n + projets.length) % projets.length;
  projets.forEach((p, i) => p.classList.toggle("active", i === actuel));
  onglets.forEach((o, i) => o.classList.toggle("active", i === actuel));
  // Fait défiler la rangée d'onglets pour que l'onglet actif soit visible
  onglets[actuel].scrollIntoView({ block: "nearest", inline: "center" });
}

onglets.forEach((o, i) => o.addEventListener("click", () => afficher(i)));

projets.forEach(projet => {
  projet.querySelector(".prev").addEventListener("click", () => afficher(actuel - 1));
  projet.querySelector(".next").addEventListener("click", () => afficher(actuel + 1));

  // Galerie : même principe, pour les images de ce projet
  const images = projet.querySelectorAll(".galerie img");
  if (images.length < 2) return;              // une seule image : pas de flèches
  let n = 0;
  function montrer(k) {
    n = (k + images.length) % images.length;
    images.forEach((img, i) => img.classList.toggle("visible", i === n));
    projet.querySelector(".img-counter").textContent = "Image " + (n + 1) + " / " + images.length;
  }
  projet.querySelector(".img-prev").addEventListener("click", () => montrer(n - 1));
  projet.querySelector(".img-next").addEventListener("click", () => montrer(n + 1));
  montrer(0);
});

// Flèches du clavier : changent de projet
document.addEventListener("keydown", e => {
  if (e.key === "ArrowLeft") afficher(actuel - 1);
  if (e.key === "ArrowRight") afficher(actuel + 1);
  if (e.key === "Escape") document.querySelectorAll(".open").forEach(x => x.classList.remove("open"));
});

document.body.classList.add("pret");          // active l'affichage un par un
afficher(0);

// Agrandissement d'une image au clic
const zoom = document.getElementById("lightbox");
document.querySelectorAll(".galerie img").forEach(img => img.addEventListener("click", () => {
  zoom.querySelector("img").src = img.src;
  zoom.classList.add("open");
}));
zoom.addEventListener("click", () => zoom.classList.remove("open"));

// Fenêtre "Qui suis-je ?" : s'ouvre avec le bouton, se ferme en cliquant à côté
const profil = document.getElementById("profil");
document.getElementById("btn-profil").addEventListener("click", () => profil.classList.add("open"));
profil.addEventListener("click", e => { if (e.target === profil) profil.classList.remove("open"); });
"""

# ==============================================================================
# 4. CONSTRUCTION DE LA PAGE
# ==============================================================================

IMG_DIR = Path("docs") / "images"

def build_html() -> str:
    esc = html.escape
    # Tous les projets des 3 rubriques, à la suite dans une seule liste
    projets = [p for sec in SECTIONS for p in sec["projects"]]
    slides, onglets = [], []

    for i, p in enumerate(projets):
        demandees = p.get("images", [p["map_name"]])
        # On garde seulement les fichiers présents dans docs/images (pas d'image cassée)
        noms = [n for n in demandees if (IMG_DIR / f"{n}.jpg").exists()] or demandees[:1]
        # Avertit dans le terminal si un fichier de la liste est introuvable
        for n in demandees:
            if not (IMG_DIR / f"{n}.jpg").exists():
                print(f"ATTENTION : image introuvable -> {n}.jpg")
        images = "".join(
            f'<img class="{"visible" if k == 0 else ""}" src="images/{esc(n)}.jpg" alt="{esc(p["court"])}">'
            for k, n in enumerate(noms))
        if len(noms) > 1:
            images += ('<button type="button" class="img-btn img-prev" aria-label="Image précédente">‹</button>'
                       '<button type="button" class="img-btn img-next" aria-label="Image suivante">›</button>'
                       '<span class="img-counter"></span>')
        # L'année est facultative : ajoutez "annee": "2026" à un projet pour l'afficher
        categorie = " · ".join(x for x in (p["categorie"], p.get("annee")) if x)
        tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in p["tags"])

        slides.append(f"""
    <article class="slide">
      <div class="galerie">{images}</div>
      <div class="info">
        <div class="info-scroll">
          <div class="categorie">{esc(categorie)}</div>
          <h2>{esc(p["title"])}</h2>
          <p>{esc(p["contexte"])}</p>
          <div class="tags">{tags}</div>
          <!-- Deux boutons de dépliage : méthode et résultats.
               name="d{i}" : l'ouverture de l'un referme l'autre (un seul ouvert à la fois) -->
          <details name="d{i}">
            <summary>
              <span><span class="lbl-ferme">Afficher la méthode</span><span class="lbl-ouvert">Masquer la méthode</span></span>
              <span class="chevron"></span>
            </summary>
            <div class="contenu-methode"><p>{esc(p["methodologie"])}</p></div>
          </details>
          <details name="d{i}">
            <summary>
              <span><span class="lbl-ferme">Afficher les résultats</span><span class="lbl-ouvert">Masquer les résultats</span></span>
              <span class="chevron"></span>
            </summary>
            <div class="contenu-methode"><p>{esc(p["resultats"])}</p></div>
          </details>
        </div>
        <div class="nav">
          <span class="numero">{i + 1} / {len(projets)}</span>
          <button type="button" class="prev">← Précédent</button>
          <button type="button" class="next">Suivant →</button>
        </div>
      </div>
    </article>""")
        onglets.append(f'<button type="button" class="onglet">{esc(p["court"])}</button>')

    bio = "".join(f"<p>{esc(t)}</p>" for t in PROFILE["bio"])
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Portfolio — {esc(PROFILE["name"])}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <div class="page">
    <header class="top">
      <h1>Portfolio Géomatique</h1>
      <div class="droite">
        <span>Observation de la Terre &amp; Analyse Spatiale · Université de Strasbourg</span>
        <button type="button" class="btn-profil" id="btn-profil">Qui suis-je ?</button>
      </div>
    </header>
    <main>{"".join(slides)}</main>
    <nav class="onglets">{"".join(onglets)}</nav>
  </div>

  <!-- Fenêtre "Qui suis-je ?" (cachée tant qu'on ne clique pas sur le bouton) -->
  <div class="profil" id="profil">
    <div class="profil-boite">
      <h2>{esc(PROFILE["name"])}</h2>
      {bio}
      <p>
        <a href="{esc(PROFILE["github_url"])}" target="_blank" rel="noopener">GitHub</a>
        <a href="{esc(PROFILE["linkedin_url"])}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="mailto:{esc(PROFILE["email"])}">Contact</a>
      </p>
    </div>
  </div>
  <div class="lightbox" id="lightbox"><img src="" alt="Agrandissement"></div>
  <script>{JS}</script>
</body>
</html>
"""

# Écrit le site dans le dossier docs/
def main():
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    # Copie vos images (dossier "images" à côté du script) dans docs/images.
    # À faire AVANT build_html, qui vérifie quelles images existent.
    if Path("images").exists():
        shutil.copytree("images", IMG_DIR, dirs_exist_ok=True)
    Path("docs/style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    Path("docs/index.html").write_text(build_html(), encoding="utf-8")
    print("Portfolio généré : docs/index.html")

if __name__ == "__main__":
    main()
