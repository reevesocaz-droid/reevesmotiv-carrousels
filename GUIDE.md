# Guide de production — @reevesmotiv

Ce dépôt sert à produire et héberger les carrousels Instagram de @reevesmotiv.
Les images sont publiques ici, puis programmées dans Metricool via leurs liens
`https://raw.githubusercontent.com/reevesocaz-droid/reevesmotiv-carrousels/main/<dossier>/slide_XX.png`.

## Ligne éditoriale
Développement personnel en français, ton sobre et profond, tutoiement.
Les formats qui collent au compte (alterner dans la semaine) :
- **Vérités / leçons de vie** en liste : « 7 choses que tu comprendras trop tard », etc. Une idée par slide.
- **Paraboles et mini-histoires** avec une morale : bambou chinois, le jardin hérité, le renard et la foule, le vieux sage et le seau d'eau…
- **Symboles et animaux** : l'aigle, le lion, le loup, l'arbre, la montagne… et la leçon qu'on en tire.
- **Gratitude et valeurs** : les vrais luxes de la vie, ce que l'argent n'achète pas.
- **Entourage et choix** : loyauté, personnes à garder, bonnes décisions, discipline.

Règles :
- 6 à 8 slides. Slide 1 = accroche forte. Dernière slide = conclusion + appel à s'abonner.
- Phrases courtes (15 mots max par slide pour le texte principal), français impeccable (accents, apostrophes, ponctuation).
- Pas de citation attribuée à une personne réelle sans être certain qu'elle est authentique : préférer des formulations originales.
- Pas de contenu religieux, politique ou médical.
- Ne jamais réutiliser un sujet listé dans `SUJETS.md`.

## Légende (champ `text` Metricool)
Titre court + emoji, 3 à 5 phrases qui racontent l'idée, puis une question au lecteur
(« Et toi… ? 👇 »), puis 6 à 9 hashtags de niche en français. Jamais #fyp ni #pourtoi.
Réserve de hashtags : #developpementpersonnel #mindset #leconsdevie #sagesse #citationmotivation
#motivation #perseverance #discipline #confianceensoi #gratitude #reussite #inspiration #patience

## Fabrication des slides
1. Écrire `<dossier>/spec.json` (voir `2026-10-bambou/spec.json` comme modèle).
   Dossier : `AAAA-MM-JJ-matin` ou `AAAA-MM-JJ-soir` (date de publication).
   Chaque slide : `c1`/`c2` (dégradé haut→bas, couleurs sombres), `glow` [x, y, couleur], `kicker` (petit titre),
   `text` (texte principal), optionnel `sub` (sous-texte italique), `size` (76 par défaut, 88–92 pour les phrases courtes).
   Varier les palettes d'un carrousel à l'autre. `accent` : couleur dorée/ambre par défaut `#E8B04A`.
2. `python3 outils/make_carousel.py <dossier>/spec.json <dossier>`
3. Vérifier visuellement au moins la 1re et la dernière slide (texte qui ne déborde pas).

## Fonds photo (prioritaires)
Une banque de photos est dans `photos/`, décrite dans `photos/INDEX.md` (sujet, thèmes, où poser le texte).
- Utiliser des fonds photo : `"photo": "photos/<fichier>"`, avec `focus`, `pos` ("haut"/"bas") et `dim` si besoin
  (voir INDEX.md). Les champs `c1`/`c2`/`glow` deviennent inutiles sur une slide photo.
- Choisir des photos qui collent au thème du carrousel (aigle pour la vision, loups pour l'entourage,
  montagne pour les objectifs, lave pour la transformation…).
- 2 à 4 photos différentes par carrousel ; une même photo peut revenir sur 2 slides avec un `focus` différent.
- Le texte ne doit jamais recouvrir le visage ou le sujet principal : vérifier la 1re slide et toute slide avec un animal.
- Pour ne pas lasser : une même photo au plus **2 fois dans la semaine en couverture (slide 1)**. Noter dans SUJETS.md
  la photo de couverture de chaque publication.
