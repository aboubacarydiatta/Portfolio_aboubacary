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
                "images": ["occup_matam_avant_apres_crues", "avant_apres_crues"],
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
