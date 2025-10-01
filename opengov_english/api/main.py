import regex as re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from opengov_english.ai.conversation import AIConversationPartner
from opengov_english.api.middleware import rate_limit
from opengov_english.core.business import Business
from opengov_english.core.culture import Culture
from opengov_english.core.grammar import Grammar
from opengov_english.core.ipa import IPA
from opengov_english.core.morphology import Morphology
from opengov_english.core.phrasal_verbs import PhrasalVerbs
from opengov_english.core.readability import Readability
from opengov_english.core.spelling import Spelling
from opengov_english.core.srs import SRS, ReviewItem
from opengov_english.core.syllables import Syllables
from opengov_english.core.synonyms import Thesaurus
from opengov_english.core.tokenizer import Tokenizer
from opengov_english.core.vocabulary import Vocabulary
from opengov_english.core.writing import Writing
from opengov_english.utils.logger import get_logger

app = FastAPI(title="OpenGov-English API", version="0.1.0")

app.middleware("http")(rate_limit)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8501",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger = get_logger(__name__)


@app.get("/health")
async def health() -> dict:
    logger.info("health_check")
    return {"status": "healthy", "version": "0.1.0"}


class TextRequest(BaseModel):
    text: str


class WordRequest(BaseModel):
    word: str


@app.post("/tokenize")
async def tokenize(req: TextRequest) -> dict[str, list[str]]:
    t = Tokenizer()
    return {"sentences": t.sentences(req.text), "words": t.words(req.text)}


@app.post("/syllables")
async def syllables(req: WordRequest) -> dict[str, list[str]]:
    return {"syllables": Syllables().split(req.word)}


@app.post("/ipa")
async def ipa(req: WordRequest) -> dict[str, str]:
    return {"ipa": IPA().to_ipa(req.word)}


@app.post("/grammar/check")
async def grammar_check(req: TextRequest) -> dict[str, object]:
    g = Grammar()
    return {"sva_issues": g.check_sva(req.text), "aspect": g.aspect_flags(req.text)}


@app.post("/vocab/collocations")
async def collocations(req: WordRequest) -> dict[str, list[str]]:
    return {"collocations": Vocabulary().collocations(req.word)}


@app.post("/vocab/frequency")
async def frequency(req: WordRequest) -> dict[str, str]:
    return {"tier": Vocabulary().frequency_tier(req.word)}


@app.post("/vocab/synonyms")
async def synonyms(req: WordRequest) -> dict[str, list[str]]:
    return {"synonyms": Thesaurus().synonyms(req.word)}


@app.post("/vocab/antonyms")
async def antonyms(req: WordRequest) -> dict[str, list[str]]:
    return {"antonyms": Thesaurus().antonyms(req.word)}


@app.post("/phrasal/suggest")
async def phrasal(req: WordRequest) -> dict[str, list[str]]:
    return {"phrasal": PhrasalVerbs().suggest(req.word)}


@app.post("/writing/suggest")
async def writing_suggest(req: TextRequest) -> dict[str, list[str]]:
    return {"suggestions": Writing().suggest(req.text)}


@app.post("/writing/readability")
async def writing_readability(req: TextRequest) -> dict[str, float]:
    return Readability().scores(req.text)


@app.post("/spelling/us")
async def spelling_us(req: WordRequest) -> dict[str, str]:
    return {"us_spelling": Spelling().to_us(req.word)}


class TextSpellingRequest(BaseModel):
    text: str


@app.post("/spelling/us_text")
async def spelling_us_text(req: TextSpellingRequest) -> dict[str, str]:
    """Convert UK variants to US within a text, token by token."""
    s = Spelling()

    def repl(m):
        tok = m.group(0)
        suggestion = s.to_us(tok)
        if tok.istitle():
            return suggestion.capitalize()
        if tok.isupper():
            return suggestion.upper()
        return suggestion

    out = re.sub(r"[A-Za-z]+", repl, req.text)
    return {"us_text": out}


@app.get("/culture/holidays")
async def culture_holidays() -> dict[str, str]:
    return Culture().holidays()


@app.get("/culture/etiquette")
async def culture_etiquette() -> list[str]:
    return Culture().etiquette()


_srs = SRS()


class SrsAddRequest(BaseModel):
    id: str
    prompt: str
    answer: str


class SrsReviewRequest(BaseModel):
    id: str
    quality: str


def _ser_item(it: ReviewItem) -> dict:
    return {
        "id": it.id,
        "prompt": it.prompt,
        "answer": it.answer,
        "interval": it.interval,
        "ease": it.ease,
        "reps": it.reps,
        "last_review": it.last_review.isoformat(),
        "next_review": it.next_review.isoformat(),
    }


@app.post("/srs/items")
async def srs_add(req: SrsAddRequest) -> dict:
    return _ser_item(_srs.add(req.id, req.prompt, req.answer))


@app.get("/srs/items/{item_id}")
async def srs_get(item_id: str) -> dict:
    it = _srs.items.get(item_id)
    if not it:
        return {"error": "not_found", "id": item_id}
    return _ser_item(it)


@app.post("/srs/review")
async def srs_review(req: SrsReviewRequest) -> dict:
    return _ser_item(_srs.review(req.id, req.quality))


class BizTemplateRequest(BaseModel):
    purpose: str = "meeting"


@app.post("/business/template")
async def business_template(req: BizTemplateRequest) -> dict[str, str]:
    return Business().email_template(req.purpose)


@app.get("/business/phone")
async def business_phone() -> dict[str, str]:
    return Business().phone_phrases()


@app.post("/morph/lemma")
async def morph_lemma(req: WordRequest) -> dict[str, str]:
    return Morphology().lemma(req.word)


class ChatRequest(BaseModel):
    utterance: str
    level: str = "A1"
    formal: bool = False


@app.post("/chat")
async def chat(req: ChatRequest) -> dict:
    return AIConversationPartner(level=req.level, formal=req.formal).chat(req.utterance)
