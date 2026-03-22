# Stack Web Python — IA5D Consulting

> Stack validée pour les projets web avec backend Python.
> Typiquement utilisée pour : APIs IA-heavy, microservices, projets data, outils internes, ou quand le client impose Python.
> Toute déviation doit être justifiée dans le PRD.

---

## Choix du framework selon le contexte

| Framework | Version | Cas d'usage | Quand l'utiliser |
|-----------|---------|-------------|-----------------|
| **FastAPI** | Latest stable | APIs haute performance, ML/AI serving, microservices | Performance critique, async natif, apps modernes |
| **Django** | Latest stable | Applications enterprise, CMS, SaaS avec back-office | Besoin de batteries included (admin, auth, ORM) |
| **Flask** | Latest stable | Prototypes rapides, MVPs, outils internes, dashboards data | Contrôle total, simplicité, microservices légers |

**Principe IA5D :**
- FastAPI → quand performance + moderne + async sont critiques
- Django → quand tu veux tout out-of-the-box (admin, auth, ORM)
- Flask → quand tu veux contrôle total et simplicité

---

## Stack FastAPI (référence IA5D pour projets IA)

### Backend API

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **FastAPI** | Latest stable | Framework API REST async | Framework Python à la croissance la plus rapide en 2025 — 45K req/s |
| **Pydantic** | Latest stable | Validation des données | Obligatoire — modèles d'entrée/sortie, type hints complets |
| **Uvicorn** | Latest stable | Serveur ASGI ultra-rapide | 45K req/s, HTTP/2, WebSockets, hot reload dev |
| **Gunicorn** | Latest stable | Process manager production | Uvicorn workers — Nginx → Gunicorn → FastAPI |
| **Python** | Latest stable+ | Langage | Type hints obligatoires partout |

### ORM & Base de données

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **SQLAlchemy** | Latest stable | ORM async | Standard industrie, support async (asyncpg), migrations Alembic |
| **Alembic** | Latest stable | Migrations | Versionning du schéma BDD |
| **PostgreSQL** | 17+ | Base de données principale | Standard gold — 95% des projets |
| **Redis (Upstash)** | Latest | Cache + Queue | Rate limiting, sessions, jobs background |

**Pour Django :** Django ORM intégré (migrations auto, admin panel, zero config)

**Pour FastAPI async :** Tortoise ORM Latest stable comme alternative (syntaxe Django-like, async natif)

### Authentification

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **FastAPI-Users** | Latest | Auth complète | JWT + OAuth2 intégré |
| **python-jose** | Latest stable | JWT | Génération et validation tokens |
| **passlib + bcrypt** | Latest stable | Hashing passwords | Standard sécurité |
| **Auth0** | SDK Latest | Auth as a Service | Si MFA, social login, RGPD requis — ne pas réinventer |

### Jobs asynchrones & Scheduling

| Outil | Version | Rôle | Quand l'utiliser |
|-------|---------|------|-----------------|
| **Celery** | Latest stable | Queue de tâches async | Emails, reports, data processing, jobs longs |
| **APScheduler** | Latest | Cron jobs | Tâches planifiées légères |
| **FastAPI BackgroundTasks** | Native | Tâches légères | Tâches courtes post-requête |

### Emails

| Outil | Version | Rôle |
|-------|---------|------|
| **Resend Python SDK** | Latest | Envoi emails transactionnels |
| **Jinja2** | Latest | Templates HTML emails |

### Dev & Qualité

| Outil | Version | Rôle |
|-------|---------|------|
| **Poetry** | Latest | Gestion dépendances moderne — remplace pip + virtualenv |
| **Black** | Latest stable | Code formatter — style cohérent automatique |
| **Ruff** | Latest stable | Linter ultra-rapide — remplace Flake8 + isort + pylint (100x plus rapide) |
| **MyPy** | Latest stable | Type checker — catch erreurs avant runtime |
| **pytest** | Latest stable | Tests unitaires et intégration |
| **pytest-asyncio** | Latest stable | Tests async (FastAPI) |
| **Pre-commit** | Latest | Git hooks — auto-format/lint avant commit |

### Monitoring & Logs

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Sentry** | SDK Latest | Error tracking temps réel | Crash capture, stack traces, alertes 30 secondes — free 5K events/mois |
| **loguru** | Latest stable | Logging structuré | Meilleur que le logging Python standard |
| **Prometheus + Grafana** | Latest | Métriques open source | Self-hosted, dashboards, alerting |

### Utilitaires

| Outil | Version | Rôle |
|-------|---------|------|
| **httpx** | Latest stable | Client HTTP async (appels APIs externes) |
| **python-dotenv** | Latest stable | Variables d'environnement |

---

## CMS & Contenu Éditorial

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Sanity** | Latest stable | Headless CMS | API-first, GROQ queries, Studio visuel, temps réel, free tier 100K documents |
| **sanity Python client** | Latest stable | Client Python | Fetch GROQ depuis FastAPI/Django/Flask |
| **Sanity Studio** | Standalone ou Next.js | Interface d'édition | Déployé séparément ou embarqué dans le frontend Next.js |

**Quand utiliser Sanity avec un backend Python :**
- Le projet a un frontend Next.js (Option A recommandée) et du contenu éditorial → Sanity s'intègre côté Next.js avec `next-sanity`, le backend Python gère la logique métier et les données applicatives
- Le projet Django/Flask a besoin de contenu éditorial sans construire un admin CRUD custom → Sanity via son API REST ou le client Python
- Besoin d'un back-office visuel pour des non-développeurs (événements, articles, partenaires, pages marketing)

