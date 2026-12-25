# pLUGINSLENS : guide de l'utilisateur

pLUGINSLENS lit, compare et modifie les plugins Skyrim (`.esp`, `.esm`, `.esl`) sur Mac, sans installation du jeu. Il faut macOS 15 ou plus récent et un Mac Apple Silicon.

Il ne remplace pas xEdit pour les gros travaux. Il sert aux vérifications courantes et aux petites corrections.

![La fiche d'un enregistrement](img/fiche-fr.png)

## Ouvrir des plugins

Déposez un ou plusieurs fichiers sur la fenêtre, cliquez sur **Ouvrir des plugins** ou tapez ⌘O. Deux fichiers de même nom ne peuvent pas être ouverts en même temps.

## Se repérer

- L'arbre, à gauche, range les enregistrements de chaque plugin par groupe. ⌘T l'affiche ou le masque.
- La recherche (touche `/`) accepte un type exact (`WEAP`), une partie d'EditorID ou des chiffres d'un FormID. Elle affiche 300 résultats au plus.
- Le menu de tri propose l'ordre du fichier, l'EditorID ou le FormID.
- Le champ **Groupes** limite l'arbre aux types indiqués, séparés par des virgules.
- **Récemment consultés** garde les 15 dernières fiches. **Épingler** ajoute un enregistrement à la section **Épinglés**.

## Modifier un enregistrement

- Le FormID et les drapeaux se modifient en hexadécimal. Des cases cochent les drapeaux courants.
- Chaque sous-enregistrement s'édite en texte ou en hexadécimal. Une saisie invalide passe sur fond rouge et n'est pas appliquée.
- Sur un champ de 4 octets, **Choisir…** écrit le FormID d'un enregistrement pris dans un plugin ouvert.
- **Ajouter un sous-enregistrement** demande un type de quatre caractères. **Retirer** enlève un sous-enregistrement.
- **Cloner** crée une copie avec un FormID libre. **Supprimer** (ou ⌫ dans l'arbre) demande confirmation.
- Un enregistrement qui a des mots-clés affiche leur liste : retirez-en, ajoutez-en ou glissez un KYWD depuis l'arbre.
- Une variable globale a un type (Short, Long, Float) et une valeur.

### Les maîtres

Une référence vers un enregistrement d'un autre plugin peut demander un nouveau maître. L'appli propose de l'ajouter aux seuls plugins composés de FormLists, et refuse les dépendances circulaires. Pour les autres plugins, ajoutez le maître dans xEdit puis rouvrez le fichier.

## FormLists

![L'éditeur de FormList](img/formlist-fr.png)

- Glissez des enregistrements depuis l'arbre, y compris d'un autre plugin ouvert. ⌘ ou ⇧ sélectionne plusieurs lignes.
- **Importer…** lit un EditorID ou un FormID hexadécimal à 8 chiffres par ligne. Les lignes qui commencent par `#` sont ignorées.
- **Exporter…** donne la liste en texte.
- Triez par nom ou par FormID, retirez les doublons ou les entrées cassées, déplacez les entrées une à une.
- **Édition → Nouvelle FormList…** en crée une dans le plugin actif.

## Copier et coller des enregistrements

Le menu **Édition** contient **Copier les enregistrements** et **Coller les enregistrements**. Dans le même plugin, tous les types se collent. D'un plugin à l'autre, seules les FormLists passent. Le contenu des cellules ne se copie pas.

## Comparer et vérifier

![Comparaison côte à côte](img/cote-fr.png)

- **Outils → Comparer deux enregistrements…** : les champs différents sont sur fond rouge. Glissez la poignée ⠿ d'un champ de l'autre côté pour l'y copier.
- **Outils → Comparer deux plugins…** associe les enregistrements par type et EditorID. Ceux qui n'ont pas d'EditorID ne sont pas comparés correctement. Chaque section montre 200 lignes au plus.
- **Où est-il utilisé ?** cherche les champs de 4 octets égaux au FormID. Il peut se tromper dans les deux sens.
- **Outils → Doublons…**, **Statistiques…** et **Journal des modifications…** (session en cours).

## Enregistrer, annuler, verrouiller

**Fichier → Enregistrer une copie…** (⌘S) propose le nom d'origine. Si vous gardez ce nom dans le dossier d'origine, macOS demande s'il faut remplacer le fichier : changez le nom ou le dossier pour conserver l'original.

Les enregistrements compressés sont écrits sans compression et le nombre d'enregistrements de l'en-tête est recalculé.

⌘Z annule, ⇧⌘Z ou ⌘Y rétablit, jusqu'à 50 étapes par plugin. **Verrouiller**, dans l'arbre, empêche toute modification d'un plugin.

## Sessions et espaces de travail

Avec **Fichier → Mémoriser les plugins entre les sessions** (activé au départ), l'appli garde une copie de chaque plugin ouvert, modifications comprises, dans `~/Library/Application Support/PluginLens/session`, et la rouvre au lancement. L'historique d'annulation n'est pas gardé. Fermer un plugin efface sa copie. Si l'option est désactivée, l'appli demande confirmation avant de quitter avec des modifications non enregistrées.

Un espace de travail retient les noms des plugins ouverts. Le charger ferme les autres. Un plugin fermé depuis doit être rouvert à la main ; l'appli en donne la liste.

## Langue et mises à jour

Le menu **Langue** propose Automatique, français, anglais, espagnol et italien.

L'appli cherche une nouvelle version une fois par jour sur GitHub. Elle propose **Installer et relancer**, **Plus tard** ou **Ignorer cette version**, et n'installe rien sans votre clic. Le menu de l'appli permet aussi de rechercher les mises à jour à la demande.

## Licence et soutien

Licence MIT, sans garantie. Aide : [Discord du Skyrim Mac Toolkit](https://discord.gg/jRS4rvynx6). Bogues : [GitHub Issues](https://github.com/starbudweiser/pLUGINSLENS/issues). [♥ Soutenir le projet](https://github.com/sponsors/starbudweiser).
