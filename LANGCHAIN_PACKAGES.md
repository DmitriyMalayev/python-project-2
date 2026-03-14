# LangChain Packages Overview

A short guide to the LangChain-related packages in this project and what each one does.

---

## `langchain`

**The core framework.**

- Base abstractions: **chains**, **prompts**, **memory**, **agents**, **runnables**
- Building blocks for composing LLM workflows (e.g. prompt → model → output parser)
- Core concepts: `LCEL` (LangChain Expression Language), `Runnable` interface, callbacks, tracing
- No model or integration code here—just the orchestration layer everything else builds on

**Use it when:** You’re defining chains, agents, or any LangChain-style pipeline.

---

## `langchain_community`

**Community and third-party integrations.**

- Document loaders (PDF, web, Notion, etc.)
- Third-party vector stores, tools, and APIs
- Integrations that are maintained separately from the core `langchain` package
- Keeps the main package smaller and lets the community add integrations without bloating core

**Use it when:** You need a specific loader, tool, or integration that isn’t in `langchain` or a dedicated package like `langchain_openai` or `langchain_chroma`.

---

## `langchain_text_splitters`

**Splitting text into chunks.**

- Splitters: by character, by token, recursive, markdown-aware, etc.
- Tuned for RAG: chunk size, overlap, and separators you can control
- Works with tokenizers (e.g. for tiktoken) so you can respect model context limits

**Use it when:** You’re building RAG, indexing documents, or need to split long text before sending it to a model or vector store.

---

## `langchain_openai`

**OpenAI models and embeddings.**

- **ChatOpenAI** – chat completions (GPT-4, GPT-3.5, etc.)
- **OpenAIEmbeddings** – text embedding models (e.g. `text-embedding-3-small`)
- Official integration maintained by the LangChain team
- Handles API keys, retries, and streaming in a LangChain-compatible way

**Use it when:** You want to call OpenAI chat or embedding APIs through LangChain’s interfaces.

---

## `langchain_chroma`

**Chroma vector store integration.**

- Wraps [Chroma](https://www.trychroma.com/) so it can be used as a LangChain vector store
- Store and query embeddings (e.g. from `OpenAIEmbeddings`)
- Used in RAG: index documents, run similarity search, retrieve context for the LLM

**Use it when:** You’re building RAG or any app that needs a local (or self-hosted) vector store and want to use Chroma with LangChain.

---

## How they fit together (example: RAG)

1. **`langchain`** – Define the chain (retriever → prompt → LLM → parser).
2. **`langchain_community`** – Load documents (e.g. PDF, web) if needed.
3. **`langchain_text_splitters`** – Split documents into chunks.
4. **`langchain_openai`** – Create embeddings and the chat model.
5. **`langchain_chroma`** – Store embeddings and run similarity search.

All of these packages work together; each one covers a specific part of the stack.
