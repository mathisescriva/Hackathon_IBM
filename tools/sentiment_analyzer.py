"""
Tool pour analyser le sentiment des articles et générer une synthèse.
Étape 3 : Agent d'Analyse de Sentiment et de Synthèse
"""
from typing import List, Dict
from enum import Enum

from pydantic import BaseModel, Field

from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission


class Sentiment(str, Enum):
    """Types de sentiment possibles"""
    POSITIF = "Positif"
    NEGATIF = "Négatif"
    NEUTRE = "Neutre"


class ArticleSentiment(BaseModel):
    """Résultat de l'analyse de sentiment pour un article"""
    title: str = Field(description="Le titre de l'article analysé")
    sentiment: Sentiment = Field(description="Le sentiment détecté (Positif, Négatif, Neutre)")
    confidence: str = Field(description="Niveau de confiance de l'analyse (Élevé, Moyen, Faible)")
    reasoning: str = Field(description="Raisonnement expliquant pourquoi ce sentiment a été détecté")


class SentimentSummary(BaseModel):
    """Résumé global de l'analyse de sentiment"""
    total_articles: int = Field(description="Nombre total d'articles analysés")
    positive_count: int = Field(description="Nombre d'articles positifs")
    negative_count: int = Field(description="Nombre d'articles négatifs")
    neutral_count: int = Field(description="Nombre d'articles neutres")
    overall_sentiment: str = Field(description="Sentiment global dominant")
    synthesis: str = Field(description="Synthèse de 3-4 lignes des tendances et du sentiment général")


@tool
def analyze_sentiment(
    articles: List[Dict[str, str]]
) -> Dict[str, any]:
    """
    Analyse le sentiment d'une liste d'articles et génère une synthèse.
    
    Cette fonction prend une liste d'articles (avec titre et description)
    et utilise un LLM pour analyser le sentiment de chacun, puis génère
    une synthèse globale des tendances.
    
    Args:
        articles: Liste de dictionnaires contenant les articles à analyser.
                 Chaque dictionnaire doit contenir au minimum:
                 - "title": Le titre de l'article
                 - "description": La description/extrait de l'article
                 Optionnellement:
                 - "url": L'URL de l'article
                 - "source": La source de l'article
                 - "published_at": La date de publication
    
    Returns:
        Un dictionnaire contenant:
        - "article_sentiments": Liste des analyses de sentiment par article
        - "summary": Résumé global avec statistiques et synthèse
    """
    if not articles:
        return {
            "article_sentiments": [],
            "summary": {
                "total_articles": 0,
                "positive_count": 0,
                "negative_count": 0,
                "neutral_count": 0,
                "overall_sentiment": "Aucun article à analyser",
                "synthesis": "Aucun article n'a été fourni pour l'analyse."
            }
        }
    
    # Préparer le texte pour l'analyse LLM
    articles_text = []
    for article in articles:
        title = article.get("title", "")
        description = article.get("description", "")
        articles_text.append(f"Titre: {title}\nDescription: {description}")
    
    # Note: Dans un vrai environnement, cette fonction serait appelée par un LLM
    # via l'agent. Ici, nous préparons la structure de données.
    # L'analyse réelle sera faite par le LLM de l'agent via les instructions.
    
    # Pour l'instant, retourner une structure qui sera complétée par le LLM
    return {
        "articles_to_analyze": articles_text,
        "instruction": """
        Analysez chaque article et déterminez son sentiment (Positif, Négatif, Neutre).
        Pour chaque article, fournissez:
        1. Le sentiment détecté
        2. Le niveau de confiance (Élevé, Moyen, Faible)
        3. Un raisonnement expliquant pourquoi ce sentiment a été détecté
        
        Ensuite, générez une synthèse globale de 3-4 lignes qui résume:
        - Les tendances principales observées
        - Le sentiment général dominant
        - Les points clés à retenir
        """
    }


@tool
def format_sentiment_results(
    article_sentiments: List[Dict[str, str]],
    summary: Dict[str, any]
) -> str:
    """
    Formate les résultats de l'analyse de sentiment pour la présentation.
    
    Args:
        article_sentiments: Liste des analyses de sentiment par article
        summary: Résumé global avec statistiques
    
    Returns:
        Une chaîne formatée présentant les résultats de manière lisible
    """
    total = summary.get("total_articles", 0)
    positive = summary.get("positive_count", 0)
    negative = summary.get("negative_count", 0)
    neutral = summary.get("neutral_count", 0)
    overall = summary.get("overall_sentiment", "Non déterminé")
    synthesis = summary.get("synthesis", "")
    
    result = f"""
📊 RÉSULTATS DE L'ANALYSE DE SENTIMENT

📈 Statistiques:
   • Total d'articles analysés: {total}
   • Articles positifs: {positive}
   • Articles négatifs: {negative}
   • Articles neutres: {neutral}
   • Sentiment global dominant: {overall}

📝 Synthèse:
{synthesis}

📋 Détail par article:
"""
    
    for i, article_sentiment in enumerate(article_sentiments, 1):
        title = article_sentiment.get("title", "Sans titre")
        sentiment = article_sentiment.get("sentiment", "Non déterminé")
        reasoning = article_sentiment.get("reasoning", "")
        
        result += f"""
   {i}. {title}
      Sentiment: {sentiment}
      Raisonnement: {reasoning}
"""
    
    return result

