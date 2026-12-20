# IA5D Marketplace

Marketplace officiel de plugins Claude Code par **IA5D Consulting**.

## Plugins disponibles

| Plugin | Version | Description |
|--------|---------|-------------|
| `ia5d-product-suite` | 2.0.0 | Pipeline complet de développement produit : six documents de conception (PRD, TRD, App Flow, UX/UI, Backend Schema, Implementation Plan), charte graphique, maquettes UI, specs & user stories, setup Claude Code |

### ia5d-product-suite — 5 skills

| Skill | Rôle |
|-------|------|
| `conception-produit` | Mène la conception complète avant le code : PRD, TRD, App Flow, UX/UI Design, Backend Schema, Implementation Plan, avec registre de décisions et vérification en machine (méthode Fabara). Remplace `prd-tech-writer` |
| `charte-graphique` | Crée une charte graphique / design system premium |
| `maquette` | Génère les prompts UI pixel-perfect (Design System + blocs d'écrans) |
| `spec-stories` | Rédige les spécifications techniques + user stories d'un sprint |
| `claude-code-setup` | Génère le setup complet Claude Code adapté à la stack du projet |

## Installation

### 1. Ajouter le marketplace

```bash
/plugin marketplace add votre-username/ia5d-marketplace
```

### 2. Installer le plugin

```bash
/plugin install ia5d-product-suite@ia5d-marketplace
```

### 3. Utiliser les skills

Les skills sont automatiquement disponibles dans Claude Code. Exemples :

- "Rédige-moi le PRD de mon SaaS", "On passe au TRD", "Fais le schéma du backend"
- "Crée la charte graphique de mon app"
- "Génère les maquettes de mon projet"
- "Prépare les specs du sprint authentification"
- "Setup mon environnement Claude Code"

## Auteur

**Karamo Sylla** — IA5D Consulting
