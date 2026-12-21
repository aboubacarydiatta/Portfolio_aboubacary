"""
Générateur de portfolio statique pour GitHub Pages
Auteur : Aboubacary Diatta
Usage : python generate_portfolio.py
Produit : docs/index.html, docs/style.css, docs/images/ (à remplir avec vos cartes)
"""

from pathlib import Path
import html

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
                "tags": ["SAGA GIS", "QGIS", "Régression linéaire", "LISA", "TRACC-2023"],
                "contexte": "À partir des projections TRACC-2023 (ALADIN-CLIMAT, +2,7 °C sur 2046-2065), ce projet modélise les températures estivales 2050 dans l'Aveyron et vérifie l'indépendance spatiale des résidus du modèle.",
                "methodologie": "Croisement des données Météo-France/DRIAS, BD Admin Express 2025 et BD ALTI IGN (250 m) via une régression linéaire multiple (altitude, latitude) sous SAGA GIS et QGIS, suivie d'une analyse d'autocorrélation spatiale (indice de Moran et LISA).",
                "resultats": "Les températures varient de 17,00 °C à 23,34 °C selon le relief et la latitude (R² ajusté = 0,855 ; RMSEcv = 0,486 °C). L'analyse LISA révèle toutefois une structuration des erreurs : sous-estimation à l'ouest/sud (zones plus chaudes que prévu) et surestimation à l'est/nord (zones plus fraîches que prévu), avec une anomalie locale isolée."
            },
            {
                "title": "Typologie de résilience de la forêt amazonienne face à El Niño 2015-2016",
                "map_name": "LAI_nino",
                "tags": ["QGIS", "MODIS", "LAI", "Séries temporelles"],
                "contexte": "Évaluation de la réponse et de la capacité de récupération de la forêt amazonienne à la suite de l'épisode climatique extrême El Niño de 2015-2016.",
                "methodologie": "Analyse de séries temporelles d'indice foliaire (LAI, produit NASA LP DAAC MODIS MCD15A2H v061, 500 m, composite 8 jours, tuile h12v09, 2013-2018) sous QGIS (EPSG:4326) et classification de la superficie par type de résilience.",
                "resultats": "Cartographie et quantification en hectares de quatre états forestiers : forêt résistante à la sécheresse, forêt résiliente après le choc, forêt dégradée et forêt à effet legacy (impact différé)."
            },
            {
                "title": "Diagnostic territorial de la vulnérabilité des bâtiments face au risque de glissement de terrain (La Valette)",
                "map_name": "valette_gliss",
                "tags": ["SIG", "Risques naturels", "BD Topo", "Vulnérabilité"],
                "contexte": "Évaluation de l'exposition et de la vulnérabilité du bâti et des infrastructures routières face au risque de glissement de terrain à La Valette.",
                "methodologie": "Croisement des données BD Topo 2004 et orthophotographies 2008 (IGN) sous SIG, délimitation de la zone à risque (avec tampon de 100 m) et calcul d'un indice synthétique pondéré de vulnérabilité des bâtiments (score de 1 à 5 : enjeu humain 50 %, usage 30 %, hauteur 20 %).",
                "resultats": "Hiérarchisation cartographique du bâti (de vulnérabilité très faible à très forte) et identification des axes de communication (routes départementales et locales) traversant directement la zone exposée."
            },
            {
                "title": "Occupation du sol par classification supervisée d'imagerie Sentinel-2A (piémont vosgien et plaine d'Alsace)",
                "map_name": "classif_spervis",
                "tags": ["Sentinel-2A", "Télédétection", "Classification supervisée"],
                "contexte": "Cartographie de l'occupation du sol à l'interface entre le piémont vosgien et la plaine d'Alsace pour distinguer les différents types de milieux naturels, agricoles et artificialisés.",
                "methodologie": "Traitement d'une image satellite Sentinel-2A (niveau L2A) du 29 juillet 2017 (Copernicus Open Access Hub / ESA) et application d'une classification supervisée.",
                "resultats": "Carte thématique identifiant 6 classes principales : sols nus, forêt, vignes, cultures arables, zones artificielles et eau."
            },
            {
                "title": "Densité de population en Haute-Savoie en 1860",
                "map_name": "ht_savoie_pop",
                "tags": ["INSEE", "Carroyage", "Démographie historique"],
                "contexte": "Représentation spatiale historique de la répartition démographique en Haute-Savoie en 1860 sur une grille régulière.",
                "methodologie": "Croisement et agrégation des données historiques de population (INSEE, 1860) sur un carroyage géographique (Grilles INSEE, 2026) et discrétisation en 5 classes de densité (de 11–50 à 400–8 497 hab./km²).",
                "resultats": "Visualisation nette des contrastes de peuplement historiques entre les fonds de vallées/pôles urbains densément peuplés et les secteurs d'altitude faiblement occupés."
            },
            {
                "title": "Interpolation des températures moyennes projetées en Bretagne à l'horizon 2100",
                "map_name": "temper_bretagne",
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
                "map_name": "forets_landaises",
                "tags": ["SIG", "BD CARTO", "INSEE", "Aménagement"],
                "contexte": "Analyse de l'influence du massif forestier sur l'organisation du territoire, la densité de population et l'accès aux services de proximité.",
                "methodologie": "Croisement des données BD CARTO (IGN, 2025) et INSEE sous SIG : occupation du sol, zones tampons d'artificialisation (7 km autour des pôles urbains, 3 km autour des axes routiers) et part de la population à plus de 20 min des soins.",
                "resultats": "Mise en évidence d'une fracture territoriale marquée entre les zones urbanisées/axes de communication et les communes forestières éloignées des services de santé."
            },
            {
                "title": "Les inondations en Afrique de l'Ouest : région de Matam",
                "map_name": "matam_inond",
                "tags": ["Sentinel-2A", "NDWI", "Classification", "Risque inondation"],
                "contexte": "Analyse des inondations d'octobre 2024 liées aux crues du fleuve Sénégal (entre Waoundé et Moudérie) pour quantifier l'extension des eaux et la vulnérabilité du territoire.",
                "methodologie": "Traitement d'images Sentinel-2A avant (01/09/2024) et après (22/10/2024) la crue, calcul de l'indice d'eau NDWI, création de masques d'eau et classification supervisée.",
                "resultats": "Estimation d'une surface inondée de 128,56 km² et production de cartes comparatives croisant l'aléa (la crue) avec les enjeux exposés (bâti, cultures, végétation)."
            },
            {
                "title": "Extension urbaine sous influence métropolitaine : Colomiers (Photo-interprétation)",
                "map_name": "urba_colomiers",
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
                "tags": ["GeoDa", "ANSD 2023", "Moran", "EPSG:31028"],
                "contexte": "Analyse de la répartition démographique afin d'identifier les zones d'homogénéité (clusters) et les ruptures spatiales entre départements.",
                "methodologie": "Traitement des données du recensement 2023 (ANSD) sous GeoDa (projection EPSG:31028), matrice de contiguïté Queen d'ordre 3 et seuil de significativité p = 0,05.",
                "resultats": "Forte polarisation du peuplement : les départements densément peuplés se regroupent sur la façade occidentale (autocorrélation positive), face à un vaste ensemble moins peuplé au centre et à l'est ponctué de quelques discontinuités locales."
            },
        ],
    },
]

