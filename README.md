# CODSOFT AI & Web Development Project Portfolio

The **CODSOFT** workspace consolidates three full-stack artificial intelligence and web engineering projects organized as independent Git submodules, unified under a single local portal and launcher. Each project includes a dedicated backend service, interactive web interface, and automated test suite.

---

## Portfolio Architecture

```mermaid
flowchart LR
    Portal["Unified Portal (portal/index.html & start_all.py)"] --> P1["Project 1: Clinical Triage & Hybrid RAG Chatbot"]
    Portal --> P2["Project 2: Unbeatable Tic-Tac-Toe AI"]
    Portal --> P3["Project 3: CineMatch Hybrid Recommender"]

    P1 --> P1D["FSM + ML Triage + BM25/Dense RAG + SQLite"]
    P2 --> P2D["FastAPI + Minimax + Alpha-Beta + Transposition Cache"]
    P3 --> P3D["FastAPI + FunkSVD + Cosine Similarity + Live Metrics"]
```

---

## Repository Structure

```text
CODSOFT/
├── .gitignore
├── .gitmodules
├── README.md                              # Root portfolio documentation
├── portal/
│   ├── index.html                         # Unified service launcher dashboard
│   └── start_all.py                       # Multi-service orchestration script
├── reports/                               # Consolidated internship deliverables
├── logbook/                               # Weekly progress logs and LaTeX generators
├── chatbot-with-rule-based-responses/     # Submodule 1: Clinical Triage & Hybrid RAG Chatbot
├── tic-tac-toe-ai/                        # Submodule 2: Minimax Tic-Tac-Toe AI
└── recommendation-system/                 # Submodule 3: CineMatch Hybrid Recommender
```

---

## Getting Started

Clone the portfolio along with all submodules:

```bash
git clone --recursive https://github.com/Sreeram5678/CODSOFT.git
cd CODSOFT
```

If you already cloned without `--recursive`, initialize all submodules:

```bash
git submodule update --init --recursive
```

### Unified Portal Launcher
To start all three services together from the root workspace:

```bash
python portal/start_all.py
```

---

## Project 1: Clinical Triage & Hybrid RAG Chatbot

> [!NOTE]
> See the [Chatbot Submodule README](chatbot-with-rule-based-responses/README.md) for detailed API endpoints, RAG configuration, and knowledge base layout.

A stateful clinical triage and hospital assistant combining deterministic safety guardrails, an appointment booking finite-state machine (FSM), a TF-IDF/ML symptom classifier, a Hybrid RAG engine (dense embeddings + BM25 with Reciprocal Rank Fusion), and optional Gemini LLM synthesis, backed by SQLite persistence and a dual patient/admin web console.

```mermaid
flowchart LR
    Msg[Patient Message] --> Guard[Safety & Input Normalizer]
    Guard --> Router{Triage Router}
    Router -->|Emergency| Escalate[Red-Flag Escalation]
    Router -->|Booking| FSM[Appointment FSM + SQLite]
    Router -->|Policy / FAQ| RAG[Hybrid RAG: BM25 + Dense RRF]
```

### Running Locally
- **Web Console & Admin Dashboard**:
  ```bash
  cd chatbot-with-rule-based-responses
  python server.py
  ```
- **Interactive CLI**:
  ```bash
  python chatbot.py
  ```
- **Tests**:
  ```bash
  pytest test_chatbot.py -v
  ```

---

## Project 2: Unbeatable Tic-Tac-Toe AI

> [!NOTE]
> See the [Tic-Tac-Toe AI Submodule README](tic-tac-toe-ai/README.md) for mathematical proofs, transposition table scaling rules, and API schemas.

A FastAPI-powered Tic-Tac-Toe application driven by a **Minimax Decision Search with Alpha-Beta Pruning**, **Fail-Soft Transposition Table Caching**, and **Live Search Telemetry** (`nodes_evaluated`, `pruned_branches`, `cache_hits`, `elapsed_ms`).

$$V(s) = \begin{cases} 
\text{Utility}(s) & \text{if } s \text{ is a terminal state} \\
\max_{a \in \text{Actions}(s)} V(\text{Result}(s, a)) & \text{if Player}(s) = \text{AI (Maximizer)} \\
\min_{a \in \text{Actions}(s)} V(\text{Result}(s, a)) & \text{if Player}(s) = \text{Human (Minimizer)}
\end{cases}$$

### Running Locally
```bash
cd tic-tac-toe-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.main:app --port 8080
```
Open `http://127.0.0.1:8080/` in your browser.

### Verification & Tests
- Solver unit tests: `python -m unittest test_minimax.py`
- API integration tests: `pytest backend/tests/test_api.py -v`
- Exhaustive game tree verifier (255,168 paths): `python verify_unbeatable.py`

---

## Project 3: CineMatch Hybrid Movie Recommendation System

> [!NOTE]
> See the [CineMatch Submodule README](recommendation-system/README.md) for full derivations, SQLite schema, and API documentation.

CineMatch blends **Collaborative Filtering (FunkSVD)** and **Content-Based Filtering (Multi-Hot Genre Cosine Similarity)**, featuring real-time model retraining on new ratings, cold-start user onboarding, and live evaluation metrics (RMSE, MAE, matrix sparsity).

$$\hat{R}_{u, i} = \mu + b_u + b_i + P_u \cdot Q_i^T$$

$$\text{Score}_{\text{hybrid}}(u, c) = \alpha \cdot \text{Score}_{\text{SVD\_norm}}(u, c) + (1 - \alpha) \cdot \text{Score}_{\text{content}}(u, c)$$

### Running Locally
```bash
cd recommendation-system
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
python backend/database.py
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```
Open `http://127.0.0.1:8000/` in your browser.

### Tests
```bash
pytest tests/ -v
```