- **Portraits de Rivlain** (`photos/rivlain-portrait-costume.jpg` et `photos/rivlain-dans-la-foule.jpg` pour la confiance en soi ; le propriétaire du compte, accord donné). Les quotas ci-dessous valent pour l'ensemble de ses portraits : c'est le visage
  du compte. Les utiliser **de temps en temps** (demande de Rivlain) pour les leçons de leadership, confiance en soi, motivation, et aussi d'autres sujets de développement personnel (mentalité, discipline, calme…) : en **dernière slide**
  (avec l'appel à s'abonner) sur environ 3 publications par semaine, et en **couverture** au plus 1 fois par semaine.
  Choix de Rivlain : la photo doit être **nettement assombrie pour que l'attention aille au texte** (réglages de INDEX.md :
  dim 0.5, shade 1.0, shade_start 0.1). Texte toujours en bas (`pos` "bas"), jamais sur le visage. Ne jamais lui attribuer de citation entre guillemets ni le présenter
  comme l'auteur d'une phrase célèbre.
- Si aucune photo ne colle au sujet, utiliser le fond dégradé (`c1`/`c2`/`glow`) pour ces slides.

## ⚠️ Limite de l'offre gratuite Metricool : 20 publications par mois (décision de Rivlain, 1er nov. 2026)
Chaque élément programmé compte (carrousel, reel ET story). Donc :
- **Rythme : 4 reels par semaine à 19:15** (lundi, mercredi, vendredi, dimanche). **Plus de carrousels ni de stories programmés**
  tant que Rivlain ne passe pas à une offre payante (les reels sont le format qui marche le mieux : ~22 de portée contre 2–4 pour un carrousel).
- Avant de programmer, compter dans `getScheduledPosts` tout ce qui est publié ou programmé (hors brouillons) sur le **mois civil**
  de chaque date visée, et ne jamais dépasser 20 par mois. Si le quota est atteint, ne rien programmer de plus ce mois-là.
- Réutiliser d'abord les publications déjà fabriquées mais jamais publiées (section « Prêts mais non publiés » de SUJETS.md),
  puis en écrire de nouvelles. Retirer de cette section ce qui est programmé.
- Les sections ci-dessous sur les carrousels et les stories restent valables si l'offre change.