# ==============================================================================
# 2. TEMPLATES HTML & CSS
# ==============================================================================

CSS = """
:root {
  --bg: #f6f7f9;
  --surface: #ffffff;
  --text: #1c2430;
  --muted: #556275;
  --accent: #1d5f4a;
  --accent-soft: #e6f2ee;
  --border: #dfe4ea;
  --shadow: 0 6px 24px rgba(15, 23, 42, 0.06);
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
}

header {
  background: linear-gradient(135deg, #163d31, #1d5f4a);
  color: #fff;
  padding: 2.5rem 1.25rem;
}

.container {
  max-width: 1120px;
  margin: 0 auto;
  padding: 0 1.25rem;
}

nav {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem 1.25rem;
  margin-bottom: 1.5rem;
}

nav a {
  color: #ffffff;
  text-decoration: none;
  font-weight: 600;
  font-size: 0.9rem;
  padding: 0.35rem 0.8rem;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.35);
  background: rgba(255, 255, 255, 0.08);
  transition: background 0.15s ease;
}

nav a:hover { background: rgba(255, 255, 255, 0.22); }

.hero h1 { margin: 0 0 0.4rem; font-size: 2.2rem; }
.hero .subtitle { margin: 0 0 0.6rem; opacity: 0.92; font-size: 1.05rem; }
.hero .tags-inline { font-size: 0.9rem; opacity: 0.85; }

section { padding: 2.5rem 0; }
section h2 {
  font-size: 1.65rem;
  margin: 0 0 0.5rem;
  border-left: 4px solid var(--accent);
  padding-left: 0.75rem;
}
.section-box {
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-top: 5px solid var(--accent);
  border-radius: 16px;
  padding: 2rem;
  box-shadow: var(--shadow);
}

.section-header {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.75rem;
  margin-bottom: 0.75rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid var(--border);
}

.section-badge {
  background: var(--accent-soft);
  color: var(--accent);
  font-size: 0.82rem;
  font-weight: 700;
  padding: 0.25rem 0.75rem;
  border-radius: 999px;
  border: 1px solid rgba(29, 95, 74, 0.2);
}

.section-intro { color: var(--muted); margin: 0 0 1.75rem; max-width: 780px; }

.about-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.75rem;
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 1.5rem;
  align-items: center;
  box-shadow: var(--shadow);
}

.about-card img {
  width: 100%;
  border-radius: 8px;
  border: 1px solid var(--border);
  object-fit: cover;
}

/* ============ CARROUSEL (un projet à la fois) ============ */

/* La carte affichée est plus étroite que la section, et centrée */
.carousel .card { max-width: 820px; margin: 0 auto; }

/* ".pret" est ajoutée par le JavaScript : on cache alors toutes les cartes...
   (si le JavaScript est désactivé, tous les projets restent visibles) */
.carousel.pret .card { display: none; }

/* ...sauf celle qui porte la classe ".active" */
.carousel.pret .card.active { display: flex; }

/* Barre sous la carte : flèche gauche, compteur, flèche droite */
.carousel-controls {
  display: none;              /* cachée tant que le JavaScript n'est pas prêt */
  justify-content: center;
  align-items: center;
  gap: 1.25rem;               /* espace entre les éléments */
  margin-top: 1.25rem;
}
.carousel.pret .carousel-controls { display: flex; }

/* Les deux boutons ronds : changer width/height pour la taille */
.carousel-btn {
  width: 48px;
  height: 48px;
  border-radius: 50%;         /* 50% = bouton rond */
  border: none;
  background: var(--accent);  /* couleur définie dans :root */
  color: #fff;
  font-size: 1.4rem;          /* taille de la flèche */
  cursor: pointer;
}
.carousel-btn:hover { background: #163d31; }

/* Texte "2 / 6" : min-width évite que les flèches bougent */
.carousel-counter { min-width: 4.5rem; text-align: center; font-weight: 700; color: var(--muted); }

.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow);
}

.card img {
  width: 100%;
  height: 420px;              /* hauteur de la carte géographique */
  object-fit: contain;
  padding: 0.5rem;
  cursor: zoom-in;
  background: #f1f5f9;
  border-bottom: 1px solid var(--border);
}

.card-body { padding: 1.25rem; flex: 1; }
.card-body h3 { margin: 0 0 0.6rem; font-size: 1.1rem; line-height: 1.35; }

.tags { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 0.9rem; }
.tag {
  background: var(--accent-soft);
  color: var(--accent);
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.2rem 0.55rem;
  border-radius: 999px;
}

.card-body p { margin: 0 0 0.65rem; font-size: 0.93rem; }
.card-body p:last-child { margin-bottom: 0; }
.card-body strong { color: var(--accent); }

.map-ref {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.78rem;
  color: var(--muted);
  margin-top: 0.75rem;
}

footer {
  background: #16202a;
  color: #cbd5e1;
  text-align: center;
  padding: 1.5rem 1rem;
  font-size: 0.9rem;
}

footer a { color: #86efac; text-decoration: none; margin: 0 0.5rem; }

/* Lightbox */
.lightbox {
  display: none;
  position: fixed;
  inset: 0;
  background: rgba(10, 15, 22, 0.88);
  justify-content: center;
  align-items: center;
  padding: 1.5rem;
  z-index: 999;
}
.lightbox.open { display: flex; }
.lightbox img { max-width: 95vw; max-height: 90vh; border-radius: 6px; }

@media (max-width: 768px) {
  .about-card { grid-template-columns: 1fr; }
  .card img { height: 260px; }  /* image plus petite sur téléphone */
}
"""

