#!/bin/bash

# Script d'import automatique pour le projet de veille technologique
# Ce script importe tous les tools et agents nécessaires

echo "🚀 Import du projet de Veille Technologique et Analyse de Sentiment"
echo "================================================================"
echo ""

# Vérifier que l'environnement est activé
echo "📋 Vérification de l'environnement..."
orchestrate env list
echo ""

# Installer les dépendances
echo "📦 Installation des dépendances Python..."
if [ -f "tools/requirements.txt" ]; then
    pip install -r tools/requirements.txt
    echo "✅ Dépendances installées"
else
    echo "⚠️  Fichier requirements.txt non trouvé"
fi
echo ""

# Importer les tools
echo "🔧 Import des tools..."
echo ""

echo "  → Import de web_scraper.py..."
if [ -f "tools/web_scraper.py" ]; then
    orchestrate tools import -k python -f tools/web_scraper.py -r tools/requirements.txt
    echo "  ✅ web_scraper importé"
else
    echo "  ❌ Fichier tools/web_scraper.py non trouvé"
fi

echo "  → Import de sentiment_analyzer.py..."
if [ -f "tools/sentiment_analyzer.py" ]; then
    orchestrate tools import -k python -f tools/sentiment_analyzer.py -r tools/requirements.txt
    echo "  ✅ sentiment_analyzer importé"
else
    echo "  ❌ Fichier tools/sentiment_analyzer.py non trouvé"
fi

echo ""

# Importer l'agent superviseur
echo "🤖 Import de l'agent superviseur..."
if [ -f "agents/veille_techno_supervisor.yaml" ]; then
    orchestrate agents import -f agents/veille_techno_supervisor.yaml
    echo "✅ Agent superviseur importé"
else
    echo "❌ Fichier agents/veille_techno_supervisor.yaml non trouvé"
fi

echo ""
echo "================================================================"
echo "✅ Import terminé !"
echo ""
echo "📝 Prochaines étapes :"
echo "   1. Vérifiez que votre clé API est configurée dans config/api_config.json"
echo "   2. Lancez l'interface de chat : orchestrate chat start"
echo "   3. Sélectionnez l'agent 'veille_techno_supervisor'"
echo "   4. Testez avec : 'Donne-moi l'état de la veille sur l'IA générative'"
echo ""

