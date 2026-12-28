import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profiles/instagram"


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def contrast(one, other):
    def luminance(value):
        channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        red, green, blue = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
                            for c in channels]
        return .2126 * red + .7152 * green + .0722 * blue
    high, low = sorted((luminance(one), luminance(other)), reverse=True)
    return (high + .05) / (low + .05)


def resolve(reference):
    """The value a colour binding points to, or a KeyError."""
    source, pointer = reference.split("#", 1)
    data = load(source)
    if source == "core/SURFACES.json":
        steps = {step["id"]: step["value"]
                 for family in data["families"].values() for step in family["steps"]}
        return steps[pointer]
    for key in pointer.split("."):
        data = data[key]
    return data


class InstagramProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile = load("profiles/instagram/instagram.json")

    def test_status_is_declared_and_agrees_with_the_profile(self):
        status = load("profiles/instagram/status.json")
        self.assertEqual(status["profile"], "instagram")
        self.assertEqual(status["status"], self.profile["status"])
        self.assertTrue(status["gaps"], "an unpromoted profile must declare its gaps")

    def test_every_colour_points_to_a_value_the_contract_holds(self):
        for name, reference in self.profile["colours"]["bindings"].items():
            with self.subTest(colour=name):
                self.assertRegex(resolve(reference), r"^#[0-9A-F]{6}$")

    def test_every_substrate_uses_a_bound_colour(self):
        bindings = self.profile["colours"]["bindings"]
        for name, roles in self.profile["substrates"].items():
            for role, colour in roles.items():
                with self.subTest(substrate=name, role=role):
                    self.assertIn(colour, bindings)

    def test_every_text_reads_on_its_ground(self):
        bindings = self.profile["colours"]["bindings"]
        for name, roles in self.profile["substrates"].items():
            for ink in ("ink", "ink_muted"):
                with self.subTest(substrate=name, ink=ink):
                    self.assertGreaterEqual(
                        contrast(resolve(bindings[roles[ink]]), resolve(bindings[roles["ground"]])), 4.5)

    def test_leads_and_action_are_declared_for_every_ground(self):
        bindings = self.profile["colours"]["bindings"]
        for name, roles in self.profile["substrates"].items():
            with self.subTest(substrate=name):
                leads = self.profile["leads"][name]
                self.assertEqual(leads[0], roles["lead"])
                self.assertLessEqual(set(leads), set(bindings))
                action = self.profile["action"][name]
                self.assertNotEqual(action["piece"], roles["ground"])
                self.assertGreaterEqual(
                    contrast(resolve(bindings[action["piece"]]), resolve(bindings[action["word"]])), 4.5)
        self.assertLessEqual(set(self.profile["heat"]["grounds"]), set(self.profile["substrates"]))

    def test_heat_runs_from_surface_to_floor_on_bound_colours(self):
        stops = self.profile["heat"]["stops"]
        depths = [depth for depth, _ in stops]
        self.assertEqual((depths[0], depths[-1]), (0, 1))
        self.assertEqual(depths, sorted(set(depths)))
        for depth, colour in stops:
            with self.subTest(depth=depth):
                self.assertIn(colour, self.profile["colours"]["bindings"])

    def test_no_colour_value_is_restated(self):
        text = (PROFILE / "instagram.json").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"#[0-9A-Fa-f]{6}\b")

    def test_every_rule_binds_to_the_contract(self):
        known = {rule["id"] for rule in load("core/rules.json")["rules"]}
        portable = load("profiles/motion/motion.json")["portable"]
        known |= {law["id"] for law in portable["laws"]}
        known |= {ban["id"] for ban in portable["prohibitions"]}
        for rule in self.profile["rules"]:
            with self.subTest(rule=rule["id"]):
                self.assertTrue(rule["binds"])
                self.assertLessEqual(set(rule["binds"]), known)
        for deviation in self.profile["deviations"]:
            with self.subTest(deviation=deviation["from"]):
                self.assertIn(deviation["from"], known)
                self.assertTrue(deviation["reason"].strip())


if __name__ == "__main__":
    unittest.main()
