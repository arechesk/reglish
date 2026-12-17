from .rules import ADVERB, COMPARATIVE, ORDINAL, ORDINAL_NUMBER, SIBILANT_ENDINGS, SUPERLATIVE


def past(base):
    base = base.lower()
    if base == "be":
        return "beed"
    if base.endswith("e"):
        return base + "d"
    return base + "ed"


def participle(base):
    return past(base)


def third_singular(base):
    base = base.lower()
    if base.endswith(SIBILANT_ENDINGS):
        return base + "es"
    return base + "s"


def plural(base):
    base = base.lower()
    if base.endswith("s"):
        return base + "es"
    return base + "s"


def gerund(base):
    return base.lower() + "ing"


def comparative(base):
    base = base.lower()
    if base in COMPARATIVE:
        return COMPARATIVE[base]
    if base.endswith("e"):
        return base + "r"
    return base + "er"


def superlative(base):
    base = base.lower()
    if base in SUPERLATIVE:
        return SUPERLATIVE[base]
    if base.endswith("e"):
        return base + "st"
    return base + "est"


def adverb(word):
    word = word.lower()
    return ADVERB.get(word, word)


def ordinal(word):
    word = word.lower()
    if word in ORDINAL:
        return ORDINAL[word]
    if word in ORDINAL_NUMBER:
        return ORDINAL_NUMBER[word]
    if word.endswith("th"):
        return word
    return word + "th"
