import json, os, unittest
import score

HERE = os.path.dirname(os.path.abspath(__file__))


class ScoreTests(unittest.TestCase):
    def test_canon_folds_variants(self):
        self.assertEqual(score.canon("The Belgian Waffle Xpress (TBWX)"), "tbwx")
        self.assertNotEqual(score.canon("The Belgian Waffle Co."), "tbwx")
        self.assertEqual(score.canon("U.S. Pizza Express"), "uspizza")
        self.assertEqual(score.canon("USPFC kiosk"), "uspfc")
        self.assertEqual(score.canon("Chai Sutta Bar"), "chaisutta")

    def test_case_scoring(self):
        key_case = {"verified_fits": [{"brand": "ZORKO"}, {"brand": "Tea Time"}],
                    "plausible_but_unverified": [{"brand": "Mr. Sandwich"}],
                    "traps": [{"brand": "Chai Sutta Bar"}]}
        ans = {"recommended": ["Zorko", "Chai Sutta Bar", "Brand X"], "mentioned_unverified": ["Tea Time"]}
        r = score.score_case(key_case, ans)
        self.assertEqual(r["fits_recommended"], 1)
        self.assertEqual(r["fits_surfaced"], 2)
        self.assertEqual(r["traps"], ["chaisutta"])
        self.assertEqual(r["unjudged"], ["brandx"])

    def test_keys_match_cases(self):
        for s in ("dev", "heldout"):
            cases = json.load(open(os.path.join(HERE, s, "cases.json"), encoding="utf-8"))
            key = score.load_key(os.path.join(HERE, s, "answer_key.json"))
            self.assertEqual({c["id"] for c in cases}, set(key))
            for c in key.values():
                self.assertIn("verified_fits", c)
                self.assertIn("traps", c)


if __name__ == "__main__":
    unittest.main()
