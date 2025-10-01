# OpenGov-English

AI-powered US English learning platform with IPA pronunciation, syllabification, grammar checks (subject-verb agreement), phrasal verbs, collocations, writing assistance, readability metrics, cultural context, business English templates, morphology analysis, spaced repetition system (SRS), and comprehensive vocabulary tools. Offline-friendly architecture with FastAPI REST API, interactive terminal UI, and CLI interface.

## Author

Nik Jois <nikjois@llamasearch.ai>

## Features

- Phonology & IPA
  - Simple IPA mapping for frequent words + fallback rules
  - Syllabification (heuristics + exceptions)
  - US vs UK spelling hints

- Grammar
  - Subject-verb agreement checks (present simple)
  - Simple tense/aspect flags in text

- Vocabulary
  - Collocations (base verbs/nouns), frequency tiers
  - Phrasal verbs suggestions
  - Synonyms and antonyms
  - Morphology (lemmatization)

- Writing Assistant
  - Style hints: passive voice, adverb overuse (-ly), filler words
  - Oxford comma suggestions
  - Title capitalization
  - Readability metrics (Flesch Reading Ease, Flesch-Kincaid Grade)

- Culture (US)
  - Holidays, etiquette, business norms

- Business English
  - Email templates
  - Phone phrases

- SRS (Spaced Repetition System)
  - Minimal SM-2-like spaced repetition

- API + CLI
  - FastAPI endpoints with rate limiting
  - Typer CLI with rich output
  - Structured logging

## Quick Start

```bash
# Install uv (optional but recommended)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone & install
git clone https://github.com/opengov/english.git
cd english
uv sync --all-extras

# Environment setup (optional - only needed for AI features)
cp .env.example .env
# Edit .env and set OPENAI_API_KEY=...

# Run tests (97% coverage, 85 tests)
uv run pytest --cov=opengov_english

# Interactive Terminal UI (Recommended!)
uv run opengov-english menu

# Or use CLI commands directly
uv run opengov-english syllables beautiful
uv run opengov-english ipa cat
uv run opengov-english grammar "He go to school."

# Run demo
uv run python demo.py

# Start API server
uv run uvicorn opengov_english.api.main:app --reload --host 0.0.0.0 --port 8000
# Visit http://localhost:8000/docs for interactive API documentation
```

## Docker

```bash
# Build and run
docker-compose up --build

# Or with Docker directly
docker build -t opengov-english .
docker run -p 8000:8000 -e OPENAI_API_KEY=sk-... opengov-english
```

## CLI Usage

### Interactive Menu (Recommended!)

Launch the beautiful terminal UI with rich formatting and interactive menus:

```bash
uv run opengov-english menu
# Or directly:
uv run opengov-english-menu
```

Features in the interactive menu:
- **Phonology & IPA**: Syllabification and pronunciation analysis
- **Grammar Check**: Subject-verb agreement and aspect detection
- **Vocabulary & Collocations**: Word associations and frequency
- **Writing Assistant**: Style suggestions and readability metrics
- **Spelling**: US/UK conversion
- **Morphology**: Lemmatization analysis
- **All-in-One Analysis**: Comprehensive text analysis

### Individual CLI Commands

```bash
# Tokenize text
uv run opengov-english tokenize "He runs. They run."

# Syllabification
uv run opengov-english syllables reading
# Output: ['read', 'ing']

# IPA pronunciation
uv run opengov-english ipa cat
# Output: /kæt/

# Grammar check
uv run opengov-english grammar "He go to school."
# Output: {"sva_issues": ["Subject-verb agreement: 'He go' -> 'He goes'"], ...}

# Collocations
uv run opengov-english collocations make
# Output: ["make a decision", "make sense", "make money", "make progress"]

# Phrasal verbs
uv run opengov-english phrasal take
# Output: ["take off", "take up", "take over", "take on", "take away"]

# Writing suggestions
uv run opengov-english writing "It was decided by the team."
# Output: ["Consider revising passive voice to active where appropriate."]

# Morphology (lemmatization)
uv run opengov-english lemma studies
# Output: {"noun": "study", "verb": "study"}

# Synonyms
uv run opengov-english synonyms happy
# Output: {"synonyms": ["glad", "joyful", "content", "pleased"]}

# Antonyms
uv run opengov-english antonyms big
# Output: {"antonyms": ["small", "tiny", "little"]}

# Help
uv run opengov-english --help
```

## API Endpoints

### Core Features

- POST `/tokenize` - Tokenize text into sentences and words
- POST `/syllables` - Split word into syllables
- POST `/ipa` - Get IPA pronunciation
- POST `/grammar/check` - Check grammar (SVA + aspect flags)

### Vocabulary

- POST `/vocab/collocations` - Get collocations for a word
- POST `/vocab/frequency` - Get frequency tier
- POST `/vocab/synonyms` - Get synonyms
- POST `/vocab/antonyms` - Get antonyms
- POST `/phrasal/suggest` - Get phrasal verb suggestions

