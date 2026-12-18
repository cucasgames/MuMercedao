from pathlib import Path
import struct,json
import unittest
assets=Path(__file__).resolve().parents[1]/'client/assets'
base=assets/'models/player'
def readbone(p):
 b=p.read_bytes()
 meshes,bones,actions=struct.unpack_from('<3H',b,36);off=42
 refs=set()
 for m in range(meshes):
  v,n,t,f,_=struct.unpack_from('<5h',b,off)
  refs.update(struct.unpack_from('<h',b,off+10+16*i)[0] for i in range(v))
  off+=42+v*16+n*20+t*8+f*64
 frames=0
 for a in range(actions):
  count,lock=struct.unpack_from('<hB',b,off);off+=3+(count*12 if lock else 0);frames+=count
 names=[]
 for i in range(bones):
  dummy=b[off];off+=1
  if dummy:names.append(b'')
  else:
   names.append(b[off:off+32].split(b'\0')[0].lower());off+=34+24*frames
 return names,refs

class Players(unittest.TestCase):
    def test_all_classes(self):
        db=json.loads((assets/'data/game_db.json').read_text(encoding='utf8'))
        library=json.loads((assets/'data/player_library.json').read_text(encoding='utf8'))
        self.assertFalse(library['missingTextures'])
        self.assertEqual(set(library['files']),{p.relative_to(base).as_posix() for p in base.rglob('*.bmd')})
        self.assertEqual(len(db['classes']),16)
        names,_=readbone(base/'player.bmd')
        covered=set()
        for key,c in db['classes'].items():
            self.assertEqual(c['body'],int(key)+1)
            self.assertIn(c['body'],c['appearanceStages'])
            for stage in c['appearanceStages']:
                self.assertEqual(stage%100,c['body'])
                covered.add(stage)
                for part in ('helm','armor','pant','glove','boot'):
                    path=base/f'{part}class{stage:02d}.bmd'
                    bones,refs=readbone(path)
                    self.assertTrue(refs,path)
                    for i in refs:
                        self.assertGreaterEqual(i,0)
                        self.assertEqual(bones[i],names[i],path)
        self.assertEqual(sorted(covered),library['bodies'])

    def test_materials(self):
        from PIL import Image
        manifest=json.loads((assets/'textures/player_manifest.json').read_text(encoding='utf8'))
        for f in {v['file'] for v in manifest.values()}:
            with Image.open(assets/'textures/player'/f) as img:
                img.load()
