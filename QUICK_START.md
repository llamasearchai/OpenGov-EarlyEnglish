# OpenGov-English - Quick Start Guide

**Version**: 0.1.0  
**Author**: Nik Jois <nikjois@llamasearch.ai>

---

## Launch the Interactive Menu (Recommended!)

```bash
cd /Users/o11/OpenGov-EarlyEnglish
uv run opengov-english menu
```

This launches a beautiful terminal UI with:
- Phonology & IPA
- Grammar Check
- Vocabulary & Collocations
- Writing Assistant
- Spelling (US/UK)
- Morphology & Lemmatization
- All-in-One Analysis

---

## Run the Demo

```bash
uv run python demo.py
```

Shows a complete feature showcase with examples.

---

## Use Individual CLI Commands

```bash
# Grammar check
uv run opengov-english grammar "She walk to school."

# Syllabification
uv run opengov-english syllables beautiful

# IPA pronunciation
uv run opengov-english ipa cat

# Writing analysis
uv run opengov-english writing "It was done by them."

# Collocations
uv run opengov-english collocations make

# Synonyms
uv run opengov-english synonyms happy

# All commands
uv run opengov-english --help
```

---

## Run Tests

```bash
# All tests
uv run pytest

# With coverage
uv run pytest --cov=opengov_english

# Verbose
uv run pytest -v
```

---

## Start API Server

```bash
uv run uvicorn opengov_english.api.main:app --reload --host 0.0.0.0 --port 8000
```

Then visit:
- http://localhost:8000/docs - Interactive API documentation
- http://localhost:8000/health - Health check

---

## Docker Deployment

```bash
# Using Docker Compose
docker-compose up --build

# Or Docker directly
docker build -t opengov-english .
docker run -p 8000:8000 opengov-english
```

---

## Current Status

✅ **97% Test Coverage** (85/85 tests passing)  
✅ **11 CLI Commands** (all working)  
✅ **26 API Endpoints** (all working)  
✅ **Interactive Terminal UI** (fully functional)  
✅ **Production Ready** (Docker, logging, security)

---

## Key Files

- `README.md` - Full documentation
- `COMPLETION_REPORT.md` - Detailed test results
- `PROJECT_SUMMARY.md` - Complete feature list
- `demo.py` - Feature demonstration
- `.env.example` - Environment configuration template

---

**Enjoy using OpenGov-English!**

