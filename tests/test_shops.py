import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "server"))

from db import Database
from world import GameWorld


class ShopTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        db = Database(Path(folder.name) / "shops.db")
        self.addCleanup(db.conn.close)
        self.world = GameWorld(db)
        account = db.register_account("shopqa", "ShopTest123")
        cls = self.world.game_db["classes"]["1"]
        self.char = db.create_character(account["accountId"], "ShopQA", 1, cls, (133, 128))
        self.player = self.world.add_player(self.char, None)
        self.shops = self.world.game_db["shops"]

    def act(self, action, shop="hanzo", **args):
        return self.world.handle_action(self.player, dict(type=action, shopId=shop, **args))

    def arrive(self, shop):
        self.assertIsNone(self.act("shop_open", shop))
        for tick in range(250):
            if not self.player.path:
                break
            self.world._tick_player(self.player, 0.1, tick / 10)
            self.assertTrue(self.world.is_walkable(round(self.char["x"]), round(self.char["y"])))
        self.assertEqual(self.world.build_snapshot()["players"][0]["shopId"], shop)

    def test_accessory_slots_swap_and_persistence(self):
        c = self.char
        c["inventory"] = []
        for key in ("13:8", "13:9", "13:21", "13:12", "13:0"):
            self.world._add_item_to_inventory(c, key, 0, 1)
        ice, poison, fire, pendant, angel = c["inventory"]
        self.assertIn("Requer", self.act("use_item", uid=ice["uid"])["text"])
        c["level"] = 50
        for item in (ice, poison, pendant, angel):
            self.act("use_item", uid=item["uid"])
        eq = c["equipment"]
        self.assertEqual((eq["ring1"], eq["ring2"], eq["pendant"], eq["helper"]), (ice, poison, pendant, angel))
        for slot in (None, "weapon", "pendant"):
            self.assertEqual(self.act("use_item", uid=fire["uid"], targetSlot=slot)["type"], "toast")
        self.assertEqual(c["inventory"], [fire])
        self.act("use_item", uid=fire["uid"], targetSlot="ring2")
        self.assertEqual(c["inventory"], [poison])
        self.act("use_item", uid=poison["uid"], targetSlot="ring1")
        self.assertEqual(c["inventory"], [ice])
        self.world.db.save_character(c)
        saved = self.world.db.get_character(c["id"])["equipment"]
        self.assertEqual((saved["ring1"], saved["ring2"]), (poison, fire))
        for slot in ("ring1", "ring2", "pendant", "helper"):
            self.act("unequip", slot=slot)
        self.assertCountEqual(c["inventory"], [ice, poison, fire, pendant, angel])

    def test_route_and_catalogs(self):
        for shop, count in (("hanzo", 25), ("lumen", 27), ("pasi", 55)):
            with self.subTest(shop=shop):
                self.char.update(x=133, y=128)
                self.arrive(shop)
                offers = self.shops[shop]["offers"]
                self.assertEqual(len(offers), count)
                for index, offer in enumerate(offers):
                    self.char.update(zen=9999999, inventory=[])
                    reply = self.act("shop_buy", shop, offer=index)
                    item, = reply["char"]["inventory"]
                    self.assertEqual({k: item[k] for k in offer}, offer)
                    price = reply["sellPrices"][item["uid"]]
                    before = self.char["zen"]
                    self.act("shop_sell", shop, uid=item["uid"])
                    self.assertEqual(self.char["zen"], before + price)
                    self.assertFalse(self.char["inventory"])

    def test_distance_close_and_invalid_offers(self):
        self.act("shop_open")
        self.assertTrue(self.player.path)
        self.assertEqual(self.act("shop_buy", offer=0)["type"], "toast")
        self.arrive("hanzo")
        for value in (-1, 25, True, None, "0"):
            self.assertEqual(self.act("shop_buy", offer=value)["type"], "toast")
        uid = self.char["inventory"][0]["uid"]
        self.assertEqual(self.act("shop_sell", "pasi", uid=uid)["type"], "toast")
        self.act("shop_close")
        self.assertEqual(self.act("shop_sell", uid=uid)["type"], "toast")
        self.arrive("hanzo")
        self.act("move", x=133, y=128)
        self.assertIsNone(self.player.shop_id)

    def test_insufficient_zen_and_full_inventory(self):
        self.arrive("hanzo")
        self.char["zen"] = 0
        self.assertIn("Zen insuficiente", self.act("shop_buy", offer=0)["text"])
        self.char.update(zen=999999, inventory=[dict(uid=str(i), key="0:1", level=0, qty=1) for i in range(48)])
        self.assertIn("Inventário cheio", self.act("shop_buy", offer=0)["text"])
        self.assertEqual(self.char["zen"], 999999)
        self.assertEqual(len(self.char["inventory"]), 48)

    def test_distinct_lumen_variants_and_stack_sale(self):
        self.arrive("lumen")
        self.char.update(zen=999999, inventory=[])
        for index in (13, 14, 14):
            reply = self.act("shop_buy", "lumen", offer=index)
        first, second = self.char["inventory"]
        self.assertEqual((first["durability"], second["durability"], second["qty"]), (1, 3, 2))
        before = self.char["zen"]
        self.act("shop_sell", "lumen", uid=second["uid"])
        self.assertEqual(self.char["zen"], before + reply["sellPrices"][second["uid"]])
        self.assertEqual(self.char["inventory"], [first])
