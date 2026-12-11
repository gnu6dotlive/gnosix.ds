"""No edge stripe survives the cascade (CMP-002), held in both directions.

A stripe written and then replaced by a later rule is the field's sheet
with its amendment: it passes. A stripe that is the last word fails,
whether it is a side border or an inset shadow pushed from one edge. A
hairline that divides, and an underline, are not stripes.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_edge_stripes  # noqa: E402


class EdgeStripes(unittest.TestCase):
    def test_a_stripe_that_is_the_last_word_fails(self):
        found = check_edge_stripes.stripes(".row[aria-current] { border-left: 2px solid var(--accent); }")
        self.assertEqual(len(found), 1)

    def test_an_inset_side_shadow_fails_in_either_spelling(self):
        self.assertEqual(len(check_edge_stripes.stripes(".a { box-shadow: inset 2px 0 0 var(--accent); }")), 1)
        self.assertEqual(len(check_edge_stripes.stripes(".a { box-shadow: var(--accent) -3px 0px 0px 0px inset; }")), 1)

    def test_a_stripe_replaced_later_in_the_sheet_passes(self):
        css = (".note { border-left: 2px solid var(--live); }\n"
               ".note, .code { border: 0; }\n"
               ".code { border-left: 2px solid var(--labs); }\n"
               ".code { border-left: 1px solid var(--rule); }")
        self.assertEqual(check_edge_stripes.stripes(css), [])

    def test_a_media_query_joins_the_cascade(self):
        css = "@media (min-width: 40rem) { .tab[aria-selected] { box-shadow: inset 3px 0 0 var(--accent); } }"
        self.assertEqual(len(check_edge_stripes.stripes(css)), 1)

    def test_a_hairline_and_an_underline_are_not_stripes(self):
        css = (".aside { border-left: 1px solid var(--rule); }\n"
               ".seg[aria-checked] { box-shadow: inset 0 -2px 0 var(--accent); }\n"
               ".well { box-shadow: inset 0 2px 3px var(--ground), inset 0 0 0 1px var(--edge); }")
        self.assertEqual(check_edge_stripes.stripes(css), [])

    def test_the_frozen_field_copy_carries_two_stripes_and_is_not_read(self):
        legacy = ROOT / "packaging" / "gnu6-design" / "legacy" / "gnu6-1.1.1.css"
        self.assertEqual(len(check_edge_stripes.stripes(legacy.read_text(encoding="utf-8"))), 2)
        self.assertNotIn(legacy, check_edge_stripes.sheets())

    def test_the_shipped_sheets_hold(self):
        self.assertEqual(check_edge_stripes.main(), 0)


if __name__ == "__main__":
    unittest.main()
