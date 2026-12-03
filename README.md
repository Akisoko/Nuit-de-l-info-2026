# Horizon Studio 10 — moteur Point & Click 2D

Moteur générique de jeux d'aventure. Le musée Horizon 2046 est un projet d'exemple intégralement décrit en JSON. Le jeu et l'éditeur utilisent les mêmes données et le même moteur d'exécution. Les décors du musée ont été décomposés en fonds et calques indépendants (portes, tableaux, terminaux, archiviste).

## Installation XAMPP

1. Sauvegarder `C:\xampp\htdocs\n2i` et extraire l'archive à la racine du dossier (au niveau de `composer.json`). Conserver `vendor/`.
2. Si Twig est absent : `composer install`. PHP >= 8.1. Aucune nouvelle dépendance.
3. Ouvrir `http://n2i.local/` (ou `http://localhost/n2i/public/`) puis Ctrl+F5.
4. Cliquer sur Studio ou ouvrir `http://n2i.local/?studio` directement.
5. `?play` affiche le projet publié sans bouton Studio et sans surcharge locale. `?legacy` ouvre la V6 conservée.

## Guide de création

- **Configuration** : titre, résolution logique, vitesse de marche, personnage jouable, scène de départ, couleurs, police et étiquettes. Changer la résolution ne redimensionne pas automatiquement les coordonnées existantes.
- **Ressources** : importer des images (PNG, JPEG, WebP, GIF, SVG) et des sons pris en charge par le navigateur, remplacer un fichier, prévisualiser. Taille max 15 Mo par fichier ; pour les gros projets, préférer l'export JSON au stockage local.
- **Personnages** : sprite, portrait, images de marche, FPS. Les calques de scène peuvent également avoir leurs propres séquences d'images.
- **Scènes** : fond, musique, calques avec image ou personnage, position X/Y, taille, opacité, ordre d'affichage, zones invisibles, glisser-déposer et redimensionnement, grille, zoom, départ, ligne de marche horizontale, limites et événement d'entrée. Chaque zone ou calque peut définir des actions au clic, au clic droit et lors de l'utilisation d'un objet. L'éditeur permet de placer des calques devant ou derrière le joueur via l'ordre d'affichage (le joueur est à z=900).
- **Objets** : nom, description, icône, empilage. **Combinaisons** : choisir deux objets et associer un événement.
- **Variables** : nombres, booléens (interrupteurs) ou chaînes de texte. `{{identifiant}}` dans les textes est remplacé par la valeur de la variable.
- **Événements** : commandes dans l'ordre, conditions ET, branche Sinon, exécution unique. Commandes disponibles : message, dialogue, changement de scène, donner/retirer un objet, affectation/incrémentation de variable, interrupteur, journal, appel d'événement, son, musique, afficher/masquer un calque ou une zone, saisie de texte, attente, déplacement, fin de partie. Les conditions testent une variable, une quantité d'objet ou l'exécution précédente d'un événement. Pour afficher/masquer, saisir l'identifiant affiché dans l'inspecteur de la zone/couche.
- **Dialogues** : graphe de nœuds, interlocuteur, portrait issu de la fiche personnage, illustration, texte, lien, choix conditionnels, destination et événements par réponse. Sélectionner un nœud du graphe pour l'éditer. Les liens sont créés via le champ Nœud suivant. Le musée et son quiz utilisent ce système.
- **Tester** lance une nouvelle partie indépendante ; Tester cette scène commence dans la scène sélectionnée. Annuler/Rétablir garde jusqu'à 40 modifications. Vérifier signale les références manquantes. Les identifiants sont stables, les noms sont modifiables. Sauver conserve le projet dans le navigateur, pas sur le serveur.

## Exemple d'énigme prêt à importer

`examples/enigme-cle.json` est un petit jeu autonome. Importer dans Studio. Le joueur ramasse une clé et un ruban, les combine en clé identifiée, utilise celle-ci sur la porte, puis entre dans la seconde salle. Les événements, les conditions, l'inventaire et les deux scènes sont modifiables. Cet exemple est volontairement distinct du musée.

## Publier et partager

Exporter JSON embarque les images et sons dans un seul fichier. Pour publier via XAMPP, remplacer `data/game-v7.json` par le JSON exporté (le nom doit être exact). L'URL `?play` utilise cette version serveur, indépendamment des sauvegardes locales de l'éditeur. Exporter HTML crée un jeu autonome avec ressources intégrées, sans bouton Studio, qui peut être distribué sans PHP. Pour continuer à modifier un projet exporté, conserver aussi le JSON. Les projets V6 locaux ne sont pas migrés automatiquement ; l'ancien musée est disponible via `?legacy`. Pas de collaboration simultanée : utiliser le JSON et Git.