**Architecture type Python + Sanity :**
```
SQLAlchemy/Django ORM  → Données applicatives (users, transactions, scoring, relations)
Sanity                 → Contenu éditorial (events, articles, pages, partenaires)
Next.js (frontend)     → Consomme Sanity via GROQ + Backend Python via API REST
```

**Pattern d'intégration Python (FastAPI) :**
```python
# app/services/sanity_service.py
import httpx
from app.config import settings

SANITY_API = f"https://{settings.SANITY_PROJECT_ID}.api.sanity.io/v2024-01-01/data/query/{settings.SANITY_DATASET}"

async def fetch_sanity(query: str, params: dict = {}):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            SANITY_API,
            params={"query": query, **params},
            headers={"Authorization": f"Bearer {settings.SANITY_API_TOKEN}"}
        )
        return response.json()["result"]
```

**Recommandation IA5D :** Pour les projets Python avec frontend Next.js (architecture séparée), le contenu Sanity est consommé directement par Next.js via `next-sanity` et GROQ — pas besoin de transiter par le backend Python. Le backend Python se concentre sur la logique métier, l'IA et les données applicatives.

**À éviter :** Django CMS (monolithique, peu flexible), Wagtail (overhead si le contenu est simple), admin CRUD custom côté Python (temps de dev x3)

---

## Frontend associé

| Option | Stack | Cas d'usage |
|--------|-------|-------------|
| **Option A (recommandée)** | Next.js 15 (JS) + FastAPI (Python) | Architecture séparée — projets clients |
| **Option B** | Streamlit | Dashboards internes, outils data rapides |
| **Option C** | Django + HTMX | Apps légères sans JS framework — trend 2025 |
| **Option D** | React + DRF | Django avec API REST |

---

## Infrastructure

| Couche | Outil | Coût/mois | Note |
|--------|-------|-----------|------|
| **Hosting API** | Railway ou Render | ~$5-20 | Déploiement simple Python, GitHub integration |
| **Hosting Frontend** | Vercel | ~$20 | Si Next.js en frontend |
| **Base de données** | Neon ou Supabase | ~$19 | PostgreSQL serverless |
| **Cache / Queue** | Upstash Redis | ~$0-10 | Serverless, cohérent avec Railway |
| **Stockage fichiers** | AWS S3 / Cloudflare R2 | Variable | Via boto3 compatible S3 |
| **CMS éditorial** | Sanity | ~$0 | Free tier 100K documents, 500K API requests/mois |
| **Monitoring** | Sentry | ~$0 | Free tier suffisant en MVP |
| **Containers** | Docker + Docker Compose | Gratuit | Dev local (app + DB + Redis + Nginx) |

**Architecture production standard :**
```
Internet → Nginx (80/443) → Uvicorn/Gunicorn (8000) → FastAPI/Django
```

---

## Stacks recommandées par use case

| Use case | Stack recommandée |
|----------|------------------|
| **API IA/ML (référence IA5D)** | FastAPI Latest stable + SQLAlchemy Latest stable + PostgreSQL + Redis + Railway |
| **SaaS enterprise** | Django Latest stable + DRF + Django ORM + PostgreSQL + Redis + Celery + AWS |
| **MVP rapide** | FastAPI + SQLAlchemy + PostgreSQL + Render |
| **Dashboard data interne** | Flask Latest stable + Plotly/Streamlit + PostgreSQL |
| **Microservices** | FastAPI (services) + Flask (outils) + PostgreSQL partagé + Docker + Kubernetes |

---

## Principes d'architecture validés

| Principe | Règle |
|----------|-------|
| **Type hints partout** | Toutes les fonctions typées, Pydantic sur tous les schémas d'entrée/sortie |
| **Async par défaut** | `async def` pour toutes les routes FastAPI et appels BDD |
| **Séparation des couches** | `routes/` → `services/` → `repositories/` — jamais de logique BDD dans les routes |
| **Pydantic pour la validation** | Jamais de validation manuelle |
| **Tests obligatoires** | Tout service critique a son test pytest avant livraison |
| **Docker toujours** | Dev = Staging = Production |
| **Monitoring toujours** | Sentry minimum en production |
| **Sanity pour l'éditorial** | Contenu éditorial → Sanity CMS. Données applicatives → SQLAlchemy/Django ORM. Séparation stricte |

**Anti-patterns à éviter :**
- Django pour simple API (utiliser FastAPI)
- Flask pour app complexe (utiliser Django)
- SQLite en production
- uWSGI (deprecated en 2025, migrer vers Gunicorn/Uvicorn)

---

## Structure type d'un projet FastAPI IA5D

```
.
├── app/
│   ├── main.py              ← Entry point FastAPI
│   ├── config.py            ← Settings Pydantic BaseSettings
│   ├── database.py          ← Engine SQLAlchemy + session
│   ├── models/              ← Modèles SQLAlchemy (tables)
│   ├── schemas/             ← Schémas Pydantic (entrée/sortie API)
│   ├── routes/              ← Endpoints FastAPI (thin layer)
│   ├── services/            ← Logique métier
│   ├── repositories/        ← Accès BDD (queries SQLAlchemy)
│   └── utils/               ← Helpers, email, auth
├── alembic/
│   └── versions/            ← Migrations
├── tests/
│   ├── conftest.py
│   └── test_*.py
├── .env
├── requirements.txt
└── Dockerfile
```

---

## Variables d'environnement standard

```bash
DATABASE_URL=postgresql+asyncpg://...
SECRET_KEY=...
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REDIS_URL=redis://...
RESEND_API_KEY=re-...
APP_ENV=production
APP_URL=https://...
SENTRY_DSN=...
SANITY_PROJECT_ID=...
SANITY_DATASET=production
SANITY_API_TOKEN=...
```
