import unittest
import random
from main import get_next_idea, ALL_IDEAS, IDEAS_DATA, SLOT_UNLOCK_TEXTS
from pydantic import BaseModel

# Mock the IdeaRequest BaseModel for testing
class MockIdeaRequest(BaseModel):
    accepted_ideas: list[dict] = []

class TestIdeaRandomizer(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        # Ensure random choices are deterministic for testing
        random.seed(42)

    async def test_initial_idea_selection(self):
        # Test that an idea is returned when no ideas are accepted
        request = MockIdeaRequest(accepted_ideas=[])
        result = await get_next_idea(request)
        self.assertIsNotNone(result)
        self.assertIn("name", result)
        self.assertIn("category", result)
        self.assertEqual(result["slot_unlock_text"], SLOT_UNLOCK_TEXTS[1])

    async def test_all_slots_filled(self):
        # Test that an error is returned when all 8 slots are filled
        accepted_ideas = []
        for i in range(8):
            accepted_ideas.append({"name": f"Idea {i}", "category": "ADM"})
        request = MockIdeaRequest(accepted_ideas=accepted_ideas)
        result = await get_next_idea(request)
        self.assertIn("error", result)
        self.assertEqual(result["error"], "All 8 idea slots are filled!")

    async def test_50_percent_rule_blocks_category(self):
        # Test that a category is blocked if it makes up 50% or more
        accepted_ideas = [
            {"name": "Administrative", "category": "ADM"},
            {"name": "Economic", "category": "ADM"},
            {"name": "Diplomatic", "category": "DIP"},
            {"name": "Offensive", "category": "MIL"}
        ] # 2 ADM, 1 DIP, 1 MIL -> ADM is 50%
        request = MockIdeaRequest(accepted_ideas=accepted_ideas)
        result = await get_next_idea(request)
        self.assertIsNotNone(result)
        self.assertNotEqual(result["category"], "ADM")
        self.assertEqual(result["slot_unlock_text"], SLOT_UNLOCK_TEXTS[5])

    async def test_50_percent_rule_does_not_block_category(self):
        # Test that a category is NOT blocked if it's less than 50%
        accepted_ideas = [
            {"name": "Administrative", "category": "ADM"},
            {"name": "Diplomatic", "category": "DIP"},
            {"name": "Offensive", "category": "MIL"}
        ] # 1 ADM, 1 DIP, 1 MIL -> no category is 50%
        request = MockIdeaRequest(accepted_ideas=accepted_ideas)
        result = await get_next_idea(request)
        self.assertIsNotNone(result)
        # With random.seed(42), the first choice from ALL_IDEAS not in accepted_ideas is 'Economic' (ADM)
        # This test might be flaky if ALL_IDEAS changes or random.seed behavior changes across Python versions
        # A more robust test would check if the category is *allowed* rather than asserting a specific category
        self.assertIn(result["category"], ["ADM", "DIP", "MIL"])
        self.assertEqual(result["slot_unlock_text"], SLOT_UNLOCK_TEXTS[4])

    async def test_slot_unlock_text_progression(self):
        # Test that slot unlock text changes with accepted ideas count
        accepted_ideas = []
        request = MockIdeaRequest(accepted_ideas=accepted_ideas)
        result = await get_next_idea(request)
        self.assertEqual(result["slot_unlock_text"], SLOT_UNLOCK_TEXTS[1])

        accepted_ideas.append(result)
        request = MockIdeaRequest(accepted_ideas=accepted_ideas)
        result = await get_next_idea(request)
        self.assertEqual(result["slot_unlock_text"], SLOT_UNLOCK_TEXTS[2])

        accepted_ideas.append(result)
        request = MockIdeaRequest(accepted_ideas=accepted_ideas)
        result = await get_next_idea(request)
        self.assertEqual(result["slot_unlock_text"], SLOT_UNLOCK_TEXTS[3])


# To run these tests, navigate to the 'gemini' directory in your terminal
# and execute: python3 -m unittest test_main.py