# ==============================================================================
# 3. JAVASCRIPT DU CARROUSEL
# Chaîne normale (pas une f-string) : les accolades { } s'écrivent une seule fois.
# ==============================================================================

JS = """
// On répète le même code pour chaque carrousel (un par section)
document.querySelectorAll(".carousel").forEach(function (carousel) {
  const cartes = carousel.querySelectorAll(".card");          // les projets
  const compteur = carousel.querySelector(".carousel-counter");
  let position = 0;                                           // 0 = 1er projet

  // Affiche le projet numéro n et cache les autres
  function afficher(n) {
    // Le modulo (%) fait boucler : après le dernier on revient au premier
    position = (n + cartes.length) % cartes.length;
    cartes.forEach(function (carte, i) {
      carte.classList.toggle("active", i === position);       // active si i = position
    });
    compteur.textContent = (position + 1) + " / " + cartes.length;
  }

  // Clic sur les flèches : -1 = précédent, +1 = suivant
  carousel.querySelector(".prev").addEventListener("click", function () { afficher(position - 1); });
  carousel.querySelector(".next").addEventListener("click", function () { afficher(position + 1); });

  // Flèches du clavier (après un clic ou la touche Tab dans le carrousel)
  carousel.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") afficher(position - 1);
    if (e.key === "ArrowRight") afficher(position + 1);
  });

  // S'il n'y a qu'un seul projet, pas besoin de flèches
  if (cartes.length > 1) carousel.classList.add("pret");
  afficher(0);                                                // démarre au 1er projet
});
"""

