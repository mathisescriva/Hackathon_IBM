# 🚀 Marche à Suivre - Agent de Veille Technologique

## ⚡ Démarrage Rapide (5 minutes)

### 1. Installation
```bash
pip install --upgrade ibm-watsonx-orchestrate
```

### 2. Configuration API
1. Créez un compte sur [NewsAPI.org](https://newsapi.org/) (gratuit)
2. Obtenez votre clé API
3. Modifiez `config/api_config.json` et remplacez `VOTRE_CLE_API_ICI` par votre clé

### 3. Démarrage du serveur
```bash
orchestrate server start --accept-terms-and-conditions
orchestrate env activate local
```

### 4. Import du projet
```bash
./import-all.sh
```

### 5. Lancer le chat
```bash
orchestrate chat start
```

### 6. Tester
Dans le chat, sélectionnez `veille_techno_supervisor` et demandez :
> "Donne-moi l'état de la veille sur l'IA générative"

---

## 📋 Checklist Complète

### ✅ Étape 1 : Configuration (20%)
- [ ] Compte NewsAPI créé
- [ ] Clé API obtenue
- [ ] Fichier `config/api_config.json` configuré
- [ ] Clé API testée (vérifier qu'elle fonctionne)

### ✅ Étape 2 : Web Scraper (30%)
- [ ] Tool `web_scraper.py` créé
- [ ] Tool importé : `orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt`
- [ ] Test : L'agent peut récupérer des articles
- [ ] Gestion d'erreurs implémentée

### ✅ Étape 3 : Analyse de Sentiment (30%)
- [ ] Tool `sentiment_analyzer.py` créé
- [ ] Tool importé : `orchestrate tools import -k python -f tools/sentiment_analyzer.py -r tools/requirements.txt`
- [ ] Instructions de l'agent configurées pour l'analyse
- [ ] Test : L'agent analyse correctement le sentiment
- [ ] Synthèse de 3-4 lignes générée

### ✅ Étape 4 : Orchestration (20%)
- [ ] Agent `veille_techno_supervisor.yaml` créé
- [ ] Agent importé : `orchestrate agents import -f agents/veille_techno_supervisor.yaml`
- [ ] Workflow complet fonctionnel
- [ ] Présentation des résultats structurée
- [ ] Test avec plusieurs requêtes différentes

---

## 🎯 Structure du Projet

```
Hackathon_IBM/
├── README_HACKATHON.md          # Guide principal
├── GUIDE_ETAPES.md              # Guide détaillé étape par étape
├── MARCHE_A_SUIVRE.md           # Ce fichier (résumé rapide)
├── config/
│   └── api_config.json          # ⚠️ À configurer avec votre clé API
├── tools/
│   ├── web_scraper.py           # Tool Étape 2
│   ├── sentiment_analyzer.py    # Tool Étape 3
│   └── requirements.txt        # Dépendances
├── agents/
│   └── veille_techno_supervisor.yaml  # Agent Étape 4
└── import-all.sh                # Script d'import automatique
```

---

## 🔧 Commandes Essentielles

### Vérifier l'installation
```bash
orchestrate --help
orchestrate env list
```

### Gérer les tools
```bash
# Lister les tools
orchestrate tools list

# Importer un tool
orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt

# Supprimer un tool
orchestrate tools remove <tool_name>
```

### Gérer les agents
```bash
# Lister les agents
orchestrate agents list

# Importer un agent
orchestrate agents import -f agents/veille_techno_supervisor.yaml

# Supprimer un agent
orchestrate agents remove <agent_name>
```

### Gérer le serveur
```bash
# Démarrer
orchestrate server start --accept-terms-and-conditions

# Arrêter
orchestrate server stop

# Réinitialiser (⚠️ supprime toutes les données)
orchestrate server reset
```

---

## 🐛 Dépannage Rapide

### Problème : "Clé API non configurée"
```bash
# Vérifier le fichier
cat config/api_config.json

# Vérifier la variable d'environnement
echo $NEWS_API_KEY
```

### Problème : "Tool non trouvé"
```bash
# Réimporter le tool
orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt

# Vérifier la liste
orchestrate tools list
```

### Problème : "Aucun article trouvé"
- Vérifiez votre connexion internet
- Vérifiez les limites NewsAPI (100 req/jour gratuit)
- Essayez un autre sujet de recherche
- Vérifiez les logs : `docker logs <container_id>`

### Problème : Le serveur ne démarre pas
```bash
# Vérifier Docker
docker ps

# Vérifier les ressources
# Besoin : 16GB RAM, 8 cores, 25GB disque

# Redémarrer
orchestrate server stop
orchestrate server start --accept-terms-and-conditions
```

---

## 📊 Critères d'Évaluation

| Étape | Poids | Ce qui est évalué |
|-------|-------|-------------------|
| **1. Configuration** | 20% | Fichier JSON bien formé, clé API utilisée |
| **2. Web Scraper** | 30% | Appel API réussi, données récupérées |
| **3. Analyse** | 30% | Sentiment analysé, synthèse pertinente |
| **4. Orchestration** | 20% | Workflow fluide, présentation claire |

---

## 💡 Conseils Pro

1. **Testez tôt et souvent** : Vérifiez chaque étape avant de passer à la suivante
2. **Gérez les erreurs** : Ajoutez des try/except partout
3. **Optimisez les prompts** : Les instructions de l'agent sont cruciales
4. **Documentez** : Commentez votre code et expliquez vos choix
5. **Testez différents cas** : Plusieurs sujets, plusieurs langues, etc.

---

## 📚 Documentation

- **Guide complet** : `GUIDE_ETAPES.md`
- **README principal** : `README_HACKATHON.md`
- **Documentation ADK** : https://developer.watson-orchestrate.ibm.com
- **NewsAPI Docs** : https://newsapi.org/docs

---

## 🎓 Exemples de Requêtes de Test

1. "Donne-moi l'état de la veille sur l'IA générative"
2. "Analyse les dernières tendances en intelligence artificielle"
3. "Quel est le sentiment autour de l'innovation technologique en 2025 ?"
4. "Fais une veille sur les nouvelles technologies quantiques"
5. "Analyse le sentiment autour de ChatGPT et des LLMs"

---

**Bonne chance ! 🚀**

Pour plus de détails, consultez `GUIDE_ETAPES.md`

