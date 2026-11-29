# Agentic RAG

An agentic Retrieval-Augmented Generation (RAG) system built with LangGraph. The graph retrieves documents from a vector store, grades their relevance, falls back to web search when documents are insufficient, and generates a final answer.

## How it works

```
RETRIEVE → GRADE_DOCUMENTS → (decide) → GENERATE → END
                                  ↓
                              WEBSEARCH → GENERATE → END
```

1. **Retrieve** — fetches candidate documents from a Chroma vector store using semantic similarity.
2. **Grade Documents** — runs each document through an LLM relevance grader. Irrelevant documents are dropped and a `web_search` flag is set.
3. **Decide** — if any document was irrelevant, routes to web search; otherwise goes straight to generation.
4. **Web Search** — queries Tavily for fresh results and adds them to the document list.
5. **Generate** — passes the final document set and question to an LLM and returns the answer.

## Project structure

```
├── ingestion.py              # Scrapes URLs, chunks text, and loads into Chroma
├── main.py                   # Entry point
├── graph/
│   ├── graph.py              # LangGraph workflow definition
│   ├── state.py              # GraphState TypedDict
│   ├── consts.py             # Node name constants
│   ├── chains/
│   │   ├── retrieval_grader.py   # LLM chain for document relevance scoring
│   │   ├── generation.py         # RAG generation chain
│   │   └── tests/
│   │       └── test_chains.py
│   └── nodes/
│       ├── retrieve.py           # Retrieve node
│       ├── grade_documents.py    # Grade documents node
│       ├── generate.py           # Generate node
│       └── web_search.py         # Web search node
```

## Setup

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager

### Install dependencies

```bash
uv sync
```

### Environment variables

Copy `.env.example` to `.env` and fill in your keys:

```bash
cp .env.example .env
```

Required keys:

```
OPENAI_API_KEY=
TAVILY_API_KEY=
LANGCHAIN_API_KEY=
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=Agentic RAG
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
```

### Ingest documents

Run this once to scrape the source URLs and populate the vector store:

```bash
python ingestion.py
```

This loads three blog posts from [Lilian Weng's site](https://lilianweng.github.io), splits them into 250-token chunks, and stores them in a local Chroma database under `chroma_db/`.

### Run

```bash
python main.py
```

## Dependencies

| Package | Purpose |
|---|---|
| `langgraph` | Graph orchestration |
| `langchain` | Chains and prompts |
| `langchain-openai` | OpenAI LLM and embeddings |
| `langchain-chroma` | Chroma vector store integration |
| `langchain-tavily` | Tavily web search integration |
| `langchain-community` | WebBaseLoader for URL scraping |
| `python-dotenv` | Environment variable loading |