## Architecture

- `public/assets/engine/model.js` : schéma, contrôles et export des ressources.
- `public/assets/engine/runtime.js` : moteur d'exécution et sauvegardes de parties.
- `public/assets/engine/editor.js` : éditeur visuel, inspecteurs et historique.
- `public/assets/engine/main.js` : lancement et export HTML.
- `public/assets/engine/engine.css` : interface et jeu.
- `public/assets/engine-art/` : illustrations du musée décomposées en éléments.
- `data/game-v7.json` : toutes les données du nouveau musée.
- `templates/pages/studio.html.twig` : page Twig, injection JSON sécurisée par PHP.
- `tools/draw_engine_scenes.py` : source de génération des calques du musée.

## Tests et limites de la V7 (historique)

Syntaxe JS/PHP, tests Chromium sur HTML injecté : navigation, restauration d'archive, création/annulation de zone, export JSON et HTML, ouverture de l'export, énigme avec inventaire, combinaison, utilisation, conditions, visibilité et transition. Le rendu Twig réel sous XAMPP, la persistance native et la lecture audio restent à vérifier. Le serveur de test ne permet pas la navigation normale, donc les tests utilisent `set_content`. Pas de moteur de dessin intégré, d'édition image par image des spritesheets, de navigation sur polygone/pathfinding, de courbes d'animation, de scripting visuel avancé ou d'édition collaborative. Il s'agit d'une base complète pour les mécanismes usuels d'un point & click 2D à écrans fixes, pas d'un remplacement exhaustif d'un moteur commercial.

# Nouveautés Studio 08

La V8 conserve le format JSON version 2 et les projets V7. Les trois collections `timelines`, `scripts`, `interfaces` sont ajoutées automatiquement à l'ouverture des anciens projets ; les scènes sans `walkMesh` conservent leur déplacement horizontal. Le nom historique `data/game-v7.json` est maintenu afin de ne pas casser le déploiement. Si une sauvegarde V7 du navigateur masque le projet d'exemple V8, exportez-la d'abord ; importez ensuite `examples/laboratoire-v8.json` pour voir les nouveautés préconfigurées.

## Six nouveaux espaces

- **Sprites** : sélectionner un personnage, charger son sprite existant ou importer une planche quadrillée, dessiner au pixel, gommer, ajouter/retirer des images, prévisualiser avec les FPS, enregistrer les images dans les ressources et affecter la marche du personnage. Export de planche PNG. Les dimensions sont limitées à 512 px par image, et un dessin de travail doit être enregistré pour rejoindre l'historique du projet. Les imports de planche sont découpés uniformément ; les images non alignées doivent être préparées auparavant.
- **Timeline** : créer une cinématique, choisir la scène, définir sa durée, ajouter une piste par propriété et calque (X, Y, largeur, hauteur, opacité), déplacer le curseur temporel et ajouter des clés, régler leur valeur et leur interpolation (linéaire, douce ou par paliers). Prévisualiser, puis appeler la cinématique avec la commande `Jouer une cinématique` dans un événement ou un graphe. Les transformations affectent la copie d'exécution, pas le JSON source. Elles restent jusqu'à la fin de la partie, mais ne sont pas incluses dans les sauvegardes de partie. Les dialogues/sons/changements de scène se séquencent via les événements ; pas encore de piste audio synchronisée, de caméra ni de courbes Bézier personnalisées.
- **Navigation 2D** : choisir une scène, activer le contour praticable, vider/redessiner le contour en cliquant, ajouter des obstacles polygonaux, retirer des sommets. Définir un départ intérieur, un pas de grille A* et les positions Y d'approche des interactions. Le mode Tester un chemin attend deux clics. En jeu, le joueur contourne les obstacles et refuse les destinations inaccessibles. Le contour doit être simple, sans auto-intersections, et les obstacles doivent se trouver à l'intérieur. Le pathfinding est discrétisé ; réduire le pas de grille pour les passages étroits (coût de calcul plus élevé). Pas de mise à l'échelle automatique du personnage ni d'obstacles mobiles.
- **Scripts visuels** : créer un graphe avec des nœuds Action, Condition et Fin. Déplacer les nœuds, sélectionner les liens de sortie, éditer les commandes et les conditions. Appeler avec `Exécuter un graphe visuel`. Les boucles sont limitées à 500 nœuds parcourus et les appels imbriqués à 30 niveaux. Les liaisons se font par listes déroulantes plutôt que par glisser de ports.
- **Interfaces** : créer un écran actif global ou limité à une scène, placer et déplacer texte, image, bouton ou jauge ; choisir taille, couleur, fond, alignement, conditions. `{{id-variable}}` est remplacé en jeu, la jauge suit une variable numérique. Les boutons déclenchent un événement ou une action système (sauver, charger, journal, recommencer, plein écran). Les éléments sont redimensionnables par valeurs numériques. L'interface personnalisée se superpose à l'interface native ; elle ne remplace pas encore le menu système ou les fenêtres de dialogue.
- **Collaboration** : publication et récupération de révisions via PHP, avec contrôle de concurrence. Pas de coédition temps réel, de fusion automatique, ni de restauration d'anciennes révisions (le journal conserve les noms et dates des 100 dernières publications, pas leur contenu). Exportez des sauvegardes JSON régulièrement.

