# Frameworks & Technologies IA — IA5D Consulting

> Référence complète de l'écosystème IA agentic utilisé dans les projets IA5D.
> Couvre : infrastructure core, agents, RAG, web automation, full-stack IA, déploiement, self-hosting.
> À utiliser lors de la rédaction des sections "Stack Technique" et "Architecture" dans les PRD.

---

## 1. Infrastructure Core IA

### Base de données

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **PostgreSQL via Neon** | ✅ | Base de données principale | Scalabilité, branching Git, serverless |
| **PostgreSQL via Supabase** | ✅ | Base de données + auth intégrée | Plus ancien, self-hostable, RLS natif |
| **MongoDB** | ✅ | NoSQL documents | Éviter pour SaaS — schéma trop flexible |
| **Firestore (Google)** | ❌ | NoSQL cloud Google | LLMs maîtrisent moins bien que SQL |

**Règle IA5D :** PostgreSQL est le standard — SQL > NoSQL pour les agents IA (LLMs comprennent mieux SQL).

### Cache

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Redis** | ✅ | Cache in-memory ultra-rapide | Référence IA5D — sessions, rate limiting, queues |
| **Valkey** | ✅ | Alternative Redis self-hosted | Compatible Redis, inclus dans le Local AI Package |

### Coding Assistant IA

| Outil | Rôle | Note |
|-------|------|------|
| **Claude Code** | Coding assistant principal | Référence IA5D — slash commands, sub-agents, Skills |
| **Cursor** | Alternative | Cursor 2.0 très compétitif |
| **Codex (OpenAI)** | Alternative | En progression rapide |

### Prototypage No-Code

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **n8n** | ✅ | Prototypage agents + workflows | Référence IA5D — self-hostable, très IA-focused |
| **Langflow** | ✅ | Alternative n8n | Plus orienté LLM |
| **Flowise** | ✅ | Alternative n8n | Plus léger, inclus Local AI Package |

---

## 2. Frameworks Agents IA

### Framework Agent (single agent)

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Pydantic AI** | ✅ | Framework agent Python principal | Référence IA5D — flexibilité + contrôle, support MCP/A2A/AGUI |
| **LlamaIndex** | ✅ | Alternative orientée RAG | Framework complet pour agents documentaires |
| **CrewAI** | ✅ | Alternative multi-agent | Moins mature que LangGraph pour workflows complexes |
| **Raw LLM calls** | ✅ | Pas de framework | Valide pour pipelines simples déterministes |

### Framework Multi-Agent

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **LangGraph** | ✅ | Orchestration multi-agent | Référence IA5D — state management, HITL, routing, graph persistence |
| **Pydantic AI Graphs** | ✅ | Alternative dans Pydantic AI | Même framework, moins mature que LangGraph |
| **CrewAI** | ✅ | Alternative | Plus simple mais moins flexible |

### Autorisation & Sécurité des Outils

| Outil | Rôle | Note |
|-------|------|------|
| **Arcade** | Autorisation d'outils pour agents | Référence IA5D — OAuth flows pour Gmail, Slack, Reddit via agents. MCP Server SDK intégré. Aucune alternative comparable. |

### Observabilité des Agents

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Langfuse** | ✅ | Monitoring complet agents | Référence IA5D — token usage, coût, latence, tool calls, intégration LangGraph. Self-hostable. |
| **Langsmith** | ❌ | Alternative Langfuse | Populaire mais pas 100% OSS/self-hostable |
| **Helicone** | ❌ | Alternative légère | Moins feature-rich |

---

## 3. RAG — Retrieval Augmented Generation

### Extraction de Fichiers & Documents

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Dockling** | ✅ | Extraction documents complexes (PDF, Excel, diagrams) | Référence IA5D — supporte modèles self-hosted, hybrid chunking |
| **LlamaIndex (extractors)** | ✅ | Alternative | Riche mais plus lourd |
| **Unstructured** | ✅ | Alternative | Moins facile à self-hoster |

### Extraction Web

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Crawl4AI** | ✅ | Web crawling rapide | Référence IA5D — nettoyage automatique, intégrations LLM, fast |
| **Firecrawl** | ❌ | Alternative cloud | Agent FIRE-1, idéal pour pipelines SaaS |
| **Playwright** | ✅ | Alternative JS headless | Sites dynamiques complexes |

**Règle IA5D :** Fichiers → Dockling. Sites web → Crawl4AI.

