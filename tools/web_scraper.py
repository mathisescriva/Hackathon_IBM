"""
Tool pour interroger l'API NewsAPI et récupérer des articles sur un sujet technologique.
Étape 2 : Agent Web Scraper
"""
import json
import os
from typing import List, Optional
from pathlib import Path

import requests
from pydantic import BaseModel, Field

from ibm_watsonx_orchestrate.agent_builder.tools import tool, ToolPermission


class Article(BaseModel):
    """Modèle pour représenter un article récupéré de l'API"""
    title: str = Field(description="Le titre de l'article")
    url: str = Field(description="L'URL de l'article")
    description: str = Field(description="La description ou extrait de l'article")
    published_at: str = Field(description="La date de publication")
    source: str = Field(description="La source de l'article")


def load_api_config() -> dict:
    """
    Charge la configuration API depuis le fichier JSON.
    Étape 1 : Utilisation du fichier de configuration
    """
    # Chercher le fichier de configuration dans le répertoire parent
    config_path = Path(__file__).parent.parent / "config" / "api_config.json"
    
    if not config_path.exists():
        # Essayer aussi dans le répertoire courant
        config_path = Path("config") / "api_config.json"
    
    if config_path.exists():
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        # Configuration par défaut si le fichier n'existe pas
        return {
            "news_api": {
                "base_url": "https://newsapi.org/v2",
                "api_key": os.getenv("NEWS_API_KEY", ""),
                "default_query": "innovation IA 2025",
                "language": "fr",
                "sort_by": "publishedAt",
                "page_size": 10
            }
        }


@tool
def search_tech_news(
    query: str,
    language: Optional[str] = None,
    page_size: Optional[int] = None
) -> List[Article]:
    """
    Recherche des articles technologiques via l'API NewsAPI.
    
    Cette fonction interroge l'API NewsAPI pour récupérer des articles
    sur un sujet technologique donné, puis extrait les informations clés
    (titre, URL, description, date, source).
    
    Args:
        query: Le sujet de recherche (ex: "intelligence artificielle", "IA générative")
        language: Code langue (ex: "fr" pour français, "en" pour anglais). Par défaut utilise la config.
        page_size: Nombre d'articles à récupérer (max 100). Par défaut utilise la config.
    
    Returns:
        Une liste d'articles avec leurs informations principales (titre, URL, description, date, source)
    
    Raises:
        Exception: Si l'API retourne une erreur ou si la clé API est invalide
    """
    # Charger la configuration
    config = load_api_config()
    news_config = config.get("news_api", {})
    
    # Utiliser les valeurs par défaut de la config si non spécifiées
    api_key = news_config.get("api_key")
    base_url = news_config.get("base_url", "https://newsapi.org/v2")
    default_language = language or news_config.get("language", "fr")
    default_page_size = page_size or news_config.get("page_size", 10)
    
    if not api_key or api_key == "VOTRE_CLE_API_ICI":
        raise ValueError(
            "Clé API non configurée. Veuillez configurer votre clé API dans "
            "config/api_config.json ou définir la variable d'environnement NEWS_API_KEY"
        )
    
    # Construire l'URL de l'endpoint
    endpoint = f"{base_url}/everything"
    
    # Paramètres de la requête
    params = {
        "q": query,
        "apiKey": api_key,
        "language": default_language,
        "sortBy": news_config.get("sort_by", "publishedAt"),
        "pageSize": min(default_page_size, 100),  # Limite API
        "page": 1
    }
    
    try:
        # Faire l'appel HTTP à l'API
        response = requests.get(endpoint, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        # Vérifier le statut de la réponse
        if data.get("status") != "ok":
            raise Exception(f"Erreur API: {data.get('message', 'Erreur inconnue')}")
        
        # Extraire les articles
        articles_data = data.get("articles", [])
        
        # Transformer les données brutes en objets Article
        articles = []
        for article_data in articles_data:
            # Filtrer les articles sans contenu
            if article_data.get("title") and article_data.get("description"):
                article = Article(
                    title=article_data.get("title", ""),
                    url=article_data.get("url", ""),
                    description=article_data.get("description", ""),
                    published_at=article_data.get("publishedAt", ""),
                    source=article_data.get("source", {}).get("name", "Unknown")
                )
                articles.append(article)
        
        return articles
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Erreur lors de l'appel à l'API NewsAPI: {str(e)}")
    except KeyError as e:
        raise Exception(f"Format de réponse API inattendu: {str(e)}")
    except Exception as e:
        raise Exception(f"Erreur lors de la récupération des articles: {str(e)}")

