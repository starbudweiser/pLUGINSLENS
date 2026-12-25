"""pLUGINSLENS, document « Guide » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Ouvrir des plugins, modifier des enregistrements, gérer les FormLists et enregistrer une copie.",
         "Open plugins, edit records, manage FormLists and save a copy."))
d.toc()

SEC = ("Démarrer", "Start")
d.opener("1", ("Prise en main", "Getting started"),
         ("Ouvrir des plugins et se repérer dans la fenêtre.", "Open plugins and find your way around."),
         "start.jpg", SEC)

d.add(title(SEC, ("Ouvrir des plugins", "Opening plugins")) +
      shot("accueil", ("La fenêtre au premier lancement.", "The window on first launch."), width="80%") +
      bullets([("Déposez des fichiers .esp, .esm ou .esl sur la fenêtre, cliquez sur <b>Ouvrir des plugins</b> ou tapez ⌘O.",
                "Drop .esp, .esm or .esl files on the window, click <b>Open plugins</b> or press ⌘O."),
               ("Deux fichiers de même nom ne s'ouvrent pas en même temps.", "Two files with the same name cannot be open together.")]),
      SEC)

d.add(title(SEC, ("La fenêtre principale", "The main window")) +
      shot_marked("fiche", [(11, 13), (31, 13), (22, 68), (93, 17)],
                  [("Ouvrir des plugins.", "Open plugins."),
                   ("Recherche (touche /), tri et filtre de groupes.", "Search (press /), sort order and group filter."),
                   ("Arbre des plugins, groupés par type. ⌘T le masque.", "Plugin tree, grouped by type. ⌘T hides it."),
                   ("Fiche de l'enregistrement choisi.", "Sheet of the selected record.")]),
      SEC)

d.add(title(SEC, ("Chercher et trier", "Search and sort")) +
      bullets([("La recherche accepte un type exact (WEAP), une partie d'EditorID ou des chiffres d'un FormID. Elle affiche 300 résultats au plus.",
                "Search takes an exact type (WEAP), part of an EditorID or digits of a FormID. It shows up to 300 results."),
               ("Le menu de tri propose l'ordre du fichier, l'EditorID ou le FormID.", "The sort menu offers file order, EditorID or FormID."),
               ("Le champ Groupes limite l'arbre aux types indiqués, séparés par des virgules.", "The Groups field limits the tree to the types you list, separated by commas."),
               ("<b>Récemment consultés</b> garde les 15 dernières fiches. <b>Épingler</b> ajoute un enregistrement à la section Épinglés.",
                "<b>Recently viewed</b> keeps the last 15 records. <b>Pin</b> adds a record to the Pinned section.")]),
      SEC)

SEC = ("Modifier", "Editing")
d.opener("2", ("Les enregistrements", "Records"),
         ("La fiche : identifiant, drapeaux, sous-enregistrements.", "The record sheet: ID, flags, subrecords."),
         "records.jpg", SEC, right=True)

d.add(title(SEC, ("La fiche", "The record sheet")) +
      bullets([("Le FormID et les drapeaux se modifient en hexadécimal. Des cases cochent les drapeaux courants.",
                "Edit the FormID and flags in hexadecimal. Checkboxes set the common flags."),
               ("Chaque sous-enregistrement s'édite en <b>Texte</b> ou en <b>Hexadécimal</b>. Une saisie invalide passe sur fond rouge et n'est pas appliquée.",
                "Edit each subrecord as <b>Text</b> or <b>Hexadecimal</b>. Invalid input turns red and is not applied."),
               ("Sur un champ de 4 octets, <b>Choisir…</b> y écrit le FormID d'un enregistrement pris dans un plugin ouvert.",
                "On a 4-byte field, <b>Choose…</b> writes the FormID of a record from any open plugin."),
               ("<b>Ajouter un sous-enregistrement</b> demande un type de quatre caractères. <b>Retirer</b> l'enlève.",
                "<b>Add a subrecord</b> asks for a four-character type. <b>Remove</b> takes it out."),
               ("<b>Cloner</b> crée une copie avec un FormID libre. <b>Supprimer</b> (ou ⌫ dans l'arbre) demande confirmation.",
                "<b>Clone</b> makes a copy with a free FormID. <b>Delete</b> (or ⌫ in the tree) asks first.")]) +
      note(("Une référence vers un enregistrement d'un autre plugin peut demander un maître. L'appli propose de l'ajouter aux seuls plugins composés de FormLists. Pour les autres, ajoutez-le dans xEdit puis rouvrez le plugin.",
            "A reference to a record from another plugin may need a master. The app offers to add it only to plugins made of FormLists. For others, add it in xEdit and reopen the plugin.")),
      SEC)

d.add(title(SEC, ("Mots-clés et globales", "Keywords and globals")) +
      shot("globale", ("Une variable globale : son type (Short, Long, Float) et sa valeur.", "A global variable: its type (Short, Long, Float) and value."), width="80%") +
      text("Un enregistrement qui a déjà des mots-clés affiche leur liste. Retirez-en, ajoutez-en avec <b>Ajouter un mot-clé…</b> ou glissez un KYWD depuis l'arbre.",
           "A record that already has keywords shows their list. Remove some, add one with <b>Add a keyword…</b> or drag a KYWD from the tree."),
      SEC)

SEC = ("FormLists", "FormLists")
d.opener("3", ("FormLists et copies", "FormLists and copying"),
         ("Remplir des listes et passer des enregistrements d'un plugin à l'autre.", "Fill lists and move records between plugins."),
         "lists.jpg", SEC)

d.add(title(SEC, ("L'éditeur de FormList", "The FormList editor")) +
      shot("formlist", ("Chaque entrée monte, descend ou se retire. Un clic sur son nom ouvre la fiche.", "Move each entry up or down, or remove it. Click its name to open it."), width="90%"),
      SEC)

d.add(title(SEC, ("Remplir et nettoyer", "Filling and cleaning")) +
      bullets([("<b>Glisser</b> des enregistrements depuis l'arbre, y compris d'un autre plugin ouvert. ⌘ ou ⇧ sélectionne plusieurs lignes.",
                "<b>Drag</b> records from the tree, including from another open plugin. ⌘ or ⇧ selects several rows."),
               ("<b>Importer…</b> lit un EditorID ou un FormID à 8 chiffres par ligne ; les lignes qui commencent par # sont ignorées.",
                "<b>Import…</b> reads one EditorID or 8-digit FormID per line; lines starting with # are ignored."),
               ("<b>Exporter…</b> donne la liste en texte à copier.", "<b>Export…</b> gives you the list as text to copy."),
               ("<b>Trier</b> par nom ou par FormID, <b>Retirer les doublons</b>, <b>Retirer les entrées cassées</b>.",
                "<b>Sort</b> by name or FormID, <b>Remove duplicates</b>, <b>Remove broken entries</b>."),
               ("Édition puis <b>Nouvelle FormList…</b> en crée une dans le plugin actif.", "Edit then <b>New FormList…</b> creates one in the active plugin.")]) +
      h3(("Copier et coller des enregistrements", "Copying and pasting records")) +
      text("Dans le menu Édition. Dans le même plugin, tous les types se collent. D'un plugin à l'autre, seules les FormLists passent. Le contenu des cellules ne se copie pas.",
           "In the Edit menu. Within one plugin, every type can be pasted. Between plugins, only FormLists can. The contents of cells cannot be copied."),
      SEC)

SEC = ("Outils", "Tools")
d.opener("4", ("Comparer et vérifier", "Compare and check"),
         ("Le menu Outils et la recherche des utilisations.", "The Tools menu and the usage search."),
         "tools.jpg", SEC, right=True)

d.add(title(SEC, ("Comparer deux plugins", "Comparing two plugins")) +
      shot("compare", ("Les différences entre deux versions d'un plugin.", "Differences between two versions of a plugin."), width="62%") +
      text("Les enregistrements sont associés par type et EditorID. Ceux qui n'ont pas d'EditorID ne sont pas comparés correctement. Chaque section montre 200 lignes au plus.",
           "Records are matched by type and EditorID. Records without an EditorID are not compared properly. Each section shows up to 200 lines."),
      SEC)

d.add(title(SEC, ("Côte à côte", "Side by side")) +
      shot("cote", ("Les champs différents sont sur fond rouge.", "Fields that differ have a red background."), width="68%") +
      text("Sélectionnez deux enregistrements puis Outils, <b>Comparer deux enregistrements…</b>. Glissez la poignée ⠿ d'un champ sur l'autre côté pour l'y copier.",
           "Select two records, then Tools, <b>Compare two records…</b>. Drag a field's ⠿ handle to the other side to copy it."),
      SEC)

d.add(title(SEC, ("Utilisations, doublons, journal", "Usage, duplicates, log")) +
      shot("utilise", ("Où est utilisé un mot-clé.", "Where a keyword is used."), width="50%") +
      bullets([("<b>Où est-il utilisé ?</b> cherche les champs de 4 octets égaux au FormID. Il peut se tromper dans les deux sens.",
                "<b>Where is it used?</b> looks for 4-byte fields equal to the FormID. It can be wrong both ways."),
               ("<b>Doublons…</b> liste les FormID répétés et les EditorID partagés.", "<b>Duplicates…</b> lists repeated FormIDs and shared EditorIDs."),
               ("<b>Statistiques…</b> compte les enregistrements par type. <b>Journal des modifications…</b> retrace la session en cours.",
                "<b>Statistics…</b> counts records by type. <b>Change log…</b> lists what you changed in this session.")]),
      SEC)

SEC = ("Enregistrer", "Saving")
d.chapter("5", ("Enregistrer, annuler, reprendre", "Save, undo, resume"))
d.add(title(SEC, ("Enregistrer une copie", "Saving a copy")) +
      text("Fichier, <b>Enregistrer une copie…</b> (⌘S). La fenêtre propose le nom d'origine. Si vous gardez ce nom dans le dossier d'origine, macOS demande s'il faut remplacer le fichier : changez le nom ou le dossier pour le conserver.",
           "File, <b>Save a copy…</b> (⌘S). The dialog suggests the original name. If you keep that name in the original folder, macOS asks whether to replace the file: change the name or folder to keep it.") +
      bullets([("Les enregistrements compressés sont écrits sans compression.", "Compressed records are written uncompressed."),
               ("Le nombre d'enregistrements de l'en-tête est recalculé.", "The record count in the header is recalculated.")]) +
      h3(("Annuler et verrouiller", "Undo and lock")) +
      bullets([("⌘Z annule, ⇧⌘Z ou ⌘Y rétablit, jusqu'à 50 étapes par plugin.", "⌘Z undoes, ⇧⌘Z or ⌘Y redoes, up to 50 steps per plugin."),
               ("<b>Verrouiller</b>, dans l'arbre, empêche toute modification d'un plugin.", "<b>Lock</b>, in the tree, prevents any change to a plugin.")]),
      SEC)

d.add(title(SEC, ("Sessions et espaces de travail", "Sessions and workspaces")) +
      bullets([("Avec <b>Mémoriser les plugins entre les sessions</b> (activé au départ), l'appli garde une copie de chaque plugin ouvert, modifications comprises, et la rouvre au lancement. L'historique d'annulation n'est pas gardé.",
                "With <b>Remember plugins between sessions</b> (on by default), the app keeps a copy of each open plugin, changes included, and reopens it at launch. Undo history is not kept."),
               ("Fermer un plugin efface sa copie mémorisée.", "Closing a plugin deletes its remembered copy."),
               ("Un <b>espace de travail</b> retient les noms des plugins ouverts. Le charger ferme les autres. Un plugin fermé depuis doit être rouvert à la main ; l'appli en donne la liste.",
                "A <b>workspace</b> stores the names of the open plugins. Loading it closes the others. A plugin you closed since must be reopened by hand; the app lists them.")]) +
      h3(("Langue et mises à jour", "Language and updates")) +
      bullets([("Le menu Langue propose Automatique, français, anglais, espagnol et italien.", "The Language menu offers Automatic, English, French, Spanish and Italian."),
               ("L'appli cherche une nouvelle version une fois par jour sur GitHub et propose <b>Installer et relancer</b>, Plus tard ou Ignorer cette version. Elle n'installe rien sans votre clic.",
                "The app looks for a new version on GitHub once a day and offers <b>Install and relaunch</b>, Later or Skip this version. It installs nothing until you click.")]),
      SEC)

d.chapter("6", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("pLUGINSLENS fait partie du Skyrim Mac Toolkit.", "pLUGINSLENS is part of the Skyrim Mac Toolkit.") +
      note(("Licence MIT, en l'état et sans garantie. Aide : discord.gg/jRS4rvynx6. Bogues : github.com/starbudweiser/pLUGINSLENS/issues. Soutien facultatif : github.com/sponsors/starbudweiser.",
            "MIT license, as is and without warranty. Help: discord.gg/jRS4rvynx6. Bugs: github.com/starbudweiser/pLUGINSLENS/issues. Optional support: github.com/sponsors/starbudweiser.")),
      ("Licence", "License"))
