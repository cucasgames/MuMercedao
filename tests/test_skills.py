import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "server"))

from db import Database
from world import GameWorld


class SkillTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.db = Database(Path(self.folder.name) / "skills.db")
        self.addCleanup(self.folder.cleanup)
        self.addCleanup(self.db.conn.close)
        self.world = GameWorld(self.db)
        self.db.register_account("skillqa", "SkillTest123")
        self.account_id = self.db.conn.execute("SELECT id FROM accounts").fetchone()["id"]

    def player(self, class_id):
        cls = self.world.game_db["classes"][str(class_id)]
        char = self.db.create_character(self.account_id, f"SkillQA{class_id}", class_id, cls, (133, 128))
        return self.world.add_player(char, None)

    def test_selection_returns_authoritative_state(self):
        player = self.player(1)
        self.assertEqual(self.world.handle_action(player, {"type": "set_skill", "skillId": 41})["char"]["activeSkillId"], 41)
        self.assertEqual(self.world.handle_action(player, {"type": "set_skill", "skillId": "41"})["char"]["activeSkillId"], 41)

    def test_heal_uses_mana_reports_actual_gain_and_waits_for_cooldown(self):
        player = self.player(2)
        player.char["hp"] -= 12
        player.char["mp"] = 90
        with patch("world.time.time", return_value=100):
            reply = self.world.handle_action(player, {"type": "set_skill", "skillId": 26})
            self.assertEqual(reply["char"]["mp"], 70)
            self.assertEqual(self.world.pending_events[-1]["text"], "+12")
            failure = self.world.handle_action(player, {"type": "set_skill", "skillId": 26})
            self.assertIn("recarga", failure["toast"])
            self.assertEqual(failure["char"]["mp"], 70)

    def test_parchment_consumed_only_when_learned(self):
        player = self.player(5)
        self.world._add_item_to_inventory(player.char, "15:19", 0, 1)
        book = player.char["inventory"][-1]
        action = {"type": "use_item", "uid": book["uid"]}
        self.assertIn("nível 75", self.world.handle_action(player, action)["text"])
        self.assertIn(book, player.char["inventory"])
        player.char.update(level=75, ene=245)
        learned = self.world.handle_action(player, action)
        self.assertIn(215, learned["char"]["skills"])
        self.assertNotIn(book, player.char["inventory"])
        self.assertTrue(player.dirty)

    def test_drain_life_heals_without_hitting_neighbors(self):
        player = self.player(5)
        player.char.update(hp=20, mp=90)
        first, second = list(self.world.monsters.values())[:2]
        first.x = second.x = 170
        first.y, second.y = 130, 131
        first.hp = second.hp = 1000
        skill = self.world._known_skill(player, 214)
        self.world._perform_player_attack(player, first, self.world.compute_stats(player), skill, 100)
        self.assertEqual(player.char["mp"], 40)
        self.assertGreater(player.char["hp"], 20)
        self.assertLess(first.hp, 1000)
        self.assertEqual(second.hp, 1000)

    def test_chain_hits_three_targets_with_falloff(self):
        player = self.player(5)
        player.char["skills"].append(215)
        player.char["mp"] = 100
        mobs = list(self.world.monsters.values())[:4]
        for index, monster in enumerate(mobs):
            monster.x, monster.y, monster.hp, monster.defense = 12 + index, 12, 1000, 0
        self.world.monsters = {m.id: m for m in mobs}
        stats = dict(self.world.compute_stats(player), dmgMin=100, dmgMax=100)
        with patch("world.random.random", return_value=1.0):
            self.world._perform_player_attack(player, mobs[0], stats, self.world._known_skill(player, 215), 100)
        self.assertEqual(player.char["mp"], 15)
        self.assertEqual([m.hp for m in mobs], [835, 885, 918, 1000])


if __name__ == "__main__":
    unittest.main()
