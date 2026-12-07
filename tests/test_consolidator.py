import unittest
from memory_agent import MemoryConsolidator


class TestMemoryConsolidator(unittest.TestCase):
    def test_deduplicates_and_groups_facts(self):
        res = MemoryConsolidator.consolidate([
            {"topic": "prefs", "fact": "Prefers FastAPI"},
            {"topic": "prefs", "fact": "Prefers FastAPI"},
            {"topic": "stack", "fact": "Uses PostgreSQL"},
        ])
        self.assertEqual(res["prefs"], ["Prefers FastAPI"])
        self.assertEqual(res["stack"], ["Uses PostgreSQL"])


if __name__ == "__main__":
    unittest.main()
