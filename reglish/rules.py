BE_FORMS = {
    "am": "be",
    "is": "bes",
    "are": "be",
    "was": "beed",
    "were": "beed",
    "been": "beed",
    "be": "be",
    "bes": "bes",
    "beed": "beed",
    "being": "being",
}

DO_FORMS = {
    "do": "do",
    "does": "does",
    "did": "doed",
    "done": "doed",
    "doed": "doed",
    "doing": "doeing",
}

HAVE_FORMS = {
    "have": "have",
    "has": "haves",
    "had": "haved",
    "having": "haveing",
}

COMPARATIVE = {
    "better": "gooder",
    "worse": "bader",
}

SUPERLATIVE = {
    "best": "goodest",
    "worst": "badest",
}

ADVERB = {
    "well": "goodly",
}

OBJECT_PRONOUN = {
    "i": "me",
    "you": "youm",
    "he": "hem",
    "she": "shem",
    "it": "itm",
    "we": "wem",
    "they": "theym",
}

POSSESSIVE_PRONOUN = {
    "i": "my",
    "you": "yous",
    "he": "hes",
    "she": "shes",
    "it": "its",
    "we": "wes",
    "they": "theys",
}

SURFACE_POSSESSIVE = {
    "his": "hes",
    "her": "shes",
    "ours": "wes",
    "our": "wes",
    "yours": "yous",
    "your": "yous",
    "theirs": "theys",
    "their": "theys",
    "mine": "my",
    "my": "my",
    "its": "its",
}

REFLEXIVES = {
    "myself",
    "yourself",
    "himself",
    "herself",
    "itself",
    "ourselves",
    "yourselves",
    "themselves",
}

MODAL_PAST = {
    "could": "can",
    "would": "will",
    "should": "shall",
    "might": "may",
}

MODALS = {"will", "can", "may", "must", "shall"} | set(MODAL_PAST)

ORDINAL = {
    "first": "oneth",
    "second": "twoth",
    "third": "threeth",
    "fifth": "fiveth",
    "eighth": "eightth",
    "ninth": "nineth",
    "twelfth": "twelveth",
    "twentieth": "twentyth",
    "thirtieth": "thirtyth",
    "fortieth": "fortyth",
    "fiftieth": "fiftyth",
    "sixtieth": "sixtyth",
    "seventieth": "seventyth",
    "eightieth": "eightyth",
    "ninetieth": "ninetyth",
    "hundredth": "hundredth",
    "thousandth": "thousandth",
}

ORDINAL_NUMBER = {
    "1": "oneth",
    "2": "twoth",
    "3": "threeth",
}

CONTRACTIONS = {
    "don't": "do not",
    "doesn't": "does not",
    "didn't": "did not",
    "won't": "will not",
    "can't": "can not",
    "cannot": "can not",
    "couldn't": "could not",
    "wouldn't": "would not",
    "shouldn't": "should not",
    "mightn't": "might not",
    "mustn't": "must not",
    "shan't": "shall not",
    "isn't": "is not",
    "aren't": "are not",
    "wasn't": "was not",
    "weren't": "were not",
    "hasn't": "has not",
    "haven't": "have not",
    "hadn't": "had not",
    "i'm": "i am",
    "you're": "you are",
    "he's": "he is",
    "she's": "she is",
    "it's": "it is",
    "we're": "we are",
    "they're": "they are",
    "i've": "i have",
    "you've": "you have",
    "we've": "we have",
    "they've": "they have",
    "i'll": "i will",
    "you'll": "you will",
    "he'll": "he will",
    "she'll": "she will",
    "it'll": "it will",
    "we'll": "we will",
    "they'll": "they will",
    "i'd": "i would",
    "you'd": "you would",
    "he'd": "he would",
    "she'd": "she would",
    "we'd": "we would",
    "they'd": "they would",
    "let's": "let us",
}

UNCHANGED_ADVERBS = {"fast", "hard", "late", "early", "hardly"}

NOUN_LEMMA = {
    "cacti": "cactus",
    "analyses": "analysis",
    "criteria": "criterion",
    "phenomena": "phenomenon",
    "indices": "index",
    "matrices": "matrix",
    "vertices": "vertex",
}

SIBILANT_ENDINGS = ("s", "sh", "ch", "x", "o")