# ==============================================================================
# 4. CONSTRUCTION DE LA PAGE
# ==============================================================================

def build_html() -> str:
    esc = html.escape
    bio_html = "\n".join(f"<p>{esc(p)}</p>" for p in PROFILE["bio"])
    nav_links = ['<a href="#apropos">Qui suis-je ?</a>'] + [
        f'<a href="#{s["id"]}">{esc(s["title"])}</a>' for s in SECTIONS
    ]

    sections_html = []
    # Une boucle par section, puis une boucle par projet (une "card" chacun)
    for sec in SECTIONS:
        cards = []
        for p in sec["projects"]:
            img_path = f'images/{p["map_name"]}.jpg'
            tags_html = "".join(f'<span class="tag">{esc(t)}</span>' for t in p["tags"])
            cards.append(f"""
      <article class="card">
        <img src="{esc(img_path)}" alt="{esc(p['title'])}" loading="lazy" onclick="openLightbox(this.src)">
        <div class="card-body">
          <h3>{esc(p['title'])}</h3>
          <div class="tags">{tags_html}</div>
          <p><strong>Contexte et objectifs :</strong> {esc(p['contexte'])}</p>
          <p><strong>Méthodologie et outils :</strong> {esc(p['methodologie'])}</p>
          <p><strong>Résultats clés :</strong> {esc(p['resultats'])}</p>
          <div class="map-ref">map_name = {esc(p['map_name'])}</div>
        </div>
      </article>""")
        count = len(sec["projects"])
        label = f"{count} projet{'s' if count > 1 else ''}"
        sections_html.append(f"""
  <section id="{sec['id']}">
    <div class="container">
      <div class="section-box">
        <div class="section-header">
          <h2>{esc(sec['title'])}</h2>
          <span class="section-badge">{esc(label)}</span>
        </div>
        <p class="section-intro">{esc(sec['intro'])}</p>
        <!-- Carrousel : les cartes, puis les boutons -->
        <div class="carousel" tabindex="0">
          {"".join(cards)}
          <div class="carousel-controls">
            <button type="button" class="carousel-btn prev" aria-label="Projet précédent">&#8592;</button>
            <span class="carousel-counter" aria-live="polite"></span>
            <button type="button" class="carousel-btn next" aria-label="Projet suivant">&#8594;</button>
          </div>
        </div>
      </div>
    </div>
  </section>""")

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Portfolio — {esc(PROFILE['name'])}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header>
    <div class="container">
      <nav>{"".join(nav_links)}</nav>
      <div class="hero">
        <h1>{esc(PROFILE['name'])}</h1>
        <p class="subtitle">{esc(PROFILE['title'])}</p>
        <p class="tags-inline">{esc(PROFILE['subtitle'])}</p>
      </div>
    </div>
  </header>

  <main>
    <section id="apropos">
      <div class="container">
        <div class="section-box">
          <div class="section-header">
            <h2>1. Qui suis-je ?</h2>
            <span class="section-badge">Profil</span>
          </div>
          <div class="about-card">
            <div>
              {bio_html}
            </div>
            <div>
              <img src="images/{esc(PROFILE['map_name'])}.jpg" alt="Portrait / visuel {esc(PROFILE['name'])}" onclick="openLightbox(this.src)">
            </div>
          </div>
        </div>
      </div>
    </section>

    {"".join(sections_html)}
  </main>

  <footer>
    <p>© 2026 {esc(PROFILE['name'])} — Portfolio Géomatique &amp; Observation de la Terre</p>
    <p>
      <a href="{esc(PROFILE['github_url'])}" target="_blank" rel="noopener">GitHub</a> •
      <a href="{esc(PROFILE['linkedin_url'])}" target="_blank" rel="noopener">LinkedIn</a> •
      <a href="mailto:{esc(PROFILE['email'])}">Contact</a>
    </p>
  </footer>

  <div class="lightbox" id="lightbox" onclick="this.classList.remove('open')">
    <img id="lightbox-img" src="" alt="Agrandissement carte">
  </div>

  <script>
    function openLightbox(src) {{
      const box = document.getElementById("lightbox");
      const img = document.getElementById("lightbox-img");
      img.src = src;
      box.classList.add("open");
    }}
    {JS}
  </script>
</body>
</html>
"""

# Écrit les fichiers du site dans le dossier docs/
def main():
    out_dir = Path("docs")
    img_dir = out_dir / "images"
    img_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (out_dir / "index.html").write_text(build_html(), encoding="utf-8")

    print(f"Portfolio généré dans {out_dir.resolve()}")
    print(f"Placez vos images (.jpg) dans {img_dir.resolve()} avec les noms exacts (ex: spat_aveyron.jpg, LAI_nino.jpg, ...).")

if __name__ == "__main__":
    main()
