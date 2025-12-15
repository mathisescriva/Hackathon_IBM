# Agent de Veille Technologique et Analyse de Sentiment

## 📋 Vue d'ensemble

Ce projet implémente un agent intelligent capable de :
1. Interroger le web via une API de recherche/news
2. Analyser le sentiment des résultats obtenus
3. Générer un résumé synthétique des tendances

## 🎯 Objectifs du Hackathon

- **Étape 1** : Configuration des clés API (20%)
- **Étape 2** : Connexion externe - Agent Web Scraper (30%)
- **Étape 3** : Intelligence/Analyse - Analyse de sentiment (30%)
- **Étape 4** : Orchestration - Agent Superviseur (20%)

## 🚀 Installation et Configuration

### Prérequis

1. **Python 3.11-3.13** installé
2. **Docker** (Rancher ou Colima recommandé)
3. **16GB RAM minimum** (19GB si Document Processing activé)
4. **8 cores CPU**
5. **25GB d'espace disque**

### Installation de l'ADK

```bash
pip install --upgrade ibm-watsonx-orchestrate
```

### Configuration de l'API NewsAPI

1. Créez un compte gratuit sur [NewsAPI.org](https://newsapi.org/)
2. Obtenez votre clé API gratuite
3. Configurez le fichier `config/api_config.json` (voir Étape 1)

### Démarrage du serveur Developer Edition

```bash
# Démarrer le serveur local
orchestrate server start --accept-terms-and-conditions

# Activer l'environnement local
orchestrate env activate local
```

## 📁 Structure du Projet

```
Hackathon_IBM/
├── README_HACKATHON.md          # Ce fichier
├── config/
│   └── api_config.json          # Configuration des clés API (Étape 1)
├── tools/
│   ├── web_scraper.py           # Tool pour interroger l'API web (Étape 2)
│   ├── sentiment_analyzer.py    # Tool pour analyser le sentiment (Étape 3)
│   └── requirements.txt         # Dépendances Python
├── agents/
│   └── veille_techno_supervisor.yaml  # Agent superviseur (Étape 4)
└── import-all.sh                # Script d'import automatique
```

## 🔧 Étapes d'Implémentation

### Étape 1 : Configuration des Clés API (20%)

**Objectif** : Créer un fichier JSON de configuration pour stocker les clés API.

**Fichier** : `config/api_config.json`

```json
{
  "news_api": {
    "base_url": "https://newsapi.org/v2",
    "api_key": "VOTRE_CLE_API_ICI",
    "default_query": "innovation IA 2025",
    "language": "fr",
    "sort_by": "publishedAt"
  }
}
```

**Compétences testées** :
- Lecture de documentation API
- Manipulation de fichiers de configuration standard

### Étape 2 : Agent Web Scraper (30%)

**Objectif** : Créer un tool qui interroge l'API NewsAPI et récupère des articles.

**Fichier** : `tools/web_scraper.py`

**Fonctionnalités** :
- Appel HTTP à l'API NewsAPI
- Extraction des champs clés (titre, URL, extrait, date)
- Gestion des erreurs et validation des réponses

**Compétences testées** :
- Compréhension du protocole API REST
- Traitement basique de données JSON

### Étape 3 : Agent d'Analyse de Sentiment (30%)

**Objectif** : Créer un tool qui analyse le sentiment des articles récupérés.

**Fichier** : `tools/sentiment_analyzer.py`

**Fonctionnalités** :
- Analyse de sentiment par article (Positif, Négatif, Neutre)
- Synthèse globale des tendances
- Génération d'un résumé de 3-4 lignes

**Compétences testées** :
- Prompt Engineering avancé
- Application du RAG/LLM pour l'analyse de contenu

### Étape 4 : Agent Superviseur (20%)

**Objectif** : Orchestrer le workflow complet avec un agent superviseur.

**Fichier** : `agents/veille_techno_supervisor.yaml`

**Workflow** :
1. Agent d'Interrogation (Étape 2) → Récupère les articles
2. Agent d'Analyse (Étape 3) → Analyse le sentiment
3. Présentation du résultat final avec statistiques

**Compétences testées** :
- Conception d'architecture d'agents (Superviseur/Spécialisé)
- Logique de workflow

## 🎮 Utilisation

### Import des Tools et Agents

```bash
# Installer les dépendances
pip install -r tools/requirements.txt

# Importer les tools
orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt
orchestrate tools import -k python -f tools/sentiment_analyzer.py -r tools/requirements.txt

# Importer l'agent superviseur
orchestrate agents import -f agents/veille_techno_supervisor.yaml

# Ou utiliser le script automatique
./import-all.sh
```

### Lancer l'interface de chat

```bash
orchestrate chat start
```

### Exemples de requêtes

- "Donne-moi l'état de la veille sur l'IA générative"
- "Analyse les dernières tendances en intelligence artificielle"
- "Quel est le sentiment autour de l'innovation technologique en 2025 ?"

## 📊 Critères d'Évaluation

| Critère | Poids | Description |
|---------|-------|-------------|
| Configuration (Étape 1) | 20% | Fichier JSON/YAML bien formé et utilisé pour stocker la clé API |
| Connexion Externe (Étape 2) | 30% | L'agent parvient à interroger l'API web et à récupérer un jeu de données non trivial |
| Intelligence/Analyse (Étape 3) | 30% | Qualité du prompt pour l'analyse de sentiment et pertinence du résumé généré |
| Orchestration (Étape 4) | 20% | Fluidité et efficacité du workflow, incluant l'utilisation d'un Agent Superviseur |

## 🔍 Dépannage

### Le serveur ne démarre pas
- Vérifiez que Docker est en cours d'exécution
- Vérifiez les ressources système (RAM, CPU)
- Consultez les logs : `docker ps` et `docker logs <container_id>`

### Erreur d'import des tools
- Vérifiez que Python 3.11-3.13 est installé
- Vérifiez que toutes les dépendances sont installées : `pip install -r tools/requirements.txt`
- Vérifiez la syntaxe Python des tools

### Erreur de connexion API
- Vérifiez que votre clé API est correcte dans `config/api_config.json`
- Vérifiez votre connexion internet
- Vérifiez les limites de votre plan NewsAPI (gratuit : 100 requêtes/jour)

## 📚 Ressources

- [Documentation ADK](https://developer.watson-orchestrate.ibm.com)
- [NewsAPI Documentation](https://newsapi.org/docs)
- [Exemples ADK](https://github.com/IBM/ibm-watsonx-orchestrate-adk/tree/main/examples)

## 🎓 Bonne chance !

Ce projet vous permet de démontrer vos compétences en :
- Intégration d'APIs externes
- Développement d'agents intelligents
- Analyse de sentiment avec LLM
- Orchestration de workflows complexes