## Programmation Metricool
- blogId : `7501132`, réseau `instagram`, fuseau `Europe/Paris`.
- Créneaux : 2 par jour, **12:15** (carrousel) et **19:15** (reel, voir plus bas) (ajuster si Metricool `getBestTimeToPostByNetwork` donne des créneaux nettement meilleurs).
- Publication directe : `draft: false`, `autoPublish: true`, `instagramData: {"type": "POST"}`.
- Avant de programmer, lire `getScheduledPosts` sur la semaine et ne jamais occuper un créneau déjà pris (à moins de 2 h d'un post existant).
- Si Metricool renvoie une erreur de limite de l'offre gratuite : s'arrêter, ne pas réessayer, le signaler.

## Reels avec musique (1 par jour)
**29 nov. 2026 : la musique fonctionne** (Instagram relié à la page Facebook). Pour trouver un morceau : `audioId` = mot-clé (ex. « piano instrumental ») → Metricool renvoie des candidats → reprendre avec l'identifiant numérique. Déjà utilisés (varier) : Summer's Autumn 819173022431906, Glass Piano 473815599863496, Echoes Of Us 692868096200013, Reflections 2455125054821634, Hypnotized (Instrumental) 1852688158814799, Nostalgic Piano Reverie 954265876232572, Walk (LAVLO) 1398708005534148, Pensive Dream (Scott Dugdale) 493652384544163, New Beginnings (Keith Thomas) 383735535413036, Understory (Ross Lara) 1866485437031985, Momentum Rising (Auralux) 2569981020089689, Piano In Bloom (Ella Joy Meir) 1979086649656308, We Fly High (Giulio Cercato) 497518643975940, Breathtaker (Giulio Cercato) 1372666635060078, Endless Hope (Daria Novo) 1032148537422378, Primavera (Giulio Cercato) 766456768877150, Stardust Instrumental (Giulio Cercato) 1540755600953104.
Chaque jour : **12:15 = carrousel**, **19:15 = reel**. Soit 7 carrousels + 7 reels par semaine.
Les carrousels ne peuvent pas avoir de musique via l'API ; les reels oui.

Fabrication d'un reel :
1. Même `spec.json` qu'un carrousel, avec `"reel": true` (masque le « Glisse → »). 6 à 7 slides, textes courts.
   Les formats les plus forts en reel : paraboles, « vérités qui font mal », listes percutantes.
2. `python3 outils/make_carousel.py <dossier>/spec.json <dossier>`
3. `python3 outils/make_reel.py <dossier>` → `<dossier>/reel.mp4` (9:16, ~3,2 s par slide, sans piste audio) et `<dossier>/cover.jpg`.
   Dossier : `AAAA-MM-JJ-reel`.
4. Programmation Metricool : `media` = [lien raw de `reel.mp4`], `videoThumbnailUrl` = lien raw de `cover.jpg`,
   `instagramData` = {"type": "REEL", "showReelOnFeed": true, "audioConfiguration": {"audioId": "<titre + artiste>", "audioVolume": 100}}.
   Musique : morceau instrumental, émotionnel ou inspirant (piano, cinématique, lo-fi calme), varier d'un reel à l'autre.
   Si Metricool renvoie une liste de candidats, reprendre avec l'identifiant numérique du plus pertinent.
   Si l'ajout de musique est refusé (compte non professionnel ou non relié à une page Facebook) : programmer le reel
   **sans** `audioConfiguration`, et le signaler dans le message final.

## Série « Se relever » et couvertures illustrées (demande de Rivlain, 29 nov. 2026)
Public visé : 20-40 ans qui ont perdu confiance après une rupture, un échec (pro, études…) ou à cause du regard des autres, et veulent se relever.
- Chaque semaine, **2 des 4 reels** sont de cette série (rupture, échec pro, regard des autres, solitude, recommencer, comparaison…),
  les 2 autres restent des paraboles/fables (le format qui marche le mieux). Pas deux fois le même angle d'affilée.
- Format : liste de 5 points façon carrousel (« 1. … » en kicker), 7 slides, accroche forte en slide 1 (« je » autorisé pour une
  réflexion générale, jamais un fait précis de la vie de Rivlain), puis tutoiement, mots simples, situations concrètes.
  Dernière slide = phrase à retenir + appel à s'abonner avec rendez-vous (voir section « Donner une raison de s'abonner ») ;
  l'appel à **enregistrer** ou **envoyer à quelqu'un** passe dans la légende.
- Interdits en plus : clichés (« crois en toi », « tout arrive pour une raison »), citations de personnes célèbres.
- Légende de la série : courte, question au lecteur, **5 hashtags** ciblés (ex. #rupture #echec #regarddesautres #confianceensoi #resilience).
- Garder aussi une version carrousel : `spec_carrousel.json` (même contenu, `"reel": false`) rendu dans `<dossier>/carrousel/`.

### Couverture illustrée (2 reels par semaine, ceux de la série)
1. Générer l'illustration avec vidIQ `vidiq_image_generate` (aspectRatio 9:16, **sans** `model`), une seule image par reel,
   prompt en anglais : peinture numérique cinématographique, scène concrète du thème, émotion + une touche d'espoir,
   **sujet dans la moitié haute, moitié basse sombre et simple**, « No text, no letters, no words anywhere ».
   Coût : 12 crédits vidIQ par image (Higgsfield exige une offre payante). Vérifier `vidiq_balance` avant ; ne pas descendre sous 20 crédits.
   Si crédits insuffisants ou échec : garder la couverture photo, et le signaler.
2. Télécharger l'image dans `photos/illus-<theme>.jpg` (curl sur l'imageUrl) et l'ajouter à `photos/INDEX.md`.
3. Après make_carousel : `python3 outils/make_cover.py <dossier> photos/illus-<theme>.jpg "<ACCROCHE>" "<sous-titre>" <y_debut>`
   (accroche ≤ 12 mots, y_debut ≈ 0.62–0.66, juste sous le sujet), regarder slide_01.png (visage et objet clé visibles), puis make_reel.

