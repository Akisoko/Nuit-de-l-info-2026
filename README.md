# Horizon 2046 — Les choses qui restent / V6 Studio

Jeu d’aventure Point & Click 2D pour la Nuit de l’Info 2026. La V6 conserve les dessins et les contenus de la V5, mais passe à une interface occupant la fenêtre et ajoute un éditeur visuel de scènes.

## Installation sur XAMPP

1. Sauvegarder le projet précédent.
2. Extraire l’archive dans `C:\xampp\htdocs\n2i`, au même niveau que `composer.json`. Conserver `vendor/` si Twig est déjà installé.
3. Si nécessaire seulement : `composer install` (PHP 8.1+).
4. Démarrer Apache ; ouvrir `http://n2i.local/` si le VirtualHost pointe vers `public`, ou `http://localhost/n2i/public/`.
5. Actualiser avec Ctrl+F5.

Aucune nouvelle dépendance. Le bouton « Plein écran » utilise l’API native du navigateur si celle-ci est disponible. La scène conserve son ratio 1200 × 680 (pas de déformation ni de recadrage), d’où des bandes latérales ou verticales selon la taille de l’écran. Sur mobile, le mode paysage est conseillé.

## Jouer

Cliquer sur le sol pour marcher, sur une porte pour entrer, sur un tableau pour l’inspecter. Le bouton « Objets » permet d'afficher ou masquer les étiquettes. Le bouton « Carnet » ouvre les interactions textuelles et la progression. Les douze fragments, le quiz, les capsules et l’inventaire restent disponibles.

## Horizon / Studio — éditeur de scènes

Cliquer sur « Éditeur » dans le menu supérieur. Trois espaces : liste des scènes et interactions à gauche, décor au centre, inspecteur à droite.

- Sélectionner une scène : changer son nom, sa description et sa narration à l’entrée. Si la narration est vide, le texte original reste utilisé pour les six scènes d’origine.
- Sélectionner un décor existant ou importer un PNG, JPG, WebP de 2 Mo maximum. L’image sera ajustée au ratio de la scène ; privilégier un décor 1200 × 680.
- Créer une scène avec « + Nouvelle scène ». Elle est accessible depuis le plan ; créer une porte dans une autre scène pour y accéder naturellement. Les scènes `hall` et `atelier` sont obligatoires.
- Ajuster le départ du personnage, la hauteur du sol (depuis le haut) et la taille du personnage en pourcentage de la scène.
- Créer une interaction avec « + Zone interactive ». Choisir son nom, son action et sa destination : porte vers une scène, archive existante, archiviste, quiz/capsule ou dialogue libre. La voix et le texte personnalisé sont facultatifs sauf pour le dialogue libre.
- Glisser la zone sur le décor ; tirer le carré inférieur droit pour la redimensionner. L’aimant aligne sur des pas de 10 px ; les champs X/Y/L/H permettent une saisie précise.
- « Appliquer & jouer » valide la configuration et recharge les scènes sans perdre la progression de la visite. La version est sauvegardée dans le stockage local si disponible.
- « Exporter JSON » crée un fichier `game-project.json` contenant les scènes, interactions et images personnalisées. « Importer » charge un fichier exporté. Il faut ensuite appliquer.
- « Revenir au projet d’origine » charge la configuration du serveur dans l’éditeur ; appliquer pour l’activer et retirer la surcharge locale.

### Travail en équipe et publication

L’éditeur ne modifie aucun fichier serveur par lui-même. Pour publier une configuration commune : exporter le JSON puis le placer dans `data/game-project.json` sur le projet PHP. Le serveur injecte cette configuration dans le HTML ; les visiteurs sans surcharge locale la chargent automatiquement. Les modifications locales ont priorité ; revenir au projet d’origine pour adopter une nouvelle version serveur. Ne pas modifier le fichier JSON avec des données non fiables. Versionner le JSON avec Git et éviter les modifications simultanées sur la même configuration.

Les images importées sont intégrées au JSON en base64. Si le stockage local est plein (notamment après plusieurs images), l’éditeur avertit et conserve la session : exporter le fichier avant de quitter. Une limite de 20 Mo s’applique à l’import JSON. L’éditeur est conçu pour la création de scènes et d’interactions, pas pour l’animation par spritesheet, la physique, un graphe de dialogues à embranchements ou un inventaire d’énigmes. Pour modifier le texte pédagogique des archives et les questions, utiliser les fichiers PHP existants.

## Structure

- `data/scenes.php` : scènes de départ, coordonnées fixes 1200 × 680.
- `data/game-project.json` : configuration commune facultative, exportée depuis Studio.
- `data/exhibits.php`, `rooms.php`, `questions.php` : contenus pédagogiques.
- `public/assets/js/project.js` : modèle de scène, validation et rendu dynamique.
- `public/assets/js/editor.js` : éditeur, glisser-déposer, import/export, sauvegarde.
- `public/assets/js/game.js` : moteur 2D, marche, interactions et transitions.
- `public/assets/css/fullscreen.css` : interface de jeu plein écran de fenêtre.
- `public/assets/css/editor.css` : interface de création.
- `templates/partials/editor.html.twig` : structure de Studio.
- `public/assets/scenes/` : illustrations SVG, personnage et portraits.
- `tools/draw_scenes.py` : régénération des illustrations.

## Vérifications et limites

Syntaxe PHP et JavaScript vérifiée. Chromium : tests du rendu compatible Twig en HTML autonome avec stockage local simulé ; navigation, restauration des 12 fragments, quiz, filtres, édition de scène, glisser-déposer et redimensionnement, création de salle et de dialogue, export/import et rejet d'un JSON invalide, rechargement de la configuration, affichage mobile. Le rendu Twig natif, le stockage natif et la publication PHP d'un JSON exporté doivent être vérifiés sur XAMPP, le serveur local de test et Composer étant indisponibles ici. `php tests/smoke.php` permet de vérifier Twig après installation.
