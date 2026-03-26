# Bookworm - NLP Book Analysis Engine

## Description
[cite_start]Bookworm est un moteur NLP (Traitement du Langage Naturel) sous forme de prototype, conçu pour effectuer des opérations d'analyse sur des livres issus du Projet Gutenberg via une interface en ligne de commande (CLI) dédiée[cite: 7]. 

[cite_start]L'objectif de cet outil léger est de générer des "cartes de livres" (book cards)[cite: 6]. [cite_start]Ces fiches structurées permettent aux éditeurs et aux maisons d'édition d'appréhender rapidement l'essence et les thématiques d'une œuvre sans avoir à la lire dans son intégralité[cite: 6, 68].

## Fonctionnalités Principales

Le script `bookworm.py` expose plusieurs commandes CLI permettant d'exécuter des tâches NLP spécifiques :

* **`--info <ID>`** : Récupère les métadonnées de base d'un livre (Titre, Auteurs, Catégories) depuis une base de données locale.
* [cite_start]**`--lexdiv <ID>`** : Mesure la diversité lexicale de l'œuvre[cite: 18]. [cite_start]Renvoie des métriques telles que le nombre total de tokens, de mots uniques, d'hapax, et le ratio type-token (TTR)[cite: 23, 25, 26, 27].
* [cite_start]**`--topics <ID>`** : Révèle les thèmes principaux du livre en extrayant les 10 mots les plus fréquents pour chaque section ou chapitre[cite: 41, 43].
* [cite_start]**`--entities <ID>`** : Effectue une reconnaissance d'entités nommées (NER) pour identifier les personnages et les lieux mentionnés dans l'histoire[cite: 44, 45].
* [cite_start]**`--summarize <ID>`** : Condense le texte pour fournir un résumé court et concis de l'œuvre[cite: 52, 53].
* [cite_start]**`--similar <ID>`** : Compare l'œuvre cible avec une collection de référence pour identifier des ressemblances thématiques ou stylistiques, et retourne les 5 livres les plus similaires[cite: 57, 58].
* [cite_start]**`--card <ID>`** : Compile l'ensemble des informations extraites précédemment dans un format compact et structuré (JSON)[cite: 68, 69].

## Architecture du Projet

[cite_start]Le projet suit des standards de code propre et une structure modulaire[cite: 91, 100]. [cite_start]Les opérations lourdes ont été optimisées afin de ne pas utiliser de modèles volumineux, garantissant ainsi une exécution rapide sans consommer trop de ressources[cite: 97].

```text
.
├── bookworm.py         # Point d'entrée principal (Gestion du CLI)
├── Gutenberg.csv       # Base de données locale des métadonnées
├── nlp/                # Modules de traitement du langage
│   ├── card.py
│   ├── entities.py
│   ├── lexdiv.py
│   ├── similar.py
│   ├── summarize.py
│   └── topics.py
└── utils/
    └── downloader.py   # Gestion des requêtes HTTP vers le Projet Gutenberg