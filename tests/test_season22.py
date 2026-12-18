import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "server"))
from db import Database
from world import GameWorld, action_for, COMBAT, GroundDrop, MAX_ZEN
from s22_stats import base_stats


class Season(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.db = Database(Path(d.name)/'test.db')
        self.addCleanup(self.db.conn.close)
        self.db.register_account("s22test","CombatTest123")
        self.world = GameWorld(self.db)

    def player(self, cid, name):
        cls = self.world.game_db['classes'][str(cid)]
        c = self.db.create_character(1,name,cid,cls,(173,127))
        return self.world.add_player(c,None)

    def test_skill_coverage(self):
        for cid in range(16):
            self.assertTrue(all(x>0 for x in base_stats(cid,200,300,400,500,600)))
            self.assertIsNotNone(action_for(dict(classId=cid,equipment={}),{},0))
        self.assertEqual(base_stats(13,110,90,15,90,0)[:5],(20,27,10,22,31))
        self.assertEqual(base_stats(10,40,40,20,80,0)[2:4],(10,20))
        self.assertEqual(base_stats(2,70,70,20,80,0,True)[:2],(15,26))
        self.assertEqual(base_stats(2,70,70,20,80,0,False)[:2],(20,35))
        for skill in self.world.game_db["skills"].values():
            for cid in skill["classes"]:
                self.assertIsNotNone(action_for(dict(classId=cid),{},skill["id"]))
        self.assertEqual(action_for(dict(classId=5),{},215),171)
        self.assertEqual(action_for(dict(classId=2),{},24),276)
        self.assertEqual(action_for(dict(classId=1),{},41),142)

    def test_heal_blocks_safe_and_uses_energy(self):
        s = self.player(2,"SHeal")
        s.char.update(x=133,y=128,hp=1,mp=100,ene=15)
        self.world.handle_action(s,dict(type='set_skill',skillId=26))
        self.assertEqual((s.char["hp"],s.char["mp"]),(1,100))
        s.char.update(x=173,y=127)
        self.world.handle_action(s,dict(type='set_skill',skillId=26))
        self.assertEqual((s.char["hp"],s.char["mp"]),(9,80))
        self.assertEqual(self.world.pending_events[-2]['actionId'],165)

    def test_serial_conflicts_rollback_and_deletion(self):
        a,b = self.player(0,"SerialA"),self.player(1,"SerialB")
        item = a.char['inventory'][0]
        for player in (a,b):
            player.char['warehouse'].append(item)
            player.char['zen'] += 1
            with self.assertRaises(sqlite3.IntegrityError):
                self.db.save_character(player.char)
            original = self.db.get_character(player.char['id'],1)
            self.assertFalse(original['warehouse'])
            self.assertEqual(original['zen'],player.char['zen']-1)
            player.char['warehouse'].clear()
        a.char['warehouse'].append(a.char['inventory'].pop(0))
        self.db.save_character(a.char)
        self.db.delete_character(a.char['id'],1)
        self.assertIsNone(self.db.conn.execute("SELECT 1 FROM item_owner_v1 WHERE uid=?",(item['uid'],)).fetchone())

    def test_zen_cap_and_ownership(self):
        s = self.player(0,"Pickup")
        s.char['zen'] = MAX_ZEN
        drop = GroundDrop("d",173,127,"zen",amount=1,expires_at=500,owner=99,reserved_until=120)
        self.world.drops['d']=drop
        with patch('world.time.time',return_value=100):
            self.assertIn('reservado', self.world._try_pickup(s,'d')['text'])
        with patch('world.time.time',return_value=150):
            self.assertIn('Limite',self.world._try_pickup(s,'d')['text'])
            s.char['zen'] -= 1
            self.world._try_pickup(s,'d')
            self.assertIsNone(self.world._try_pickup(s,'d'))
        self.assertEqual(s.char['zen'],MAX_ZEN)

    def test_party(self):
        a,b,c = [self.player(1,n) for n in ('First','Second','Third')]
        command = self.world._handle_command
        command(a,'/party Second')
        command(c,'/party aceitar')
        self.assertEqual(c.party,[])
        command(b,'/party aceitar')
        self.assertEqual(a.party,[a.char['id'],b.char['id']])
        m = next(iter(self.world.monsters.values()))
        m.x,m.y,m.exp = 174,127,10
        with patch('world.config.EXP_RATE',1):
            self.world._share_exp(a,m)
            self.assertEqual([s.char['exp'] for s in (a,b,c)],[7,6,0])
            b.char.update(x=133,y=128)
            self.world._share_exp(a,m)
            self.assertEqual([s.char['exp'] for s in (a,b,c)],[17,6,0])
        self.world.remove_player(b.char['id'])
        self.assertFalse(a.party)

    def test_helper(self):
        a=self.player(1,'Helper')
        msg=dict(type='helper_save',pot=True,pick=False,skill=41,range=4)
        for field,value in [('range',9),('skill',215),('pick','true')]:
            self.assertEqual(self.world.handle_action(a,{**msg,field:value})['type'],'toast')
        self.world.handle_action(a,msg)
        cid=a.char['id']
        self.world.remove_player(cid)
        b=self.world.add_player(self.db.get_character(cid,1),None)
        self.assertEqual((b.helper_range,b.helper_skill,b.auto_pick,b.auto_pot),(4,41,False,True))

    def test_phantom(self):
        s=self.player(1,"Phantom")
        s.char.update(level=180,x=169,y=129)
        with patch('world.time.time',return_value=100):
            self.world.handle_action(s,dict(type='npc_interact',npcId=257))
            self.assertEqual((s.buff_attack,s.buff_defense,s.buff_until),(105,86,3700))
            s.char.update(level=221)
            self.assertEqual(self.world.handle_action(s,dict(type='npc_interact',npcId=257))['type'],'toast')

    def test_drop_tables(self):
        self.assertEqual(sum(map(len,COMBAT["drops"].values())),296)
        for rows in COMBAT["drops"].values():
            self.assertLessEqual(sum(r[0] for r in rows),1000000)
            for r in rows:
                self.assertIn(r[1],self.world.game_db["items"])
        spider=next(m for m in self.world.monsters.values() if m.monster_id==3)
        self.assertEqual((spider.attack_period,spider.stride,spider.wander),(1.8,2.5,2))
        with patch('world.random.randint',side_effect=[1,0,1000000]):
            self.assertEqual(self.world._roll_item_drop(spider),("1:0",0))
            self.assertEqual(self.world._roll_item_drop(spider),(None,0))

    def test_regular_catalog_casts_attack_area_buff_and_teleport(self):
        wizard = self.player(0, "CatalogW")
        self.assertGreater(len(self.world.game_db["skills"]), 100)
        self.assertNotIn(1, wizard.char["skills"])
        self.assertNotIn(20, wizard.char["skills"])
        wizard.char.update(level=77, ene=408, mp=800, x=173, y=127)
        wizard.ag = 200
        learned = self.world._sync_skills(wizard)
        self.assertIn("Poison", learned)
        self.assertIn("Hellfire", learned)
        self.assertNotIn(215, wizard.char["skills"])
        poison = self.world._known_skill(wizard, 1)
        hell = self.world._known_skill(wizard, 10)
        first, second = list(self.world.monsters.values())[:2]
        first.x, first.y, first.hp, first.defense = 176, 127, 5000, 0
        second.x, second.y, second.hp, second.defense = 177, 127, 5000, 0
        self.world.monsters = {first.id: first, second.id: second}
        stats = self.world.compute_stats(wizard)
        with patch("world.random.random", return_value=1):
            self.world._perform_player_attack(wizard, first, stats, poison, 100)
        self.assertLess(first.hp, 5000)
        self.assertEqual(second.hp, 5000)
        self.assertEqual(wizard.char["mp"], 800 - poison["mp"])
        with patch("world.random.random", return_value=1):
            self.world._perform_player_attack(wizard, first, stats, hell, 200)
        self.assertLess(second.hp, 5000)
        with patch("world.time.time", return_value=300):
            self.world.handle_action(wizard, {"type": "set_skill", "skillId": 16})
        self.assertGreater(wizard.buff_defense, 0)
        wizard.dir = 0
        wizard.char["mp"] = 500
        with patch("world.time.time", return_value=400), patch.object(self.world, "is_walkable", return_value=True):
            self.world.handle_action(wizard, {"type": "set_skill", "skillId": 6})
        self.assertEqual((int(wizard.char["x"]), int(wizard.char["y"])), (179, 127))
