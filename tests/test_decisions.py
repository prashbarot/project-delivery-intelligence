import copy
import unittest
from engine import load_portfolio, validate, find, headroom, assess


class DecisionEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = load_portfolio()

    def test_source_links_and_workload_are_consistent(self):
        self.assertTrue(validate(self.data))
        self.assertEqual(len(self.data["tasks"]), 32)

    def test_same_task_distinguishes_coordination_and_testing_evidence(self):
        task = find(self.data["tasks"], "W104")
        weak = assess(task, find(self.data["people"], "P01"))
        strong = assess(task, find(self.data["people"], "P03"))
        self.assertEqual(weak["fit"], "Not established")
        self.assertEqual(strong["fit"], "Supported by sample evidence")
        self.assertEqual(strong["headroom"], 12)
        self.assertEqual(strong["capacity_gap"], 0)

    def test_skill_fit_does_not_hide_capacity_gap(self):
        result = assess(
            find(self.data["tasks"], "W105"), find(self.data["people"], "P04")
        )
        self.assertEqual(result["fit"], "Supported by sample evidence")
        self.assertEqual(result["capacity_gap"], 8)
        self.assertEqual(result["capacity"], "Reprioritisation needed")

    def test_partial_evidence_is_separate_from_no_evidence(self):
        result = assess(
            find(self.data["tasks"], "W205"), find(self.data["people"], "P02")
        )
        self.assertEqual(result["fit"], "Not established")
        result = assess(
            find(self.data["tasks"], "W203"), find(self.data["people"], "P02")
        )
        self.assertEqual(result["fit"], "Partial evidence")

    def test_assessment_is_scoped_and_never_mutates_assignments(self):
        original = copy.deepcopy(self.data)
        for task in self.data["tasks"]:
            for person in self.data["people"]:
                result = assess(task, person)
                self.assertEqual(
                    (result["task_id"], result["person_id"]), (task["id"], person["id"])
                )
                self.assertFalse(result["assignment_performed"])
        self.assertEqual(original, self.data)

    def test_reporter_does_not_fill_an_unassigned_task(self):
        task = find(self.data["tasks"], "W104")
        self.assertEqual(task["reporter_id"], "P01")
        self.assertIsNone(task["assignee_id"])

    def test_overcommitted_capacity_is_not_clipped_to_fake_headroom(self):
        person = copy.deepcopy(self.data["people"][0])
        person["commitments"] = [{"initiative": "Example", "hours": 44}]
        self.assertEqual(headroom(person), -4)
        self.assertEqual(
            assess(find(self.data["tasks"], "W104"), person)["capacity_gap"], 12
        )


if __name__ == "__main__":
    unittest.main()
