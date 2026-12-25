"""pLUGINSLENS, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Lire, comparer et modifier des plugins Skyrim (.esp, .esm, .esl) sur Mac, sans installation du jeu.",
         "Read, compare and edit Skyrim plugins (.esp, .esm, .esl) on a Mac, with no game installed."))
d.toc()

SEC = ("Pourquoi", "Why")
d.opener("1", ("Pourquoi pLUGINSLENS", "Why pLUGINSLENS"),
         ("Vérifier un plugin ou corriger une FormList sur Mac, sans passer par Windows ni par une machine virtuelle.",
          "Check a plugin or fix a FormList on a Mac, without Windows or a virtual machine."),
         "why.jpg", SEC)

d.add(title(SEC, ("Ce que fait l'appli", "What the app does")) +
      cards([("Parcourir", "Plusieurs plugins ouverts à la fois, rangés par groupe, avec une recherche par EditorID, FormID ou type.",
              "Browse", "Several plugins open at once, arranged by group, searchable by EditorID, FormID or type."),
             ("Modifier", "Sous-enregistrements en texte ou en hexadécimal, drapeaux, mots-clés, variables globales et FormLists.",
              "Edit", "Subrecords as text or hexadecimal, flags, keywords, global variables and FormLists."),
             ("Comparer", "Deux plugins entre eux, ou deux enregistrements côte à côte avec copie d'un champ par glisser.",
              "Compare", "Two plugins against each other, or two records side by side with drag-to-copy fields."),
             ("Protéger l'original", "Les changements restent en mémoire jusqu'à ce que vous enregistriez une copie. Un plugin se verrouille d'un clic.",
              "Protect the original", "Changes stay in memory until you save a copy. One click locks a plugin.")]) +
      note(("L'appli ne remplace pas xEdit pour les gros travaux. Elle couvre les vérifications courantes et les petites corrections.",
            "The app does not replace xEdit for heavy work. It covers everyday checks and small fixes.")),
      SEC)

d.add(title(SEC, ("La fiche d'un enregistrement", "The record sheet")) +
      shot("fiche", ("L'arbre à gauche, la fiche à droite, ici une arme d'un plugin de démonstration et ses trois mots-clés.",
                     "The tree on the left, the record on the right: here a weapon from a demo plugin and its three keywords."), width="88%"),
      SEC)

SEC = ("Fonctionnement", "How it works")
d.opener("2", ("Comment ça marche", "How it works"),
         ("Ouvrir, modifier, enregistrer une copie.", "Open, edit, save a copy."),
         "how.jpg", SEC, right=True)

d.add(title(SEC, ("En quatre étapes", "In four steps")) +
      steps([("<b>Ouvrir.</b> Déposez un ou plusieurs plugins sur la fenêtre, ou cliquez sur Ouvrir des plugins.",
              "<b>Open.</b> Drop one or more plugins on the window, or click Open plugins."),
             ("<b>Chercher.</b> Parcourez l'arbre ou tapez un EditorID, un FormID ou un type dans la recherche.",
              "<b>Find.</b> Browse the tree or type an EditorID, a FormID or a type in the search field."),
             ("<b>Modifier.</b> Changez les champs dans la fiche. Annuler revient en arrière.",
              "<b>Edit.</b> Change the fields in the record sheet. Undo takes you back."),
             ("<b>Enregistrer une copie.</b> Donnez au fichier un autre nom ou un autre dossier pour garder l'original.",
              "<b>Save a copy.</b> Give the file another name or folder to keep the original.")]),
      SEC)

d.add(title(SEC, ("Les FormLists", "FormLists")) +
      shot("formlist", ("Les entrées d'une FormList : glisser depuis l'arbre, importer, trier, nettoyer.",
                        "The entries of a FormList: drag from the tree, import, sort, clean up."), width="88%"),
      SEC)

SEC = ("En bref", "At a glance")
d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de pLUGINSLENS.", "Technical facts and limits of pLUGINSLENS."),
         "brief.jpg", SEC)

d.add(title(SEC, ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "2.0.4, licence MIT"], ["Version", "2.0.4, MIT license"]),
             (["Système", "macOS 15 ou plus, Apple Silicon"], ["System", "macOS 15 or later, Apple Silicon"]),
             (["Fichiers", ".esp, .esm, .esl"], ["Files", ".esp, .esm, .esl"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "English, French, Spanish, Italian"]),
             (["Réseau", "seulement la recherche de mises à jour sur GitHub"], ["Network", "only the update check on GitHub"])]) +
      h3(("Ce que pLUGINSLENS ne fait pas", "What pLUGINSLENS does not do")) +
      bullets([("Il n'envoie aucun plugin sur un serveur.", "It never uploads a plugin to a server."),
               ("Il n'ajoute un maître qu'aux plugins composés uniquement de FormLists.", "It adds a master only to plugins made of FormLists alone."),
               ("Il ne renumérote pas les références à l'intérieur des autres types d'enregistrements.", "It does not renumber references inside other record types."),
               ("Il ne vérifie pas qu'un plugin modifié fonctionnera en jeu.", "It does not check that an edited plugin will work in game.")]),
      SEC)

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("pLUGINSLENS fait partie du Skyrim Mac Toolkit.", "pLUGINSLENS is part of the Skyrim Mac Toolkit.") +
      text(["pLUGINSLENS est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/pLUGINSLENS</b>."],
           ["pLUGINSLENS is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/pLUGINSLENS</b>."], tags=True) +
      note(("<b>♥ Soutenir le projet</b> est facultatif, aucune fonction n'est bloquée : github.com/sponsors/starbudweiser.",
            "<b>♥ Supporting the project</b> is optional and no feature is locked: github.com/sponsors/starbudweiser.")),
      ("Licence", "License"))
