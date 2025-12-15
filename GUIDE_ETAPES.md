# Guide Détaillé - Agent de Veille Technologique

## 📚 Table des Matières

1. [Préparation de l'Environnement](#préparation-de-lenvironnement)
2. [Étape 1 : Configuration des Clés API](#étape-1--configuration-des-clés-api)
3. [Étape 2 : Agent Web Scraper](#étape-2--agent-web-scraper)
4. [Étape 3 : Agent d'Analyse de Sentiment](#étape-3--agent-danalyse-de-sentiment)
5. [Étape 4 : Orchestration avec Agent Superviseur](#étape-4--orchestration-avec-agent-superviseur)
6. [Test et Validation](#test-et-validation)

---

## Préparation de l'Environnement

### 1. Installation de l'ADK

```bash
pip install --upgrade ibm-watsonx-orchestrate
```

### 2. Vérification de l'installation

```bash
orchestrate --help
```

Vous devriez voir la liste des commandes disponibles.

### 3. Démarrage du serveur Developer Edition

```bash
# Démarrer le serveur (première fois, accepter les termes)
orchestrate server start --accept-terms-and-conditions

# Activer l'environnement local
orchestrate env activate local
```

**Note** : Le démarrage peut prendre plusieurs minutes la première fois (téléchargement des images Docker).

---

## Étape 1 : Configuration des Clés API

### Objectif
Créer un fichier JSON de configuration pour stocker les clés API de manière sécurisée.

### Actions à réaliser

#### 1.1 Obtenir une clé API NewsAPI

1. Allez sur [https://newsapi.org/](https://newsapi.org/)
2. Cliquez sur "Get API Key"
3. Créez un compte gratuit (100 requêtes/jour)
4. Copiez votre clé API

#### 1.2 Configurer le fichier JSON

Le fichier `config/api_config.json` est déjà créé. Modifiez-le :

```json
{
  "news_api": {
    "base_url": "https://newsapi.org/v2",
    "api_key": "VOTRE_CLE_API_ICI",  ← Remplacez par votre clé
    "default_query": "innovation IA 2025",
    "language": "fr",
    "sort_by": "publishedAt",
    "page_size": 10
  }
}
```

**⚠️ Important** : 
- Ne commitez JAMAIS ce fichier avec votre clé API dans un dépôt public
- Ajoutez `config/api_config.json` à votre `.gitignore`
- Pour la production, utilisez des variables d'environnement

#### 1.3 Vérification

Le tool `web_scraper.py` charge automatiquement ce fichier. Si le fichier n'existe pas, il utilisera la variable d'environnement `NEWS_API_KEY`.

**Compétences testées** :
- ✅ Lecture de documentation API
- ✅ Manipulation de fichiers de configuration standard
- ✅ Gestion sécurisée des clés API

---

## Étape 2 : Agent Web Scraper

### Objectif
Créer un tool qui interroge l'API NewsAPI et récupère des articles technologiques.

### Fichier : `tools/web_scraper.py`

### Fonctionnalités implémentées

1. **Chargement de la configuration** : Lit `config/api_config.json`
2. **Appel API REST** : Utilise `requests` pour interroger NewsAPI
3. **Extraction des données** : Parse la réponse JSON et extrait :
   - `title` : Titre de l'article
   - `url` : URL de l'article
   - `description` : Description/extrait
   - `published_at` : Date de publication
   - `source` : Source de l'article
4. **Gestion d'erreurs** : Gère les erreurs API et valide les réponses

### Structure du Tool

```python
@tool
def search_tech_news(
    query: str,
    language: Optional[str] = None,
    page_size: Optional[int] = None
) -> List[Article]:
    """
    Recherche des articles technologiques via l'API NewsAPI.
    ...
    """
```

### Test du Tool

```bash
# Importer le tool
orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt

# Vérifier qu'il est importé
orchestrate tools list
```

### Exemple d'utilisation dans l'agent

L'agent appellera automatiquement ce tool avec :
```python
search_tech_news(query="intelligence artificielle", language="fr", page_size=10)
```

**Compétences testées** :
- ✅ Compréhension du protocole API REST
- ✅ Traitement basique de données JSON
- ✅ Gestion des erreurs HTTP
- ✅ Extraction de données structurées

---

## Étape 3 : Agent d'Analyse de Sentiment

### Objectif
Créer un tool qui prépare l'analyse de sentiment et permet au LLM d'analyser les articles.

### Fichier : `tools/sentiment_analyzer.py`

### Fonctionnalités implémentées

1. **Préparation des données** : Le tool `analyze_sentiment` prépare les articles pour l'analyse
2. **Analyse par le LLM** : L'agent utilise son LLM pour analyser chaque article
3. **Synthèse globale** : Génération d'un résumé de 3-4 lignes

### Comment ça fonctionne

Le tool `analyze_sentiment` prépare les données, mais **l'analyse réelle est faite par le LLM de l'agent** via les instructions dans `veille_techno_supervisor.yaml`.

L'agent :
1. Reçoit les articles du tool `search_tech_news`
2. Analyse chaque article avec son LLM pour déterminer le sentiment
3. Compte les sentiments (Positif, Négatif, Neutre)
4. Génère une synthèse globale

### Instructions pour l'analyse (dans l'agent)

L'agent a des instructions détaillées pour :
- Analyser le sentiment de chaque article
- Expliquer le raisonnement
- Générer une synthèse de 3-4 lignes

### Test du Tool

```bash
# Importer le tool
orchestrate tools import -k python -f tools/sentiment_analyzer.py -r tools/requirements.txt
```

**Compétences testées** :
- ✅ Prompt Engineering avancé
- ✅ Application du RAG/LLM pour l'analyse de contenu
- ✅ Génération de synthèses intelligentes

---

## Étape 4 : Orchestration avec Agent Superviseur

### Objectif
Créer un agent superviseur qui orchestre le workflow complet.

### Fichier : `agents/veille_techno_supervisor.yaml`

### Workflow orchestré

```
┌─────────────────────────────────────────────────────────┐
│  Utilisateur : "Analyse l'IA générative"                │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  ÉTAPE 1 : Récupération des articles                   │
│  → Appel de search_tech_news()                         │
│  → Récupération de 5-10 articles                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  ÉTAPE 2 : Analyse de sentiment                        │
│  → Analyse LLM de chaque article                        │
│  → Classification : Positif/Négatif/Neutre              │
│  → Comptage des sentiments                             │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  ÉTAPE 3 : Synthèse globale                            │
│  → Génération d'un résumé de 3-4 lignes                │
│  → Identification des tendances                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  ÉTAPE 4 : Présentation des résultats                  │
│  → Formatage avec statistiques                         │
│  → Affichage structuré                                 │
└─────────────────────────────────────────────────────────┘
```

### Structure de l'Agent

```yaml
spec_version: v1
style: react
name: veille_techno_supervisor
llm: watsonx/meta-llama/llama-3-2-90b-vision-instruct
description: >
  Agent superviseur spécialisé dans la veille technologique...
instructions: >
  Workflow détaillé en 4 étapes...
tools:
  - search_tech_news
  - analyze_sentiment
  - format_sentiment_results
```

### Import de l'Agent

```bash
orchestrate agents import -f agents/veille_techno_supervisor.yaml

# Vérifier
orchestrate agents list
```

**Compétences testées** :
- ✅ Conception d'architecture d'agents (Superviseur/Spécialisé)
- ✅ Logique de workflow
- ✅ Orchestration de multiples tools
- ✅ Gestion de l'état et du flux de données

---

## Test et Validation

### 1. Import complet

```bash
# Utiliser le script automatique
./import-all.sh

# Ou manuellement :
pip install -r tools/requirements.txt
orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt
orchestrate tools import -k python -f tools/sentiment_analyzer.py -r tools/requirements.txt
orchestrate agents import -f agents/veille_techno_supervisor.yaml
```

### 2. Lancer l'interface de chat

```bash
orchestrate chat start
```

### 3. Tester avec des requêtes

Dans l'interface de chat, sélectionnez `veille_techno_supervisor` et testez :

**Requêtes de test** :
- "Donne-moi l'état de la veille sur l'IA générative"
- "Analyse les dernières tendances en intelligence artificielle"
- "Quel est le sentiment autour de l'innovation technologique en 2025 ?"
- "Fais une veille sur les nouvelles technologies quantiques"

### 4. Vérifier les résultats

L'agent devrait retourner :
- ✅ Un décompte des articles (ex: "12 articles trouvés")
- ✅ Une répartition des sentiments (ex: "7 positifs, 3 négatifs, 2 neutres")
- ✅ Une synthèse de 3-4 lignes
- ✅ Une présentation structurée

### 5. Dépannage

**Problème : "Clé API non configurée"**
- Vérifiez `config/api_config.json`
- Vérifiez que la clé est correcte

**Problème : "Aucun article trouvé"**
- Vérifiez votre connexion internet
- Vérifiez les limites de votre plan NewsAPI (100 req/jour gratuit)
- Essayez avec un autre sujet de recherche

**Problème : "Tool non trouvé"**
- Vérifiez que les tools sont importés : `orchestrate tools list`
- Réimportez les tools si nécessaire

---

## 📊 Critères d'Évaluation

| Critère | Poids | Points à vérifier |
|---------|-------|-------------------|
| **Configuration (Étape 1)** | 20% | ✅ Fichier JSON bien formé<br>✅ Clé API correctement stockée<br>✅ Utilisation dans le code |
| **Connexion Externe (Étape 2)** | 30% | ✅ Appel API réussi<br>✅ Récupération de données non triviales<br>✅ Gestion d'erreurs |
| **Intelligence/Analyse (Étape 3)** | 30% | ✅ Analyse de sentiment fonctionnelle<br>✅ Prompts de qualité<br>✅ Synthèse pertinente |
| **Orchestration (Étape 4)** | 20% | ✅ Workflow fluide<br>✅ Agent superviseur fonctionnel<br>✅ Présentation claire |

---

## 🎓 Conseils pour le Hackathon

1. **Testez tôt** : Vérifiez que l'API fonctionne avant de continuer
2. **Gérez les erreurs** : Ajoutez des try/except pour gérer les cas limites
3. **Documentez** : Commentez votre code, expliquez vos choix
4. **Optimisez les prompts** : Les instructions de l'agent sont cruciales pour la qualité
5. **Testez différents sujets** : Vérifiez que ça fonctionne avec plusieurs requêtes

---

## 📚 Ressources Utiles

- [Documentation ADK](https://developer.watson-orchestrate.ibm.com)
- [NewsAPI Documentation](https://newsapi.org/docs)
- [Exemples ADK](https://github.com/IBM/ibm-watsonx-orchestrate-adk/tree/main/examples)
- [Guide des Tools Python](https://developer.watson-orchestrate.ibm.com/agent_builder/tools/python_tools)

---

**Bonne chance pour votre hackathon ! 🚀**