## Donner une raison de s'abonner (demande de Rivlain, 24 déc. 2026 — à appliquer à tous les reels à partir du 28 déc.)
Constat (stats oct.–déc.) : les reels touchent 40 à 150 personnes mais le compte stagne à 12 abonnés. Il faut transformer les vues en abonnés.
- **Dernière slide de chaque reel** (paraboles ET série) : garder la phrase à retenir, puis ajouter
  `"sub": "Une nouvelle histoire chaque lundi, mercredi, vendredi et dimanche à 19 h."`
  et `"cta": "Abonne-toi pour ne pas rater la prochaine"` (testé : tient dans le bouton, ne cache pas le visage de Rivlain).
  Si le rythme de publication change, mettre à jour les jours dans le `sub`.
- **Légende** : dernière phrase avant les hashtags = rendez-vous concret, par ex. « Prochaine histoire mercredi à 19 h. Abonne-toi pour ne pas la rater. »
  (en plus de la question au lecteur et, pour la série, de l'appel à enregistrer ou envoyer).

## Ce qui marche chez les comptes du même créneau (veille vidIQ du 24 déc. 2026)
Reels francophones de développement personnel qui ont fait 30 à 270 fois la médiane de leur créateur (sept.–déc. 2026) :
- **Accroche = un moment précis et intime, pas une idée générale.** Ex. « on n'en parle pas assez de ce premier sapin que tu fais seule
  après une séparation » (@elsa_den, 68 K vues), « je suis allé boire un verre avec le moi d'avant » (@reset.libre, 177 K vues).
  → Slide 1 de la série : une scène concrète que le public a vécue (un lieu, un objet, un moment de la journée), formulée comme
  « Personne ne parle de… », « Ce moment où… », « Le soir où… ». « Je » autorisé pour une réflexion générale, jamais un fait inventé de la vie de Rivlain.
- **Accroche des paraboles = le mystère avant la morale.** Ex. « Il s'est appuyé sur 3 choses… aucune n'a tenu. Sauf une. » (@activ.action, 250 K vues).
  → Slide 1 : annoncer le retournement sans le donner (« Il pouvait arracher la corde. Il ne l'a jamais fait. »), plutôt que poser le décor.
- **Texte à l'écran + piano mélancolique, image calme** : c'est le format le plus proche du nôtre et il marche ; garder les musiques piano/émotion.
- **Listes numérotées sur la rupture** (@une.rupture.amoureuse, 170 K vues) : notre format série est le bon ; finir par une question précise.
- Pistes qui demandent Rivlain (ne pas faire sans son accord) : voix off ou face caméra (la plupart des gros succès ont une voix humaine),
  témoignage vécu, mot-clé en commentaire pour recevoir un message privé.

## Story pour chaque publication (demande de Rivlain)
Chaque carrousel et chaque reel est annoncé par une story, **15 minutes après** la publication (12:30 et 19:30).
1. `python3 outils/make_story.py <dossier>` (ajouter ` reel` pour un reel) → `<dossier>/story.jpg` (1080×1920 :
   couverture de la publication + « NOUVEAU POST / NOUVEAU REEL » + « Va le voir sur mon profil »).
2. Programmation Metricool : `media` = [lien raw de `story.jpg`], **pas de champ `text`** (une story seule n'a pas de légende),
   `instagramData` = {"type": "STORY"}, draft false, autoPublish true.
3. Si Metricool refuse la story (offre gratuite, limite…), programmer quand même la publication et le signaler dans le message final.

## Après chaque lot
Ajouter les sujets dans `SUJETS.md` (date, créneau, titre), commit et push.
