import json
import re
import unittest

from scripts.fetch_repos import pick


def repo(name, created, **extra):
    return {"name": name, "created_at": created, "html_url": "https://github.com/x/" + name, **extra}


class PickTests(unittest.TestCase):
    def test_private_repos_and_forks_never_appear(self):
        picked = pick([
            repo("open", "2026-08-02T10:00:00Z"),
            repo("secret", "2026-08-01T10:00:00Z", private=True),
            repo("copied", "2026-08-01T10:00:00Z", fork=True),
        ])
        self.assertEqual([r["name"] for r in picked], ["open"])

    def test_nothing_after_2026(self):
        picked = pick([repo("last", "2026-12-31T10:00:00Z"), repo("next", "2027-01-01T10:00:00Z")])
        self.assertEqual([r["name"] for r in picked], ["last"])

    def test_oldest_first(self):
        picked = pick([repo("b", "2026-09-01T00:00:00Z"), repo("a", "2026-07-01T00:00:00Z")])
        self.assertEqual([r["date"] for r in picked], ["2026-07-01", "2026-09-01"])


class MilestoneTests(unittest.TestCase):
    def test_every_milestone_has_a_date_title_and_text(self):
        with open("milestones.json", encoding="utf-8") as handle:
            for item in json.load(handle):
                self.assertRegex(item["date"], re.compile(r"^202[56]-\d\d(-\d\d)?$"))
                self.assertTrue(item["title"] and item["text"])


if __name__ == "__main__":
    unittest.main()
