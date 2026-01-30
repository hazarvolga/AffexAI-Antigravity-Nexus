# 🌌 AffexAI Skill System

> **The Ultimate Unified Agentic System**  
> Combining the structural discipline of **Antigravity Kit** with the massive knowledge base of **Antigravity Awesome Skills** and **Antigravity Skills**.

---

<div align="center">
  <a href="#english">🇺🇸 English</a> | <a href="#turkish">🇹🇷 Türkçe</a>
</div>

---

<a name="english"></a>
## 🇺🇸 English Documentation

### 🚀 About This Repository

This repository, **AffexAI Skill**, is a custom-built unified system designed to provide the most comprehensive AI agent experience possible. It was created by merging three powerful open-source repositories into a single, cohesive workflow.

### 🏗️ The Architecture (Sources)

This system is built upon the hard work of the open-source community. We explicitly acknowledge and credit the following repositories for their specific contributions to this unified build:

1.  **[vudovn/antigravity-kit](https://github.com/vudovn/antigravity-kit)** (The Operating System)
    *   *Contribution:* Provided the core folder structure (`.agent`), the Agent Persona definitions (Frontend, Backend, etc.), and the Workflow system (`/plan`, `/deploy`). This serves as the "brain" and "skeleton" of AffexAI.

2.  **[sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills)** (The Knowledge Base)
    *   *Contribution:* Provided the massive library of **600+ specialized skills**. This serves as the "muscle" and "encyclopedia" of the system, covering everything from specific AWS configurations to detailed SEO strategies.

3.  **[rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills)** (The Core subset)
    *   *Contribution:* Provided core foundational skills that reinforce the expert capabilities.

### 🛠️ System Components

#### 1. 🤖 Intelligent Agents
Located in `.agent/agents/`, these are the specialized personas that automatically activate based on your requests:
*   `@frontend-specialist`: For React, CSS, UI/UX (from Kit).
*   `@backend-specialist`: For Node, Python, DBs (from Kit).
*   `@security-auditor`: For vulnerability checks (from Kit).
*   ...and 17 more.

#### 2. 📚 2,600+ Skills
Located in `.agent/skills/`, these are the specific instruction sets.
*   **Infrastructure:** AWS, Docker, Terraform, Kubernetes...
*   **Coding:** PHP Pro, React Patterns, Rust Mastery...
*   **Business:** SEO Audit, Content Strategy, Startup Metrics...
*   **Security:** Pentesting, Auth Patterns, Compliance...

#### 3. ⚡ Workflows
Located in `.agent/workflows/`, these are slash commands for complex tasks:
*   `/plan`: Creates a comprehensive implementation plan.
*   `/debug`: Starts a systematic debugging session.
*   `/deploy`: Runs deployment checklists and procedures.

### 🚀 Installation & Usage

To include this skill set in your project, a single command is sufficient. There is no need to publish to NPM; it works directly from GitHub.

#### Quick Install (via NPM)

Run the following command in your project's root directory:

```bash
npx github:hazarvolga/AffexAI-Antigravity-Nexus
```

*(Note: This command automatically downloads this repository and installs it as an `.agent` folder in your project.)*

### 📖 Usage Guide

#### Automatic Mode (Recommended)
After installation, the `.agent` folder will be added to your project. Now, when talking to your AI assistant (Cursor, Claude Code, etc.):

*   Say **"I need database optimization"** -> The system automatically loads the `Backend Specialist` agent and `sql-optimization` skill.
*   Say **"Deploy this"** -> The `Deployment Engineer` agent activates.

#### Manual Commands
*   `/plan` -> Creates a comprehensive implementation plan.
*   `/debug` -> Starts the debugging mode.

### ⚖️ License & Attribution

This repository is a derivative work intended for internal project use, combining valid open-source licenses (MIT) from the source repositories.

*   Antigravity Kit © Vudovn
*   Antigravity Awesome Skills © sickn33
*   Antigravity Skills © rmyndharis

**Usage Note:** This compilation is for enhancing AI agent capabilities. Please refer to individual skill folders for any specific sub-licenses.

---

<a name="turkish"></a>
## 🇹🇷 Türkçe Dokümantasyon

### 🚀 Bu Depo Hakkında

Bu depo, **AffexAI Skill**, mümkün olan en kapsamlı yapay zeka asistanı deneyimini sağlamak için tasarlanmış, özel olarak birleştirilmiş bir sistemdir. Üç güçlü açık kaynak deposunun tek bir uyumlu iş akışında birleştirilmesiyle oluşturulmuştur.

### 🏗️ Mimari (Kaynaklar)

Bu sistem, açık kaynak topluluğunun sıkı çalışması üzerine inşa edilmiştir. Bu birleşik yapıya yaptıkları özel katkılar için aşağıdaki depolara açıkça teşekkür eder ve atıfta bulunuruz:

1.  **[vudovn/antigravity-kit](https://github.com/vudovn/antigravity-kit)** (İşletim Sistemi)
    *   *Katkı:* Temel klasör yapısını (`.agent`), Uzman Ajan tanımlarını (Frontend, Backend vb.) ve İş Akışı sistemini (`/plan`, `/deploy`) sağladı. Bu, AffexAI'nin "beyni" ve "iskeleti" olarak hizmet eder.

2.  **[sickn33/antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills)** (Bilgi Tabanı)
    *   *Katkı:* **600'den fazla özel yetenekten** oluşan devasa bir kütüphane sağladı. Özel AWS yapılandırmalarından detaylı SEO stratejilerine kadar her şeyi kapsayan, sistemin "kası" ve "ansiklopedisi" olarak hizmet eder.

3.  **[rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills)** (Çekirdek Alt Küme)
    *   *Katkı:* Uzman yetenekleri güçlendiren temel çekirdek yetenekleri sağladı.

### 🛠️ Sistem Bileşenleri

#### 1. 🤖 Akıllı Ajanlar
`.agent/agents/` konumunda bulunan bu uzmanlar, isteğinize göre otomatik olarak devreye girer:
*   `@frontend-specialist`: React, CSS, UI/UX için.
*   `@backend-specialist`: Node, Python, Veritabanları için.
*   `@security-auditor`: Güvenlik açığı kontrolleri için.
*   ...ve 17 tane daha.

#### 2. 📚 2,600+ Yetenek (Skills)
`.agent/skills/` konumunda bulunan özel talimat setleridir.
*   **Altyapı:** AWS, Docker, Terraform, Kubernetes...
*   **Kodlama:** PHP Pro, React Patterns, Rust Mastery...
*   **İş:** SEO Denetimi, İçerik Stratejisi, Startup Metrikleri...
*   **Güvenlik:** Pentest, Auth Desenleri, Uyumluluk...

#### 3. ⚡ İş Akışları (Workflows)
`.agent/workflows/` konumunda bulunan karmaşık görevler için slash komutlarıdır:
*   `/plan`: Kapsamlı bir uygulama planı oluşturur.
*   `/debug`: Sistematik bir hata ayıklama oturumu başlatır.
*   `/deploy`: Dağıtım kontrol listelerini ve prosedürlerini çalıştırır.

### 🚀 Kurulum ve Kullanım

Bu yetenek setini projenize dahil etmek için tek bir komut yeterlidir. NPM'e yayınlamaya gerek yoktur, doğrudan GitHub üzerinden çalışır.

#### Hızlı Kurulum (NPM ile)

Projenizin ana dizininde terminali açın ve çalıştırın:

```bash
npx github:hazarvolga/AffexAI-Antigravity-Nexus
```

*(Not: Bu komut, bu depoyu otomatik olarak indirir ve projenize `.agent` klasörü olarak kurar.)*

### 📖 Kullanım Rehberi

#### Otomatik Mod (Önerilen)
Kurulumdan sonra `.agent` klasörü projenize eklenmiş olacak. Artık yapay zeka asistanınızla (Cursor, Claude Code, vb.) konuşurken:

*   **"Veritabanı optimizasyonuna ihtiyacım var"** dediğinizde -> Sistem otomatik olarak `Backend Specialist` ajanını ve `sql-optimization` yeteneğini yükler.
*   **"Bunu deploy et"** dediğinizde -> `Deployment Engineer` ajanı devreye girer.

#### Manuel Komutlar
*   `/plan` -> Kapsamlı bir uygulama planı oluşturur.
*   `/debug` -> Hata ayıklama modunu başlatır.

### ⚖️ Lisans ve Atıf

Bu depo, kaynak depolardan geçerli açık kaynak lisanslarını (MIT) birleştiren, dahili proje kullanımı için tasarlanmış türetilmiş bir çalışmadır.

*   Antigravity Kit © Vudovn
*   Antigravity Awesome Skills © sickn33
*   Antigravity Skills © rmyndharis

**Kullanım Notu:** Bu derleme, AI ajan yeteneklerini geliştirmek içindir. Özel alt lisanslar için lütfen bireysel yetenek klasörlerine bakın.
