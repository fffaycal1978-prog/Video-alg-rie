# VideoForge — MVP gratuit

## Ce que fait ce MVP
- Reçoit un script
- Découpe le script en scènes simples
- Génère une voix avec Edge TTS
- Télécharge quelques vidéos libres depuis Pexels CDN
- Assemble une vraie vidéo MP4 avec FFmpeg
- Retourne un lien de téléchargement

## Important
GitHub Pages ne peut héberger que le frontend statique.
Le backend Python doit être hébergé ailleurs : Render, Railway, VPS, PC local, etc.

## Lancer en local

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Puis ouvrir :
```text
http://127.0.0.1:8000/docs
```

## Déploiement Render

1. Créer un compte Render
2. New > Web Service
3. Connecter le dépôt GitHub
4. Choisir Docker
5. Root directory : backend
6. Deploy

Une fois déployé, tu obtiens une URL comme :
```text
https://videoforge-api.onrender.com
```

Colle cette URL dans :
```text
frontend/config.js
```

## Frontend GitHub Pages

1. Créer un repo GitHub
2. Mettre le contenu du dossier frontend à la racine du repo OU dans /docs
3. Settings > Pages
4. Branch main
5. Folder root ou /docs
6. Save
