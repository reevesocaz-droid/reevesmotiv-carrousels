# Banque de photos @reevesmotiv

Fond de slide : `"photo": "photos/<fichier>"` dans spec.json.
`focus` [x, y] (0 à 1) choisit la zone gardée au recadrage ; `pos` "haut" ou "bas" place le texte
là où la photo est la plus vide ; `dim` (0.72 par défaut) assombrit la photo ; `shade` (0 à 1) règle la force du dégradé noir derrière le texte et
`shade_start` (0.25 par défaut) l'endroit où il commence (plus grand = dégradé plus bas, photo plus visible).

| Fichier | Sujet | Thèmes | Où poser le texte |
|---|---|---|---|
| aigle-regard-face.jpg | Portrait d'aigle de face, fond sombre | vision, détermination, leadership | bas, focus [0.5, 0.15] |
| aigle-vol-ciel-bleu.jpg | Aigle en vol, ciel bleu | liberté, voler seul, hauteur | bas |
| aigle-perche.jpg | Aigle perché, ciel clair | patience, observation, calme | bas, dim 0.62 |
| loups-meute-hurlement.jpg | Meute de loups, un loup hurle | meute, loyauté, famille, entourage | haut |
| loup-blanc-souche.jpg | Loup blanc debout sur une souche | solitude, différence, se démarquer | haut, focus [0.5, 0.6] |
| loup-regard-sombre.jpg | Portrait de loup, fond noir | instinct, force intérieure, regard | bas, focus [0.5, 0.2] |
| lion-noir-blanc.jpg | Portrait de lion noir et blanc | force, dignité, roi, calme | bas, focus [0.5, 0.2] |
| lion-sepia-regard.jpg | Portrait de lion sépia, yeux ambrés | courage, leadership, sagesse | bas, focus [0.5, 0.2] |
| tigre-face.jpg | Tigre de face | focus, discipline, confiance | bas, focus [0.5, 0.2] |
| tigre-marche-ombre.jpg | Tigre qui avance dans l'ombre | avancer, détermination, en silence | haut |
| femme-sommet-bras-ouverts.jpg | Femme bras ouverts au sommet | réussite, liberté, victoire | haut (ciel) |
| homme-silhouette-montagne.jpg | Silhouette face à une montagne | défi, objectif, introspection | bas |
| cycliste-route-falaise.jpg | Cycliste dans un virage | effort, persévérance, chemin | haut |
| meditation-coucher-soleil.jpg | Méditation au coucher du soleil | paix intérieure, calme, gratitude | bas |
| plante-pot-lumiere.jpg | Petite plante dans la lumière | croissance, patience, petits pas | haut (fond noir) |
| van-route-canyon.jpg | Van jaune sur une route de canyon | voyage, liberté, nouveau départ | bas |
| poing-leve-coucher-soleil.jpg | Silhouette poing levé | victoire, combat, force | haut (ciel) |
| pont-suspendu-course.jpg | Homme qui court sur un pont suspendu | avancer, peur, oser | bas |
| homme-ciel-etoile.jpg | Homme sous la voie lactée | rêves, ambition, immensité | haut |
| plage-bras-ouverts-reflet.jpg | Bras ouverts, coucher de soleil sur la plage | lâcher prise, liberté, renouveau | bas |
| montagne-reflet-lac.jpg | Montagne qui se reflète dans un lac | calme, équilibre, clarté | haut |
| volcan-eruption.jpg | Volcan en éruption, crépuscule | colère, passion, explosion, épreuve | haut, focus [0.2, 0.5] |
| coulee-lave.jpg | Coulée de lave | transformation, feu intérieur, destruction-création | haut |
| requin-fond-sable.jpg | Requin seul au-dessus du sable | solitude, avancer sans bruit | haut |
| requin-blanc.jpg | Grand requin blanc | prédateur, mentalité, ne jamais s'arrêter | bas |
| requin-baleine.jpg | Requin-baleine vu de dessus | douceur dans la force, grandeur | haut |
| baleine-remonte-surface.jpg | Baleine qui remonte vers la surface | remonter, résilience, respirer | bas |
| sous-l-eau-lumiere.jpg | Surface vue de sous l'eau | profondeur, introspection, se noyer / remonter | bas |
| sommet-enneige-rose.jpg | Sommet enneigé au lever du jour | objectif, sommet, solitude, paix | bas |
| montagne-ciel-rose.jpg | Montagne au soleil couchant, ciel rose | aboutissement, beauté, sérénité | haut |
| rivlain-portrait-costume.jpg | **Portrait du propriétaire du compte** (N&B, costume, regard caméra) | mentalité, calme, discipline, leadership, confiance en soi | bas, focus [0.5, 0.15], **dim 0.5, shade 1.0, shade_start 0.1** (photo assombrie : le texte doit dominer), size 80–84 |
| rivlain-dans-la-foule.jpg | **Rivlain** (N&B, manteau) qui se démarque au milieu d'une foule | confiance en soi, se démarquer, être soi-même, ne pas suivre la foule | bas, **focus [0.54, 0.5] obligatoire** (écarte la personne au premier plan à droite), dim 0.5, shade 1.0, shade_start 0.1, size 80 |
| vallee-montagnes-foret.jpg | Vallée, montagnes et forêt | horizon, vision, grandeur | haut |