## Laboratoire V8

Importez `examples/laboratoire-v8.json`. Le vestibule comporte une caisse à contourner, un HUD de progression, un bouton Cinématique et un bouton Script visuel. Le musée reste disponible avec son contenu d'origine. Le projet laboratoire contient toutes ses images, donc fonctionne aussi en démo HTML. Pour revenir au musée d'origine, rechargez le projet serveur ou importez une sauvegarde JSON.

## Collaboration sur XAMPP

Dans votre VirtualHost Apache existant, ajoutez ces directives (choisissez une vraie clé longue et aléatoire, différente de l'exemple) :

```apache
SetEnv HORIZON_COLLAB_KEY "REMPLACER-PAR-UNE-CLE-LONGUE-ET-ALEATOIRE"
SetEnv HORIZON_COLLAB_DIR "C:/xampp/horizon-collab-data"
```

Créez `C:/xampp/horizon-collab-data` si nécessaire, avec droits d'écriture pour Apache. Ce dossier doit rester **hors de htdocs**. Redémarrez Apache. Tous les membres doivent utiliser le même serveur Apache (pas leur propre `localhost`), le même nom de projet et la même clé. Pour une utilisation en réseau local, configurez l'adresse du serveur et les permissions réseau/pare-feu selon votre environnement. Ne publiez pas cette interface sur Internet en HTTP ; utilisez HTTPS, authentification individuelle et contrôle d'accès pour un déploiement public. Le modèle actuel repose sur une clé commune ; le nom de contributeur est déclaratif. La clé n'est pas exportée dans le projet.

Dans Studio : Collaboration → nom du projet (lettres/chiffres/tirets), votre nom, clé → Connecter / récupérer → Publier ma version. Si un autre membre a publié depuis la dernière récupération, le serveur répond 409 et ne modifie rien. Exportez votre JSON local avant de récupérer la version serveur. Cette publication collaborative ne remplace pas automatiquement le projet public `?play` : exportez la version validée puis remplacez `data/game-v7.json`.

## Vérifications V8

Test Chromium sur HTML autonome : ouverture des six onglets, dessin et affectation de deux images, création d'un bouton d'interface, import du laboratoire, exécution du graphe conditionnel, lecture de la cinématique, déplacement autour d'un obstacle. Test du serveur PHP local : GET, publication, récupération, refus d'une révision obsolète (409), refus d'une mauvaise clé (403). Syntaxe JS (bundle ES module) et PHP contrôlées. Le rendu Twig et le fonctionnement réseau de XAMPP sous Windows restent à vérifier sur votre installation.

# Studio 09 — Creative Studio

La V9 conserve les projets V7/V8 (format 2). Deux nouveaux onglets complètent Sprites, Timeline et Interfaces.

- **Atelier graphique** : crayon, gomme, pipette, remplissage, ligne, rectangle, ellipse, épaisseur de pinceau, calques (visibilité, opacité, ordre), annuler/rétablir local, symétrie horizontale, import d'une image, animation par images, onion skin, prévisualisation, PNG et spritesheet. « Sauver le dessin éditable » enregistre un document de dessin dans le JSON du projet ; « Enregistrer les images dans le projet » ajoute aussi les images aplaties aux ressources et éventuellement au personnage. L'atelier conserve un seul document de travail par projet. Le format est limité à 1024 × 1024. Le découpage de spritesheets existant reste dans l'onglet Sprites.
- **Atelier audio** : importer un son, visualiser sa forme d'onde, sélectionner une plage à la souris ou par temps de début/fin, régler gain et fondus, écouter en boucle, exporter WAV PCM 16 bits ou ajouter le montage aux ressources. Montage d'une seule source à la fois, sans édition multipiste ni effets DSP avancés. Les réglages de boucle servent à la préécoute ; le WAV contient la sélection et les fondus, pas de métadonnée de boucle.
- **Timeline** : rotation des calques, sons synchronisés à un temps précis, volume par son, lecture de la prévisualisation et exécution dans le moteur. Les sons peuvent se superposer. Pas encore d'animation de caméra ni d'édition de courbe Bézier libre.
- **Interfaces** : éléments Panneau et Saisie, variable textuelle pour la saisie, opacité, ordre d'affichage, boutons de changement d'écran, possibilité de cacher les barres natives. Si vous masquez ces barres, créez un bouton permettant de les réafficher (masquer l'écran personnalisé) ou rechargez la page de test. Les dialogues et l'inventaire natifs ne sont pas encore des composants personnalisables.
- **Scènes** : rotation, symétrie horizontale et création de modèles de calques (prefabs) réutilisables. Le champ Groupe est une étiquette de classement, pas une hiérarchie de transformation. Les prefabs sont des copies indépendantes, pas des instances liées.

Installation identique à la V8 : conserver vendor, remplacer les fichiers du projet, Ctrl+F5. Exporter son JSON avant de mettre à jour. Pour revenir à un projet antérieur, importer sa sauvegarde. La démo autonome ne nécessite pas PHP ; la collaboration nécessite le serveur.

Vérifications : syntaxe du bundle JS, tests Chromium d'ouverture des ateliers, dessin avec plusieurs calques, enregistrement de ressources, décodage WAV et ajout du montage, création d'un son de timeline et d'un champ de saisie. Le rendu Twig sous XAMPP, les sorties sonores effectives et les scénarios combinant tous les nouveaux réglages n'ont pas fait l'objet d'un test exhaustif.

## V10 — Adventure Engine

Les quatre ateliers de la V9 sont conservés. Le format JSON reste en version 2 : les collections `quests` et `verbs` sont optionnelles et initialisées automatiquement lors du chargement d'un ancien projet.

- **Quêtes** : créer une quête, définir son statut initial, ses objectifs conditionnels et un indice. Une quête active se termine automatiquement lorsque tous ses objectifs (non vides) sont satisfaits. La commande `quest` change explicitement le statut.
- **Verbes** : créer les verbes dans leur onglet, puis associer un événement à chacun depuis l'inspecteur d'un calque ou d'une zone (Actions par verbe). Le mode Action directe conserve le comportement précédent. Un objet sélectionné dans l'inventaire garde la priorité sur le verbe.
- **Inventaire** : glisser un objet sur une zone ou sur un autre objet. Clic droit sur un objet pour lire sa description.
- **Dialogues** : portrait et doublage spécifiques à une réplique ; historique des 200 dernières répliques affiché via Historique. Options de taille et vitesse du texte (0 = instantané).
- **Calcul** : commande `expression`, cible = variable, expression = nombres, parenthèses, + - * / %, et références `{{id-variable}}`. Aucune exécution de JavaScript arbitraire.
- **Profondeur** : dans les propriétés de scène, régler Y éloigné, échelle éloignée et ordre du joueur. Sur un maillage de navigation, la taille du sprite varie selon sa position Y. La valeur 0 désactive l'échelle dynamique.
- **Sauvegarde** : cinq emplacements datés, sauvegarde rapide compatible avec le format antérieur. Options musique et effets indépendantes.
- **Débogueur** : disponible en mode Tester ; inspection de la scène, des objets, des quêtes, des événements effectués et modification des variables JSON.
- Le musée livré possède une quête de restauration des douze fragments et trois verbes. Un ancien projet local sauvegardé reste prioritaire ; exporter le JSON avant de réinitialiser le projet local si vous souhaitez retrouver la nouvelle démo.

Tests : syntaxe du bundle JS et des fichiers PHP ; Chromium, avec stockage simulé, pour le journal de quête, ses onglets d'édition, les options, un emplacement de sauvegarde/chargement et le débogueur. Le vrai rendu Twig, l'audio, la persistance navigateur et les nouveaux scénarios complexes restent à vérifier sur XAMPP. Les quatre ateliers n'ont pas fait l'objet d'une nouvelle refonte dans cette version. Les machines à états, PNJ autonomes, mini-jeux génériques, éditeur JS, points d'arrêt, coédition temps réel et exports bureau restent à faire.

## V12 — archive PHP/Twig

Cette archive contient les modules V11 et V12 (toolkit, toolkit-extra, toolkit-logic et expansion) et le template Studio 12. Installer ou conserver vendor (Composer/Twig). Accès : `http://n2i.local/?studio` pour éditer, `http://n2i.local/?play` pour jouer. Exporter le projet JSON existant avant de remplacer les fichiers. Les vérifications de syntaxe PHP et JavaScript ont été effectuées pour cette archive ; le rendu Twig natif et les nouvelles interactions n'ont pas été retestés sur XAMPP. Les limitations fonctionnelles de la V12 demeurent.
