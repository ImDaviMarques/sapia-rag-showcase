<div align="center">

# 🧠 SAPIA Assist — Offline Knowledge Retrieval & Rule Assistant

**Air-Gapped Enterprise Compliance & Rule Assistant with FastAPI, Local TF-IDF & Docker**  
*Assistente Corporativo Offline de Consulta a Regras de Negócio com Python, FastAPI, TF-IDF Local e Docker*

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/TF--IDF_NLP-10B981?style=for-the-badge" alt="TF-IDF" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
</p>

> 🔒 **Architecture & Case Study Showcase** — Proprietary codebase and domain knowledge bases are maintained privately.  
> *Repositório de Vitrine & Arquitetura — Código-fonte e base de conhecimento corporativa mantidos em ambiente privado.*

</div>

---

## 🇺🇸 Overview & Key Features | 🇧🇷 Visão Geral & Funcionalidades

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🇺🇸 English</h3>
      <p><strong>SAPIA Assist</strong> is a self-hosted internal knowledge assistant built for strict privacy and zero external LLM API costs. It enables operational teams to query complex regulatory and business rules in real time within an on-premise environment.</p>
      <ul>
        <li><strong>100% Local Information Retrieval:</strong> Fast TF-IDF vectorization &amp; ranking pipeline running completely offline with background index warm-up on login.</li>
        <li><strong>Continuous Knowledge Loop:</strong> Dedicated admin knowledge management panel to import, update, and persist curated improvements with hot re-indexing (protected seed documents).</li>
        <li><strong>Modern Workspace Chat UI:</strong> Split-pane conversational workspace with persistent chat history, scrollable thread view, and fixed composer.</li>
        <li><strong>Security &amp; Containerization:</strong> Local authentication with PBKDF2 password hashing, health check endpoints, and reproducible Docker Compose deployment.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🇧🇷 Português</h3>
      <p>O <strong>SAPIA Assist</strong> é um assistente interno de consulta a regras de negócio e conformidade projetado para operar 100% localmente (on-premise), garantindo privacidade total dos dados e custo zero com APIs externas de LLM.</p>
      <ul>
        <li><strong>Busca Inteligente Local (TF-IDF):</strong> Indexação vetorial rápida com aquecimento automático do índice em segundo plano ao autenticar.</li>
        <li><strong>Aprendizado Contínuo da Base:</strong> Painel administrativo para importação de documentos, proteção de base semente (seed) e gravação de melhorias com reindexação sob demanda.</li>
        <li><strong>Interface de Chat Produtiva:</strong> Layout estilo IDE moderna com histórico lateral de conversas, rolagem fluida e gerenciamento de contexto.</li>
        <li><strong>Segurança &amp; Deploy em Docker:</strong> Autenticação com hash PBKDF2, endpoint de healthcheck e orquestração via Docker Compose.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🏗️ System Architecture • Arquitetura do Sistema

```mermaid
flowchart LR
    USER["Authenticated Analyst / Admin"] --> UI["Workspace Web Chat UI\n(Jinja2 / JS / CSS)"]

    subgraph Container["Docker Container (On-Premise)"]
        API["FastAPI Application\n(PBKDF2 Auth & REST API)"]
        RET["Local TF-IDF Retrieval Engine\n(Background Index Warm-up)"]
        KB[("Structured Knowledge Base\n(Protected Seed + Curated Learning)")]
    end

    UI <--> API
    API --> RET
    RET <--> KB
    API -- "Admin Import & Reindex" --> KB
```

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend & API** | Python 3, FastAPI, PBKDF2 Cryptographic Hashing, Health Monitoring |
| **Search & NLP** | Local TF-IDF Vectorization, Cosine Similarity Ranking, Dynamic Hot-Reindexing |
| **Frontend UI** | Server-rendered Jinja Templates, Vanilla JavaScript, Modern Split-Pane Chat Interface |
| **Infrastructure** | Docker, Docker Compose, Automated Automated Testing Suite |

---

<div align="center">
  <sub>Developed by <a href="https://github.com/ImDaviMarques">Davi Marques</a></sub>
</div>
