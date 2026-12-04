# FinePrint AI 

### AI-Powered Contract Intelligence & Compliance Auditing Platform

![Status](https://img.shields.io/badge/Status-In%20Progress-orange)
![Python](https://img.shields.io/badge/Python-3.11+-blue)
![GenAI](https://img.shields.io/badge/GenAI-Hybrid%20RAG-purple)

FinePrint AI is an AI-powered contract intelligence platform designed to automate contract review and compliance auditing using Generative AI and Hybrid Retrieval-Augmented Generation (RAG).

The platform aims to analyze legal agreements, identify potentially risky clauses, cross-check contractual terms against predefined company policies, and generate contextual compliance recommendations.

> 🚧 **Project Status: Currently in Development**
>
> FinePrint AI is an ongoing project. Core backend components are being developed, with advanced retrieval, policy-based analysis, risk scoring, and frontend integration under active development.

---

## 🎯 Problem Statement

Organizations spend hours manually reviewing vendor agreements, legal contracts, and compliance documents to identify potential risks and policy violations.

FinePrint AI aims to simplify this process by automating document analysis and comparing contractual clauses against predefined company policy playbooks.

## ✨ Planned Features

- **Multi-Document Analysis:** Process contracts and internal policy documents.
- **Hybrid RAG:** Combine semantic vector search with BM25 keyword retrieval.
- **Advanced Chunking:** Implement parent-child document chunking for contextual retrieval.
- **Policy-Based Compliance:** Cross-check contract clauses against predefined company policies.
- **Risk Assessment:** Identify potentially risky clauses using similarity-based scoring and LLM analysis.
- **Page-Level Citations:** Provide references to relevant contract sections.
- **AI Recommendations:** Generate suggested compliant clause revisions.

---

## 🧠 System Architecture

The planned workflow:

1. **Document Ingestion:** Upload contracts and policy documents.
2. **Text Extraction:** Extract document content while preserving page information.
3. **Document Chunking:** Split documents using parent-child chunking.
4. **Embedding Generation:** Generate vector embeddings for document chunks.
5. **Hybrid Retrieval:** Retrieve relevant content using ChromaDB and BM25.
6. **Policy Comparison:** Compare contractual clauses against company policy documents.
7. **Risk Scoring:** Calculate cosine similarity-based deviation scores alongside LLM analysis.
8. **AI Recommendations:** Generate explanations and suggested contract revisions.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI |
| AI / LLM | LangChain, Google Gemini API |
| RAG Architecture | Hybrid RAG |
| Vector Database | ChromaDB |
| Retrieval | BM25, EnsembleRetriever |
| Document Processing | PyMuPDF |
| Numerical Computing | NumPy, Pandas |
| Database | MongoDB |
| Frontend | React.js, Tailwind CSS |

---

