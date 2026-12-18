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

    def test_east_gate_blocks_manual_skill_and_pending_attacks(self):
        p = self.player(0)
        p.char.update(x=172.99, y=127)
        m = next(iter(self.world.monsters.values()))
        m.x, m.y, m.hp = 174, 127, 1000
        before = (p.char["mp"], p.ag, p.next_atk_at, m.hp)
        reply = self.world.handle_action(p, {"type": "attack", "monsterId": m.id})
        self.assertIn("zona segura", reply["text"])
        p.target_monster_id = m.id
        p.state = "skill"
        self.world._tick_player(p, 0.1, 100)
        self.assertIsNone(p.target_monster_id)
        self.assertEqual(p.state, "idle")
        for skill in (None, self.world._known_skill(p, p.active_skill_id)):
            self.world._perform_player_attack(p, m, self.world.compute_stats(p), skill, 100)
        self.assertEqual(before, (p.char["mp"], p.ag, p.next_atk_at, m.hp))
        self.assertFalse(any(ev["type"] == "combat_fx" for ev in self.world.pending_events))

    def test_helper_crosses_gate_before_either_side_can_hit(self):
        p = self.player(0)
        m = next(iter(self.world.monsters.values()))
        self.world.monsters = {m.id: m}
        m.x = m.home_x = 174
        m.y = m.home_y = 127
        m.hp = 1000
        m.atk_range = 2
        self.world.handle_action(p, {"type": "toggle_autohunt", "enabled": True})
        for tick in range(200):
            if not self.world.is_safe_zone(int(p.char["x"]), int(p.char["y"])):
                break
            self.world._tick_player(p, 0.1, 100 + tick / 10)
            self.assertEqual(m.hp, 1000)
        self.assertEqual((p.char["x"], p.char["y"]), (173, 127))
        self.world._tick_player(p, 0.1, 130)
        self.assertLess(m.hp, 1000)
        hp = p.char["hp"]
        self.world._tick_monster(m, 0.1, 130)
        self.assertLess(p.char["hp"], hp)
        p.char["x"] = 172.99
        hp = p.char["hp"]
        self.world._tick_monster(m, 0.1, 133)
        self.assertEqual(p.char["hp"], hp)

    def test_selection_returns_authoritative_state(self):
        player = self.player(1)
        self.assertEqual(self.world.handle_action(player, {"type": "set_skill", "skillId": 41})["char"]["activeSkillId"], 41)
        self.assertEqual(self.world.handle_action(player, {"type": "set_skill", "skillId": "41"})["char"]["activeSkillId"], 41)

    def test_heal_uses_mana_reports_actual_gain_and_waits_for_cooldown(self):
        player = self.player(2)
        player.char.update(x=173, y=127, ene=40)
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
        player.char.update(x=173, y=127)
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
        player.char.update(x=173, y=127)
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


    def test_one_animation_event_per_attacker_during_cooldown(self):
        player = self.player(1)
        player.char.update(x=173, y=127)
        mon = next(iter(self.world.monsters.values()))
        mon.x = mon.home_x = player.char["x"] + 1
        mon.y = mon.home_y = player.char["y"]
        mon.hp = 1000
        mon.atk_range = 2
        self.world.monsters = {mon.id: mon}
        self.world.pending_events.clear()
        self.world._perform_player_attack(player, mon, self.world.compute_stats(player), None, 100)
        with patch.object(self.world, "is_safe_zone", return_value=False):
            for now in (100, 100.1, 100.2):
                self.world._tick_monster(mon, 0.1, now)
        swing, = [ev for ev in self.world.pending_events if ev.get("kind") == "swing"]
        hit, = [ev for ev in self.world.pending_events if ev.get("kind") == "player_hit"]
        self.assertEqual(swing["charId"], player.char["id"])
        self.assertAlmostEqual(swing["cooldown"], player.next_atk_at - 100)
        self.assertEqual(hit["monsterId"], mon.id)
        self.assertAlmostEqual(hit["cooldown"], mon.next_atk_at - 100)

    def test_battle_points_limit_twisting_slash(self):
        player = self.player(1)
        player.char.update(x=173, y=127)
        stats = self.world.compute_stats(player)
        self.assertEqual(stats["maxAg"], 25)
        self.assertEqual(player.ag, stats["maxAg"])
        self.assertEqual(player.sd, stats["maxSd"])
        skill = self.world._known_skill(player, 41)
        self.assertEqual(skill["ag"], 10)
        target = next(iter(self.world.monsters.values()))
        target.hp = 1000
        self.world.monsters = {target.id: target}
        player.char["mp"] = 30
        player.ag = 10
        self.world._perform_player_attack(player, target, stats, skill, 100)
        self.assertEqual((player.ag, player.char["mp"]), (0, 20))
        self.world._perform_player_attack(player, target, stats, skill, 102)
        self.assertEqual((player.ag, player.char["mp"], player.state), (0, 20, "attack"))

    def test_ag_recovers_and_sd_recovers_only_in_safe_zone(self):
        player = self.player(1)
        player.ag = player.sd = 0
        player.last_regen_at = 0
        with patch.object(self.world, "is_safe_zone", return_value=False):
            self.world._tick_player(player, 0.1, 10)
        self.assertEqual((player.ag, player.sd), (3, 0))
        with patch.object(self.world, "is_safe_zone", return_value=True):
            self.world._tick_player(player, 0.1, 12)
        self.assertEqual(player.ag, 9)
        self.assertGreater(player.sd, 0)
        self.assertEqual(self.world.build_self_payload(player)["char"]["ag"], player.ag)
        self.assertEqual(self.world.build_snapshot()["players"][0]["sd"], player.sd)


if __name__ == "__main__":
    unittest.main()