| illus-echec-pro-pousse.jpg | **Illustration** 9:16 : homme licencié sur des marches, carton, touche une pousse | échec pro, rebondir, recommencer | couverture make_cover.py, texte à 0.63 |
| illus-rupture-telephone-nuit.jpg | **Illustration** 9:16 : jeune femme au sol la nuit, téléphone, aube derrière la vitre | rupture, manque, solitude, espoir | couverture make_cover.py, texte à 0.64 |
| illus-comparaison-telephone-aube.jpg | **Illustration** 9:16 : jeune femme assise sur son lit, visage éclairé par le téléphone, lever de soleil à la fenêtre | comparaison, réseaux sociaux, doute, espoir | couverture make_cover.py, texte à 0.63 (utilisée le 18 déc.) |
| illus-fetes-fenetre-bougie.jpg | **Illustration** 9:16 : homme seul à la fenêtre, tasse, neige, sapin illuminé, bougie | solitude des fêtes, fin d'année, douceur | couverture make_cover.py, texte à 0.62 (utilisée le 20 déc.) |
| illus-recommencer-gare-aube.jpg | **Illustration** 9:16 : jeune femme en manteau rouge avec une valise dans une gare à l'aube, des passants la regardent | recommencer, regard des autres, nouveau départ | couverture make_cover.py, texte à 0.63 (utilisée le 23 déc.) |
| illus-fin-annee-toit-feux.jpg | **Illustration** 9:16 : homme en parka sur un toit, sourire, feux d'artifice sur la ville | fin d'année, année difficile, espoir | couverture make_cover.py, texte à 0.66 (utilisée le 27 déc.) |
| illus-faire-semblant-soiree.jpg | **Illustration** 9:16 : jeune femme en robe noire, verre à la main, sourire forcé au milieu d'amis qui rient | faire semblant d'aller bien, solitude au milieu des autres | couverture make_cover.py, texte à 0.64 (utilisée le 30 déc.) |
| illus-rupture-janvier-cuisine.jpg | **Illustration** 9:16 : homme seul à une table de cuisine, tasse, téléphone, chaise vide, lever de soleil sur des toits enneigés | rupture, nouvel an, absence, espoir | couverture make_cover.py, texte à 0.64 (utilisée le 3 janv.) |

Les fichiers `illus-*` sont des illustrations générées (vidIQ) pour les couvertures plein écran : une illustration = une seule couverture, ne pas la réutiliser en couverture.

Photos des Higgsfield (bambou, etc.) non incluses.
