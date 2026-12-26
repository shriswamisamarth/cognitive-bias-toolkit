import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cognitive_bias_toolkit import find_bias, load_biases, main, search_biases


class DatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.biases = load_biases()

    def test_dataset_size_and_unique_slugs(self):
        self.assertGreaterEqual(len(self.biases), 24)
        slugs = [b["slug"] for b in self.biases]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_every_entry_complete(self):
        for bias in self.biases:
            for field in ("name", "slug", "category", "description", "marketing_implication"):
                self.assertTrue(bias[field].strip(), f"{bias['slug']} missing {field}")

    def test_search_finds_pricing_relevant_biases(self):
        results = search_biases(self.biases, "pricing")
        self.assertTrue(any(b["slug"] == "decoy-effect" for b in results))

    def test_find_by_slug_and_name(self):
        self.assertEqual(find_bias(self.biases, "anchoring")["name"], "Anchoring")
        self.assertEqual(find_bias(self.biases, "Loss Aversion")["slug"], "loss-aversion")
        self.assertIsNone(find_bias(self.biases, "not-a-bias"))


class CliTests(unittest.TestCase):
    def test_cli_commands(self):
        self.assertEqual(main(["list"]), 0)
        self.assertEqual(main(["categories"]), 0)
        self.assertEqual(main(["show", "anchoring"]), 0)
        self.assertEqual(main(["show", "not-a-bias"]), 1)


if __name__ == "__main__":
    unittest.main()
