import unittest

from reglish import morph


class MorphologyTests(unittest.TestCase):
    def test_plural(self):
        cases = {
            "man": "mans",
            "child": "childs",
            "foot": "foots",
            "sheep": "sheeps",
            "cactus": "cactuses",
            "bus": "buses",
            "analysis": "analysises",
            "criterion": "criterions",
            "phenomenon": "phenomenons",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(morph.plural(word), expected)

    def test_past_and_participle(self):
        cases = {
            "go": "goed",
            "see": "seed",
            "say": "sayed",
            "do": "doed",
            "have": "haved",
            "make": "maked",
            "be": "beed",
            "agree": "agreed",
            "stop": "stoped",
            "study": "studyed",
            "give": "gived",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(morph.past(word), expected)
                self.assertEqual(morph.participle(word), expected)

    def test_third_singular(self):
        cases = {
            "go": "goes",
            "see": "sees",
            "be": "bes",
            "do": "does",
            "have": "haves",
            "watch": "watches",
            "pass": "passes",
            "fix": "fixes",
            "study": "studys",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(morph.third_singular(word), expected)

    def test_gerund(self):
        cases = {
            "go": "going",
            "run": "runing",
            "stop": "stoping",
            "study": "studying",
            "make": "makeing",
            "see": "seeing",
            "be": "being",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(morph.gerund(word), expected)

    def test_comparison(self):
        comparatives = {
            "good": "gooder",
            "bad": "bader",
            "far": "farer",
            "little": "littler",
            "many": "manyer",
            "much": "mucher",
            "better": "gooder",
            "worse": "bader",
            "happy": "happyer",
            "nice": "nicer",
        }
        superlatives = {
            "good": "goodest",
            "bad": "badest",
            "best": "goodest",
            "worst": "badest",
            "happy": "happyest",
            "nice": "nicest",
        }
        for word, expected in comparatives.items():
            with self.subTest(word=word):
                self.assertEqual(morph.comparative(word), expected)
        for word, expected in superlatives.items():
            with self.subTest(word=word):
                self.assertEqual(morph.superlative(word), expected)

    def test_adverb(self):
        self.assertEqual(morph.adverb("well"), "goodly")
        self.assertEqual(morph.adverb("fast"), "fast")

    def test_ordinal(self):
        cases = {
            "first": "oneth",
            "second": "twoth",
            "third": "threeth",
            "fourth": "fourth",
            "fifth": "fiveth",
            "twentieth": "twentyth",
            "1": "oneth",
            "2": "twoth",
            "3": "threeth",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(morph.ordinal(word), expected)


if __name__ == "__main__":
    unittest.main()