### Base Vectorielle

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **PostgreSQL + pgvector** | ✅ | Vecteurs dans PostgreSQL existant | Référence IA5D — évite un service externe, scalable, intègre avec Mem0 |
| **Qdrant** | ✅ | Base vectorielle dédiée self-hosted | Plus rapide que pgvector pour gros volumes |
| **Pinecone** | ❌ | Base vectorielle cloud | Simple mais non OSS |

### Mémoire Long-Terme

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Mem0** | ✅ | Long-term memory pour agents | Référence IA5D — s'intègre avec n'importe quel agent, compatible pgvector |
| **Zep** | ❌ | Alternative Mem0 | Pas open-source |

### Knowledge Graph

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Neo4j** | ⚠️ | Graph database (moteur) | Référence IA5D — UI belle, haute vitesse, supporté par la plupart des librairies. Licensing commercial à vérifier. |
| **Memgraph** | ✅ | Alternative Neo4j OSS | Open-source, compatible Cypher |
| **FalkorDB** | ✅ | Alternative performante | Plus récent |
| **Graphiti** | ✅ | Librairie knowledge graph | Référence IA5D — extraction entités/relations via LLM, s'appuie sur Neo4j |
| **LightRAG** | ✅ | Alternative | Combine vector DB + knowledge graph |

### Évaluation RAG

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Ragas** | ✅ | Évaluation pipelines RAG | Référence IA5D — métriques faithfulness, relevance, génération automatique datasets |
| **Langfuse** | ✅ | Évaluation agents + tool calls | Complémentaire à Ragas |
| **UpTrain** | ✅ | Alternative Ragas | |

### Web Search (RAG externe)

| Outil | Rôle | Note |
|-------|------|------|
| **Brave Search API** | Recherche web pour agents | Référence IA5D — privacy-focused, index indépendant (pas Google proxy), rapide |
| **Perplexity API** | Alternative | Plus détaillé mais plus lent — mieux pour recherches profondes |
| **Tavily** | Alternative optimisée LLM | Très bon pour agents RAG |
| **Serper** | Alternative Google proxy | Plus courant mais dépendant de Google |

---

## 4. Web Automation Agents

### Contrôle Navigateur IA (Browser Control)

| Outil | Rôle | Note |
|-------|------|------|
| **Browserbase** | Browser control managé IA | Référence IA5D — sessions enregistrées, anti-bot detection, Stagehand MCP server, Director pour tâches naturelles. Construit sur Playwright. |
| **Stagehand** | Couche IA sur Playwright | Inclus dans Browserbase |
| **Puppeteer** | Alternative browser automation | Moins feature-rich que Playwright |
| **Selenium** | Alternative legacy | Standard historique, remplacé par Playwright |

### Automatisation Navigateur Déterministe

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Playwright** | ✅ | Automatisation navigateur | Référence IA5D — multi-browser, MCP server pour coding assistants, tests UI |
| **Puppeteer** | ✅ | Alternative | Moins de fonctionnalités multi-browser |
| **Selenium** | ✅ | Alternative legacy | Remplacé par Playwright |

### Web Crawling pour Agents (live)

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Crawl4AI** | ✅ | Extraction web live pour agents | Référence IA5D — outil à donner aux agents pour extraire du texte d'URLs en temps réel |
| **Firecrawl** | ❌ | Alternative cloud | Agent FIRE-1 autonome, SDK JS |

### Scraping Social Media

| Outil | Rôle | Note |
|-------|------|------|
| **Apify** | Scraping LinkedIn, X, Instagram, Amazon | Référence IA5D — marketplace d'acteurs, YouTube transcripts |
| **Bright Data** | Alternative enterprise | Plus cher, très fiable |

---

## 5. Full Stack IA

### API Framework Python

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **FastAPI** | ✅ | API REST async Python | Référence IA5D — le plus feature-rich, doc auto-générée |
| **Flask** | ✅ | Alternative légère | Pour outils internes simples |
| **Express (Node.js)** | ✅ | Alternative TypeScript | Si agents et backend en TS |

### Frontend

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **React + Vite** | ✅ | SPA légère et rapide | Référence IA5D — simple, IA coding assistants le maîtrisent parfaitement |
| **Next.js** | ✅ | Framework full-stack | Pour les projets SaaS complets (voir stack JS/TS) |
| **Vue** | ✅ | Alternative React | Moins maîtrisé par les LLMs |

### Component & Styling

