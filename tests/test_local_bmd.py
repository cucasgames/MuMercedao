"""Checks for the supplied Season 22.1.1.0 T2 client and server pair."""
import json
import unittest
from tools import local_bmd as local


@unittest.skipUnless(local.LOCAL.exists(), "Requires the local S22 client")
class LocalTables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tables, cls.report = local.load()
        cls.db = json.loads((local.ROOT/'server/data/game_db.json').read_text(encoding='utf8'))
        cls.active,cls.items,cls.skills,cls.guide,cls.diff,cls.dialogues = local.catalog(cls.tables,cls.db)

    def test_source(self):
        self.assertEqual(len(self.report),65)
        self.assertEqual(len(self.tables),62)
        self.assertFalse(local.PRIVATE.intersection(self.tables))
        self.assertEqual(len(self.dialogues),2719)

    def test_broken_record(self):
        with self.assertRaises(ValueError):
            local.records('item',b'\x01\0\0\0'+bytes(711))
        with self.assertRaises(ValueError):
            local.records('questwords',bytes(6))

    def test_item_references(self):
        self.assertEqual(len(self.items),4897)
        self.assertEqual(len(self.tables['itemtooltiptext']),1452)
        items = {r['id']:r for r in self.items}
        self.assertEqual(items['0:1']['stats']['DamageMax'],7)
        self.assertIn('Pandora Pick',items['19:0']['lines'][0][0])
        self.assertEqual(items['19:0']['lines'][1][1],1)
        self.assertEqual(items['13:43']['seconds'],1800)
        self.assertNotIn('seconds',items['12:51'])
        self.assertNotIn('0:22',self.diff['additionalOption'])
        self.assertFalse(set(local.FIELDS).intersection(self.diff))

    def test_live(self):
        self.assertEqual(len(self.skills),592)
        self.assertEqual(self.active['skills']['22']['name'],'Cyclone')
        self.assertEqual(self.active['skills']['22']['stats']['Mana'],9)
        for t in ['skills','items']:
            self.assertEqual(set(self.active[t]),set(self.db[t]))
        self.assertEqual(self.active['skills']['61']['stats']['Mana'],25)
        self.assertEqual(self.db['skills']['61']['mp'],8)

    def test_artifacts(self):
        for file,output in [('local',self.active),('items',self.items),('skills',self.skills),
                            ('guide',self.guide),('dialogues',self.dialogues)]:
            text = (local.ROOT/'client/assets/data'/f's22-{file}.json').read_text(encoding='utf8')
            self.assertEqual(json.loads(text),output)
            self.assertNotRegex(text.lower(),r'password|serverinfo|https?://|\ufffd')
