import json
import unittest
from pathlib import Path

from PIL import Image

ASSETS = Path(__file__).resolve().parents[1] / 'client/assets'


class EffectLibrary(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.library = json.loads((ASSETS/'data/effect_library.json').read_bytes())
        cls.textures = json.loads((ASSETS/'textures/effect_manifest.json').read_bytes())

    def test_models(self):
        root = ASSETS/'models/effect'
        models = self.library['models']
        self.assertEqual(len(models),333)
        self.assertEqual(sum(bool(m['meshes']) for m in models.values()),324)
        self.assertEqual(set(models),{f.relative_to(root).as_posix() for f in root.rglob('*.bmd')})
        for name,m in models.items():
            self.assertEqual((root/name).read_bytes()[:3],b'BMD')
            self.assertFalse(set(m['textures']).difference(self.textures))

    def test_presets(self):
        def check(node):
            key = Path(node['Texture'].replace(chr(92),'/')).name.lower()
            key = key.replace('.ozj','.jpg').replace('.ozt','.tga')
            self.assertEqual(node['webTexture'],self.textures[key]['file'])
            for child in node.get('Children') or []:
                check(child)
        self.assertEqual(len(self.library['presets']),373)
        for name,meta in self.library['presets'].items():
            node = json.loads((ASSETS/'data/effect'/name).with_suffix('.json').read_bytes())
            self.assertEqual(meta,{key:node[key] for key in meta})
            check(node)

    def test_textures(self):
        files = {m['file'] for m in self.textures.values()}
        self.assertEqual(len(files),860)
        for name in files:
            with Image.open(ASSETS/'textures/effect'/name) as im:
                im.load()