| Outil | Rôle | Note |
|-------|------|------|
| **Shadcn UI** | Composants UI | Référence IA5D |
| **Tailwind CSS** | Styling | Référence IA5D |

### Agentic Frontend Builder

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Lovable** | ❌ | Builder UI agentic | Référence IA5D — très beau UI, agent mode, intégrations Supabase/Stripe/Auth |
| **Bolt.new** | ❌ | Alternative | Populaire |
| **Bolt.diy** | ✅ | Alternative open-source | Version DIY de Bolt |

### UI Prototypage IA (simple)

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Streamlit** | ✅ | UI Python simple pour prototypes | Référence IA5D — UI directement en Python, parfait pour prototyper avant React |

### Authentification Simple

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Supabase Auth** | ✅ | Auth simple + RLS PostgreSQL | Référence IA5D pour projets simples |
| **Better Auth** | ✅ | Alternative TypeScript | Référence stack JS/TS |
| **Neon Auth** | ✅ | Auth dans l'écosystème Neon | |

### Authentification Enterprise

| Outil | Rôle | Note |
|-------|------|------|
| **Auth0** | Enterprise SSO, MFA, SAML | Référence IA5D enterprise — Universal Login, Active Directory |
| **Clerk** | Alternative Auth0 | Très bonne DX |
| **Okta** | Alternative enterprise | Plus corporate |

### Analytics & Monitoring App

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Sentry** | ✅ | Error tracking + analytics | Référence IA5D — real-time, native AI features, 100+ intégrations |
| **PostHog** | ✅ | Product analytics | Référence IA5D web (Feature Flags, Session Replay, A/B testing) |
| **Google Analytics** | ❌ | Alternative | Standard mais moins feature-rich pour produits |

### Paiements

| Outil | Rôle | Note |
|-------|------|------|
| **Stripe** | Paiements en ligne | Référence IA5D — meilleure DX, documentation excellente |
| **Lemon Squeezy** | Alternative | Populaire pour indie makers |
| **Paddle** | Alternative | Mieux pour international |

---

## 6. Déploiement & Infrastructure IA

### Plateforme de Déploiement (PaaS)

| Outil | Rôle | Note |
|-------|------|------|
| **Render** | Déploiement PaaS simplifié | Référence IA5D — infrastructure-as-code YAML, git-based, free frontends, CDN, background workers, cron jobs |
| **Fly.io** | Alternative | Plus flexible |
| **Netlify** | Alternative frontend | Surtout pour frontends statiques |
| **GCP (Google Cloud)** | Cloud enterprise | Pour SLAs clients enterprise, serverless functions |

### Hébergement GPU (IA/ML)

| Outil | Rôle | Note |
|-------|------|------|
| **RunPod** | GPU cloud fiable | Référence IA5D — moins cher du marché, GPUs instantanés, spot instances |
| **TensorDock** | Alternative | Très cheap mais moins fiable |
| **Lambda Labs** | Alternative | Bonne réputation |

### Machine Virtuelle (VM)

| Outil | Rôle | Note |
|-------|------|------|
| **DigitalOcean** | VM managées + DB managées | Référence IA5D — pricing prévisible, fiable, intégrations IA natives |
| **Hostinger KVM** | Alternative | Très abordable |
| **Hetzner** | Alternative | Très populaire en Europe, très bon rapport qualité/prix |

### Containerisation

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Docker** | ✅ | Containerisation standard | Référence IA5D — industrie standard, résout le "works on my machine" |
| **Podman** | ✅ | Alternative Docker | Licensing Docker peut poser problème en enterprise |

### CI/CD

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **GitHub Actions** | ✅ | CI/CD intégré GitHub | Référence IA5D — free public repos, marketplace énorme, YAML généré par LLMs |

### Testing

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Pytest** | ✅ | Tests Python | Référence IA5D — simple, fixtures, mocking |
| **Jest** | ✅ | Tests TypeScript/JavaScript | Référence IA5D — parallel execution, coverage |

### AI Code Review

| Outil | Rôle | Note |
|-------|------|------|
| **CodeRabbit** | Review automatique PR | Référence IA5D — 100% gratuit pour repos open-source, security detection, très détaillé |

---

## 7. Self-Hosting & Local AI

### Chat LLM Local

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Open WebUI** | ✅ | Interface chat LLM locale | Référence IA5D — comme ChatGPT mais local, agents custom, RAG intégré |
| **Anything LLM** | ✅ | Alternative | Moins feature-rich |

