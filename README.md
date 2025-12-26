# 📊 Automated Sales Analytics – Data Analyst Project

## 🎯 Objectif du projet
Ce projet a pour objectif de concevoir une **chaîne complète de traitement et d’analyse de données** allant de l’ingestion automatisée des données jusqu’à leur visualisation dans un dashboard Power BI.

Il simule un **cas réel en entreprise** pour un poste de **Data Analyst orienté automatisation et BI**.

---

## 🧱 Architecture du projet

Le projet repose sur une architecture **ETL + Base relationnelle + BI** :

- **Sources de données** : fichiers CSV
- **ETL** : Python (Pandas)
- **Base de données** : MySQL
- **Modélisation** : Schéma en étoile
- **Visualisation** : Power BI


---

## 🗃️ Modélisation des données

La base MySQL est modélisée selon un **schéma en étoile**, standard en Business Intelligence :

### Table de faits
- `sales_fact`  
  - date  
  - customer_id  
  - product_id  
  - store_id  
  - quantity  
  - unit_price  
  - total_price  

### Tables de dimensions
- `customers` : informations clients (segment, pays, ville…)
- `products` : catalogue produits (catégorie, marque…)
- `stores` : magasins et canaux de vente

Cette modélisation permet une **analyse multidimensionnelle performante**.

---

## ⚙️ Pipeline ETL automatisé (Python)

Le script `etl_pipeline.py` permet de :

1. Charger les fichiers CSV
2. Nettoyer et préparer les données
3. Calculer les indicateurs clés (ex : total_price)
4. Insérer automatiquement les données dans MySQL
5. Garantir la cohérence entre les tables (clés étrangères)

Technologies utilisées :
- Python 3
- Pandas
- mysql-connector-python

---

## 📊 Dashboard Power BI

Le dashboard Power BI est connecté directement à la base MySQL.

### KPI principaux
- Chiffre d’affaires total
- Quantité totale vendue
- Panier moyen

### Analyses disponibles
- Chiffre d’affaires par catégorie produit
- Performance par pays et magasin
- Analyse par segment client
- Évolution temporelle des ventes

Le modèle Power BI repose sur :
- Relations **Many-to-One**
- Mesures DAX personnalisées
- Filtres interactifs

---

## 🧠 Compétences mises en œuvre

### Data & BI
- Modélisation de données (schéma en étoile)
- SQL (requêtes, relations, clés étrangères)
- Power BI (DAX, visualisations, modélisation)

### Automatisation
- Développement d’un pipeline ETL automatisé
- Intégration Python ↔ MySQL
- Structuration d’un projet data complet

### Outils
- Python (Pandas)
- MySQL
- Power BI
- Git / GitHub
- Windows / PowerShell

---

## 🚀 Résultat

Ce projet démontre la capacité à :
- Concevoir une base décisionnelle
- Automatiser le chargement des données
- Construire un dashboard BI exploitable par les métiers
- Travailler avec une architecture proche des standards entreprise

---

## 📌 Ligne CV associée

**Data Analyst – Projet personnel**
> Développement d’un pipeline ETL automatisé en Python (Pandas) pour alimenter une base MySQL modélisée en schéma en étoile, et conception d’un dashboard Power BI avec KPI business et analyses multidimensionnelles.

---

## 📎 Auteur
Projet réalisé dans le cadre d’une montée en compétences Data Analyst orientée BI et automatisation.
