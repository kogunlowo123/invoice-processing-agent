# Invoice Processing Agent

[![CI](https://github.com/kogunlowo123/invoice-processing-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/kogunlowo123/invoice-processing-agent/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

> **Category**: Finance | **Cloud**: MULTI-CLOUD | **LLM**: gpt-4o

Invoice processing agent that extracts data from invoices using OCR and AI, validates against purchase orders, routes for approval, detects duplicates, and posts to accounting systems.

---

## Domain-Specific Tools

| Tool | Description |
|------|-------------|
| `extract_invoice_data` | Extract structured data from invoice document using OCR/AI |
| `match_purchase_order` | Match invoice line items against purchase order |
| `detect_duplicate` | Check if invoice is a duplicate of an existing entry |
| `route_for_approval` | Route invoice for approval based on amount and department |
| `post_to_ledger` | Post approved invoice to general ledger |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/v1/invoice-processing/process` | Process transaction |
| `POST` | `/api/v1/invoice-processing/analyze` | Analyze data |
| `POST` | `/api/v1/invoice-processing/validate` | Validate |
| `POST` | `/api/v1/invoice-processing/report` | Generate report |
| `GET` | `/api/v1/invoice-processing/audit` | Get audit trail |

## Features

- Invoice
- Processing
- Compliance
- Reporting

## Integrations

- Netsuite
- Quickbooks
- Xero
- Sap
- Oracle Financials

## Architecture

```
invoice-processing-agent/
├── src/
│   ├── agent/              # Domain-specific agent logic
│   │   ├── invoice_processing_agent_agent.py  # Main agent with domain tools
│   │   ├── tools.py        # 5 domain-specific tools
│   │   └── prompts.py      # Expert system prompts
│   ├── api/                # FastAPI routes
│   │   └── routes/
│   │       ├── domain.py   # 5 domain-specific endpoints
│   │       └── health.py   # Health check
│   ├── connectors/         # 5 integration connectors
│   ├── config/             # Settings and configuration
│   ├── models/             # Domain-specific Pydantic schemas
│   ├── rag/                # RAG pipeline
│   ├── mcp/                # MCP server
│   └── a2a/                # Agent-to-agent protocol
├── tests/
├── infrastructure/         # Terraform, K8s, Helm, Docker
├── dashboard/              # Next.js frontend
└── docs/                   # Architecture and deployment docs
```

## Quick Start

```bash
# Install
pip install -e ".[dev]"

# Run
make dev

# Test
make test

# Docker
docker compose up -d
```

## Primary Service

**ERP + Accounting Platform + LLM**

---

Built as part of the Enterprise AI Agent Platform.
