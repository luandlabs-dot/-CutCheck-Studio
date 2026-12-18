"""Offline smoke tests. No paid API calls."""
import unittest
import CutCheck

class CutCheckSmokeTests(unittest.TestCase):
    def test_six_cuts_and_prompts(self):
        result = CutCheck.route({"task":"plan", "idea":"사진관에서 가족이 함께 사진을 찍는다", "lock":"빨간 목도리", "cloud":False})
        self.assertEqual(len(result["doc"]["cuts"]), 6)
        self.assertEqual(sum(c["sec"] for c in result["doc"]["cuts"]), 30)
        self.assertEqual(len(result["prompts"]), 6)
    def test_invalid_cut_count(self):
        with self.assertRaises(ValueError):
            CutCheck.validate([])
    def test_cloud_without_key(self):
        if not CutCheck.KEY:
            with self.assertRaises(ValueError):
                CutCheck.route({"task":"plan", "cloud":True})

if __name__ == "__main__":
    unittest.main()
