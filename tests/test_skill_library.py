import json
import unittest
from pathlib import Path

from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / 'client/assets'


class SkillLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.library = json.loads((ASSETS/'data/skill_library.json').read_text(encoding='utf8'))
        cls.textures = json.loads((ASSETS/'textures/skill_manifest.json').read_text(encoding='utf8'))

    def test_catalog(self):
        models = self.library['models']
        root = ASSETS/'models/skill'
        self.assertEqual(set(models), {p.relative_to(root).as_posix() for p in root.rglob('*.bmd')})
        self.assertNotIn('skill.bmd',models)
        self.assertEqual(len(self.library['legacy']),35)
        self.assertEqual(len(models),249)
        self.assertEqual(sum(m['meshes']>0 for m in models.values()),237)
        for path,record in models.items():
            with (root/path).open('rb') as f:
                self.assertEqual(f.read(4),b'BMD\x0a',path)
            self.assertFalse(set(record['textures'])-set(self.textures),path)

    def test_images(self):
        for file in {entry['file'] for entry in self.textures.values()}:
            with Image.open(ASSETS/'textures/skill'/file) as image:
                image.load()
        with Image.open(ASSETS/'textures/skill/icons.jpg') as atlas:
            self.assertEqual(atlas.size,(512,512))
            db = json.loads((ASSETS/'data/game_db.json').read_text(encoding='utf8'))
            for sid,skill in db['skills'].items():
                icon = self.library['icons'][sid]
                self.assertEqual(skill['iconNumber'],icon)
                self.assertTrue(0<icon<450)
                x,y = icon%25*20,icon//25*28
                self.assertGreater(atlas.crop((x,y,x+20,y+28)).convert('HSV').getchannel('S').getextrema()[1],80,sid)

    def test_cast_assets(self):
        models = self.library['models']
        self.assertEqual(models['chain_lightning_ani.bmd']['frames'],10)
        self.assertGreater(models['arrow01.bmd']['meshes'],0)
        self.assertNotEqual(self.textures['fury.jpg']['file'],self.textures['fury.tga']['file'])