### Recherche Web Locale

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **SearXNG** | ✅ | Moteur recherche local | Référence IA5D — privacy, même plus privé que Brave |

### Serving LLM Local

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Ollama** | ✅ | Serving LLMs locaux | Référence IA5D — ultra simple, multi-GPU auto, quantization, context limit config |
| **vLLM** | ✅ | Alternative haute performance | Meilleur throughput, plus complexe |
| **LiteLLM** | ✅ | Proxy universel LLM | Unifie les appels vers n'importe quel provider |

### HTTPS / TLS

| Outil | OSS | Rôle | Note |
|-------|-----|------|------|
| **Caddy** | ✅ | Reverse proxy + SSL auto | Référence IA5D — le plus simple, SSL Let's Encrypt auto |
| **Traefik** | ✅ | Alternative | Populaire dans la communauté Docker |
| **Nginx** | ✅ | Alternative standard | Plus verbeux mais ultra-stable |

---

## 8. LLM — Modèles de Langage

| Modèle / Provider | Open Source | Cas d'usage | Note |
|-------------------|-------------|-------------|------|
| **Claude (Anthropic)** | ❌ | Agents complexes, rédaction, PRD, coding | Référence IA5D — Claude Sonnet pour prod |
| **GPT-4o (OpenAI)** | ❌ | Vision, function calling, multimodal | Excellent sur tâches multimodales |
| **Gemini (Google)** | ❌ | Contexte très long (1M tokens), vidéo | Utile pour docs longs |
| **Mistral** | ✅ | Déploiement local/privé | Souveraineté données, clients sensibles |
| **Llama 3 (Meta)** | ✅ | Self-hosted, coût zéro | Via Ollama ou Together AI |
| **DeepSeek R1** | ✅ | Raisonnement complexe | Via Fireworks AI — très bon rapport qualité/prix |

### Inférence LLM Cloud (open-source models)

| Outil | Rôle | Note |
|-------|------|------|
| **Fireworks AI** | Modèles open-source via API | DeepSeek R1, Llama — parmi les plus rapides, prix très honnêtes |
| **Groq** | Inférence ultra-rapide | Llama 3, Mixtral — latence très faible |
| **Together AI** | Inférence LLM open-source | Large catalogue, prix compétitifs |
| **Replicate** | Modèles variés via API | Images (SDXL), audio, vidéo, LLMs |

---

## 9. Voice AI

| Outil | Rôle | Note |
|-------|------|------|
| **ElevenLabs** | Text-to-Speech (TTS) | Voix naturelles, clonage de voix |
| **Whisper (OpenAI)** | Speech-to-Text (STT) | Transcription audio/vidéo |
| **Vapi** | Infrastructure agents vocaux | Téléphonie IA, calls entrants/sortants |
| **Retell AI** | Alternative Vapi | Plus simple à intégrer |
| **AssemblyAI** | STT + analyse audio | Diarisation, résumé, sentiments |

---

## 10. Tableau de décision — Quel outil pour quel cas ?

| Besoin | Outil recommandé IA5D |
|--------|----------------------|
| Prototyper un agent rapidement | n8n |
| Agent Python single | Pydantic AI + Langfuse |
| Workflow multi-agent complexe | Pydantic AI + LangGraph + Langfuse |
| Agent avec accès OAuth (Gmail, Slack...) | Arcade + LangGraph |
| RAG sur documents complexes (PDF, Excel) | Dockling + pgvector + Claude |
| RAG sur sites web | Crawl4AI + pgvector + Claude |
| Knowledge graph | Neo4j + Graphiti |
| Mémoire long-terme agent | Mem0 + pgvector |
| Évaluation pipeline RAG | Ragas |
| Web search temps réel pour agents | Brave Search API |
| Browser control IA (tâches naturelles) | Browserbase + Stagehand |
| Web automation déterministe | Playwright |
| Scraping social media | Apify |
| UI rapide pour prototype agent | Streamlit |
| UI production agent | React + Vite + Shadcn + Tailwind |
| UI beautiful sans coder | Lovable |
| Déploiement API Python | Render |
| Déploiement GPU | RunPod |
| Self-hosting LLM local | Ollama + Open WebUI |
| Monitoring erreurs production | Sentry |
| Streaming LLM en Next.js | Vercel AI SDK + Claude |
| Paiements | Stripe |
| Auth simple | Supabase Auth |
| Auth enterprise | Auth0 |
