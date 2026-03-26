# Bookworm - NLP Book Analysis Engine

## Description
Bookworm est un moteur NLP (Traitement du Langage Naturel) sous forme de prototype, conçu pour effectuer des opérations d'analyse sur des livres issus du Projet Gutenberg via une interface en ligne de commande (CLI) dédiée. 

L'objectif de cet outil léger est de générer des "cartes de livres" (book cards). Ces fiches structurées permettent aux éditeurs et aux maisons d'édition d'appréhender rapidement les thématiques et d'avoir une vue d'ensemble d'une œuvre sans avoir à la lire dans son intégralité.

## Fonctionnalités Principales

Le script `bookworm.py` expose plusieurs commandes CLI permettant d'exécuter des tâches NLP spécifiques :

* **`--info <ID>`** : Récupère les métadonnées de base d'un livre (Titre, Auteurs, Catégories) depuis une base de données locale.
* **`--lexdiv <ID>`** : Mesure la diversité lexicale de l'œuvre. Renvoie des métriques telles que le nombre total de tokens, de mots uniques, de mots rencontrés une seule fois , et le ratio type-token (TTR).
* **`--topics <ID>`** : Révèle les thèmes principaux du livre en extrayant les 10 mots les plus fréquents pour chaque section ou chapitre.
* **`--entities <ID>`** : Effectue une reconnaissance d'entités pour identifier les personnages et les lieux mentionnés dans l'histoire.
* **`--summarize <ID>`** : Condense le texte pour fournir un résumé court de l'œuvre.
* **`--similar <ID>`** : Compare l'œuvre cible avec une collection de référence pour identifier des ressemblances thématiques ou stylistiques, et retourne les 5 livres les plus similaires.
* **`--card <ID>`** : Compile l'ensemble des informations extraites précédemment dans un format compact et structuré (JSON).

## Architecture du Projet

Le projet suit des standards de code propre et une structure modulaire. Les opérations lourdes ont été optimisées afin de ne pas utiliser de modèles volumineux, garantissant ainsi une exécution rapide sans consommer trop de ressources.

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
    └── downloader.py   # Gestion des requêtes HTTP vers le Proj

Les dépendance nécessaires sont données dans le `requirement.py`