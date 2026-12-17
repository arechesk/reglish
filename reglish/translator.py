import re

from . import morph
from .rules import (
    ADVERB,
    BE_FORMS,
    COMPARATIVE,
    CONTRACTIONS,
    DO_FORMS,
    HAVE_FORMS,
    MODAL_PAST,
    NOUN_LEMMA,
    ORDINAL,
    OBJECT_PRONOUN,
    POSSESSIVE_PRONOUN,
    REFLEXIVES,
    SUPERLATIVE,
    SURFACE_POSSESSIVE,
    UNCHANGED_ADVERBS,
)


class ReglishError(Exception):
    pass


_nlp = None


def get_nlp():
    global _nlp
    if _nlp is None:
        try:
            import spacy
        except ImportError:
            raise ReglishError(
                "spaCy is required: python -m pip install spacy"
            ) from None
        try:
            _nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise ReglishError(
                "spaCy model 'en_core_web_sm' is required: "
                "python -m spacy download en_core_web_sm"
            ) from None
    return _nlp


def set_nlp(nlp):
    global _nlp
    _nlp = nlp


def expand_contractions(text):
    keys = sorted(CONTRACTIONS, key=len, reverse=True)
    pattern = re.compile(r"\b(" + "|".join(re.escape(key) for key in keys) + r")\b", re.IGNORECASE)

    def replace(match):
        source = match.group(1)
        value = CONTRACTIONS[source.lower()]
        if source.isupper() and len(source) > 1:
            return value.upper()
        if source[:1].isupper():
            value = value[:1].upper() + value[1:]
        return value

    return pattern.sub(replace, text)


def _match_case(source, value):
    if source.isupper() and len(source) > 1:
        return value.upper()
    if source[:1].isupper():
        return value[:1].upper() + value[1:]
    return value


def _has_do_support(token):
    return any(
        child.dep_ in ("aux", "auxpass") and child.lemma_.lower() == "do"
        for child in token.children
    )


def _has_aux(token, lemmas):
    return any(
        child.dep_ in ("aux", "auxpass") and child.lemma_.lower() in lemmas
        for child in token.children
    )


def _has_to(token):
    return any(child.dep_ == "aux" and child.tag_ == "TO" for child in token.children)


def _is_plural_verb(token):
    if token.pos_ != "NOUN" or token.tag_ != "NNS":
        return False
    return any(child.dep_ == "nsubj" and child.pos_ == "PRON" for child in token.children)


def _verb_form(token):
    surface = token.text.lower()
    base = token.lemma_.lower()

    if base == "be":
        return BE_FORMS.get(surface, morph.gerund(base) if token.tag_ == "VBG" else base)
    if base == "do":
        return DO_FORMS.get(surface, base)
    if base == "have":
        return HAVE_FORMS.get(surface, base)
    if base in MODAL_PAST:
        return "doed " + MODAL_PAST[base]
    if base in ("will", "can", "may", "must", "shall"):
        return base
    if _has_do_support(token) or _has_to(token):
        return surface
    if token.tag_ == "VBG":
        return morph.gerund(base)
    if token.tag_ in ("VBD", "VBN"):
        return morph.past(base)
    if token.tag_ == "VBZ":
        return morph.third_singular(base)
    return base


def _pronoun_form(token):
    surface = token.text.lower()
    if surface in REFLEXIVES:
        return None
    if token.dep_ in ("dobj", "pobj", "obj", "iobj", "dative"):
        return OBJECT_PRONOUN.get(token.lemma_.lower(), surface)
    if token.tag_ == "PRP$" or surface in SURFACE_POSSESSIVE:
        if surface in SURFACE_POSSESSIVE:
            return SURFACE_POSSESSIVE[surface]
        return POSSESSIVE_PRONOUN.get(token.lemma_.lower(), surface)
    return None


def _adjective_form(token, upgrade):
    surface = token.text.lower()
    if surface in ("more", "most"):
        return surface
    if token.tag_ == "JJR" or upgrade == "comparative":
        return COMPARATIVE.get(surface, morph.comparative(token.lemma_.lower()))
    if token.tag_ == "JJS" or upgrade == "superlative":
        return SUPERLATIVE.get(surface, morph.superlative(token.lemma_.lower()))
    return token.lemma_.lower()


def _noun_form(token):
    surface = token.text.lower()
    base = NOUN_LEMMA.get(surface, token.lemma_.lower())
    if _is_plural_verb(token):
        return morph.third_singular(base)
    if token.tag_ in ("NNS", "NNPS"):
        return morph.plural(base)
    return base


def _token_form(token, upgrade=None):
    surface = token.text.lower()

    if surface in ORDINAL and token.pos_ in ("ADJ", "NOUN", "NUM", "X"):
        return morph.ordinal(surface)
    if surface in NOUN_LEMMA:
        return morph.plural(NOUN_LEMMA[surface])
    if token.pos_ in ("VERB", "AUX"):
        return _verb_form(token)
    if token.pos_ == "PRON":
        return _pronoun_form(token)
    if token.pos_ == "ADJ":
        return _adjective_form(token, upgrade)
    if token.pos_ == "NOUN":
        return _noun_form(token)
    if token.pos_ == "ADV":
        if surface in UNCHANGED_ADVERBS:
            return None
        return ADVERB.get(surface)
    if token.pos_ == "DET" and surface == "an":
        return "a"
    return None


def _plan(doc):
    skip = set()
    upgrade = {}
    for index, token in enumerate(doc):
        surface = token.text.lower()
        if surface not in ("more", "most"):
            continue
        next_index = index + 1
        while next_index < len(doc) and doc[next_index].pos_ == "PUNCT":
            next_index += 1
        if next_index < len(doc) and doc[next_index].pos_ in ("ADJ", "ADV"):
            skip.add(index)
            upgrade[next_index] = "comparative" if surface == "more" else "superlative"
    return skip, upgrade


def translate(text):
    doc = get_nlp()(expand_contractions(text))
    skip, upgrade = _plan(doc)

    output = []
    for index, token in enumerate(doc):
        if index in skip:
            continue
        value = _token_form(token, upgrade.get(index))
        if value is None:
            value = token.text
        output.append(_match_case(token.text, value))
        output.append(token.whitespace_)

    return "".join(output)