### Writing

- POST `/writing/suggest` - Get style suggestions
- POST `/writing/readability` - Get readability metrics

### Spelling

- POST `/spelling/us` - Convert UK word to US spelling
- POST `/spelling/us_text` - Convert UK text to US spelling

### Culture

- GET `/culture/holidays` - Get US holidays
- GET `/culture/etiquette` - Get etiquette tips

### Business

- POST `/business/template` - Get email template
- GET `/business/phone` - Get phone phrases

### SRS (Spaced Repetition)

- POST `/srs/items` - Add review item
- GET `/srs/items/{id}` - Get review item
- POST `/srs/review` - Review item with quality rating

### Morphology

- POST `/morph/lemma` - Get noun/verb lemmas

### AI Chat

- POST `/chat` - Chat with AI conversation partner (requires OpenAI API key)

### Health

- GET `/health` - Health check endpoint

## API Examples

```python
import httpx

base = "http://localhost:8000"

# Syllabification
resp = httpx.post(f"{base}/syllables", json={"word": "reading"})
print(resp.json())  # {"syllables": ["read", "ing"]}

# IPA
resp = httpx.post(f"{base}/ipa", json={"word": "cat"})
print(resp.json())  # {"ipa": "/kæt/"}

# Grammar check
resp = httpx.post(f"{base}/grammar/check", json={"text": "He go to school."})
print(resp.json())  # {"sva_issues": [...], "aspect": {...}}

# Readability
resp = httpx.post(f"{base}/writing/readability", json={"text": "This is a simple sentence."})
print(resp.json())  # {"flesch_reading_ease": 100.0, ...}
```

## Python Usage

```python
from opengov_english import Syllables, IPA, Grammar, Vocabulary, PhrasalVerbs, Writing

print(Syllables().split("reading"))      # ['read', 'ing']
print(IPA().to_ipa("cat"))               # /kæt/
print(Grammar().check_sva("He go to school."))  # [issues]
print(Vocabulary().collocations("make")) # ['make a decision','make sense','make money']
print(PhrasalVerbs().suggest("take"))    # ['take off','take up','take over','take on']
print(Writing().suggest("It was decided by the team."))  # [hints]
```

## Development

```bash
# Install dev dependencies
uv sync --all-extras

# Format code
uv run black opengov_english tests

# Lint
uv run ruff check opengov_english tests

# Type check
uv run mypy opengov_english tests

# Run tests with coverage
uv run pytest --cov=opengov_english --cov-report=term-missing

# Run all checks
uv run black opengov_english tests && \
uv run ruff check opengov_english tests && \
uv run mypy opengov_english tests && \
uv run pytest
```

## Architecture

- `opengov_english/core/` - Core language learning modules
  - `tokenizer.py` - Text tokenization
  - `syllables.py` - Syllabification
  - `ipa.py` - IPA pronunciation
  - `spelling.py` - US/UK spelling conversion
  - `grammar.py` - Grammar checks
  - `vocabulary.py` - Collocations and frequency
  - `phrasal_verbs.py` - Phrasal verb suggestions
  - `writing.py` - Writing style checks
  - `readability.py` - Readability metrics
  - `culture.py` - Cultural context
  - `business.py` - Business English
  - `synonyms.py` - Thesaurus (synonyms/antonyms)
  - `morphology.py` - Lemmatization
  - `srs.py` - Spaced repetition system

- `opengov_english/api/` - FastAPI server
  - `main.py` - API endpoints
  - `middleware.py` - Rate limiting

- `opengov_english/ai/` - AI modules
  - `conversation.py` - AI conversation partner

- `opengov_english/utils/` - Utilities
  - `logger.py` - Structured logging

- `opengov_english/cli.py` - CLI interface

## Testing

The project includes comprehensive tests:

- `tests/test_syllables_ipa.py` - Phonology tests
- `tests/test_grammar.py` - Grammar tests
- `tests/test_vocab_phrasal.py` - Vocabulary tests
- `tests/test_api.py` - API endpoint tests
- `tests/test_readability_spelling_srs_api.py` - Extended feature tests
- `tests/test_morph_spelling_style.py` - Morphology and style tests

Run tests:
```bash
uv run pytest
uv run pytest --cov=opengov_english --cov-report=html
```

## Configuration

Environment variables (`.env`):

```env
API_HOST=0.0.0.0
API_PORT=8000
OPENAI_API_KEY=sk-...
LOG_LEVEL=INFO
```

## Rate Limiting

The API includes in-memory rate limiting (60 requests per minute per IP). For production with multiple processes, consider using Redis-backed rate limiting.

## License

MIT

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## Future Enhancements

- Expand IPA dictionary coverage
- Add CMU pronunciation dictionary integration
- Enhanced grammar checks (articles, prepositions)
- Paragraph-level coherence analysis
- Integration with academic wordlists (AWL/NGSL)
- Regional dialect variations
- Pronunciation audio generation
- Interactive exercises and quizzes
- Progress tracking and analytics

