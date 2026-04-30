import re

def analyze_script(script: str, language: str = "fr"):
    """
    MVP gratuit : pas d'API IA payante.
    On découpe le script en scènes simples.
    Plus tard, tu pourras remplacer cette logique par OpenAI/Claude.
    """
    cleaned = re.sub(r"\s+", " ", script).strip()
    sentences = re.split(r"(?<=[.!?])\s+", cleaned)
    sentences = [s for s in sentences if len(s) > 5]

    if not sentences:
        sentences = [cleaned]

    max_scenes = 4
    selected = sentences[:max_scenes]

    keyword_map = [
        ("business", ["entreprise", "business", "client", "vente", "service"]),
        ("technology", ["ia", "ai", "technologie", "application", "digital", "outil"]),
        ("city", ["ville", "alger", "urbain", "rue"]),
        ("office", ["bureau", "travail", "équipe", "collaborateur"]),
        ("phone", ["téléphone", "smartphone", "mobile", "appel"]),
        ("nature", ["nature", "calme", "bien-être"]),
    ]

    scenes = []
    for i, sentence in enumerate(selected, start=1):
        low = sentence.lower()
        keyword = "business"
        for k, words in keyword_map:
            if any(w in low for w in words):
                keyword = k
                break
        scenes.append({
            "name": f"Scène {i}",
            "description": sentence[:180],
            "keyword": keyword
        })

    return {
        "tone": "Professionnel",
        "score": "MVP gratuit",
        "keywords": list({s["keyword"] for s in scenes}),
        "scenes": scenes
    }
