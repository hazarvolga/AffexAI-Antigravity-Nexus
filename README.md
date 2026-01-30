# 🌌 AffexAI Skill System

> **The Ultimate Unified Agentic System**  
> Combining the structural discipline of **Antigravity Kit** with the massive knowledge base of **Antigravity Awesome Skills** and **Antigravity Skills**.

---

## 🚀 About This Repository

This repository, **AffexAI Skill**, is a custom-built unified system designed to provide the most comprehensive AI agent experience possible. It was created by merging three powerful open-source repositories into a single, cohesive workflow.

### 🏗️ The Architecture (Sources)

This system is built upon the hard work of the open-source community. We explicitly acknowledge and credit the following repositories for their specific contributions to this unified build:

1.  **[vudovn/antigravity-kit](https://github.com/vudovn/antigravity-kit)** (The Operating System)
    *   *Contribution:* Provided the core folder structure (`.agent`), the Agent Persona definitions (Frontend, Backend, etc.), and the Workflow system (`/plan`, `/deploy`). This serves as the "brain" and "skeleton" of AffexAI.

2.  **[sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills)** (The Knowledge Base)
    *   *Contribution:* Provided the massive library of **600+ specialized skills**. This serves as the "muscle" and "encyclopedia" of the system, covering everything from specific AWS configurations to detailed SEO strategies.

3.  **[rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills)** (The Core subset)
    *   *Contribution:* Provided core foundational skills that reinforce the expert capabilities.

---

## 🛠️ System Components

### 1. 🤖 Intelligent Agents
Located in `.agent/agents/`, these are the specialized personas that automatically activate based on your requests:
*   `@frontend-specialist`: For React, CSS, UI/UX (from Kit).
*   `@backend-specialist`: For Node, Python, DBs (from Kit).
*   `@security-auditor`: For vulnerability checks (from Kit).
*   ...and 17 more.

### 2. 📚 2,600+ Skills
Located in `.agent/skills/`, these are the specific instruction sets.
*   **Infrastructure:** AWS, Docker, Terraform, Kubernetes...
*   **Coding:** PHP Pro, React Patterns, Rust Mastery...
*   **Business:** SEO Audit, Content Strategy, Startup Metrics...
*   **Security:** Pentesting, Auth Patterns, Compliance...

### 3. ⚡ Workflows
Located in `.agent/workflows/`, these are slash commands for complex tasks:
*   `/plan`: Creates a comprehensive implementation plan.
*   `/debug`: Starts a systematic debugging session.
*   `/deploy`: Runs deployment checklists and procedures.

---

## 🚀 Kurulum ve Kullanım

Bu yetenek setini projenize dahil etmek için tek bir komut yeterlidir. NPM'e yayınlamaya gerek yoktur, doğrudan GitHub üzerinden çalışır.

### Hızlı Kurulum (NPM ile)

Projenizin ana dizininde terminali açın ve çalıştırın:

```bash
npx github:hazarvolga/AffexAI-Antigravity-Nexus
```

*(Not: Bu komut, bu depoyu otomatik olarak indirir ve projenize `.agent` klasörü olarak kurar.)*

---

## 📖 Kullanım Rehberi

### Otomatik Mod (Önerilen)
Kurulumdan sonra `.agent` klasörü projenize eklenmiş olacak. Artık yapay zeka asistanınızla (Cursor, Claude Code, vb.) konuşurken:

*   **"Veritabanı optimizasyonuna ihtiyacım var"** dediğinizde -> Sistem otomatik olarak `Backend Specialist` ajanını ve `sql-optimization` yeteneğini yükler.
*   **"Bunu deploy et"** dediğinizde -> `Deployment Engineer` ajanı devreye girer.

### Manuel Komutlar
*   `/plan` -> Kapsamlı bir uygulama planı oluşturur.
*   `/debug` -> Hata ayıklama modunu başlatır.


---

## ⚖️ License & Attribution

This repository is a derivative work intended for internal project use, combining valid open-source licenses (MIT) from the source repositories.

*   Antigravity Kit © Vudovn
*   Antigravity Awesome Skills © sickn33
*   Antigravity Skills © rmyndharis

**Usage Note:** This compilation is for enhancing AI agent capabilities. Please refer to individual skill folders for any specific sub-licenses.
