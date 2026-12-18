import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'server'))
from world import GameWorld


class ClientPath(unittest.TestCase):
    def setUp(self):
        self.world = GameWorld.__new__(GameWorld)
        self.world.is_walkable = lambda x,y: 0 <= x < 100 and 0 <= y < 100

    def test_diagonal_and_straight(self):
        path = self.world.find_path(0, 0, 8, 5)
        self.assertEqual(path[-1], (8,5))
        steps = list(zip([(0,0)] + path, path))
        self.assertEqual(sum(7 if x != a and y != b else 5 for (x,y),(a,b) in steps), 50)

    def test_wall(self):
        self.world.is_walkable = lambda x,y: 0 <= x < 8 and 0 <= y < 8 and (x != 3 or y == 6)
        path = self.world.find_path(1, 1, 5, 1)
        self.assertIn((3,6), path)
        self.assertEqual(path[-1], (5,1))
        self.assertTrue(all(self.world.is_walkable(*pt) for pt in path))

    def test_bounds(self):
        self.assertEqual(self.world.find_path(7,7,7,7), [])
        self.assertEqual(len(self.world.find_path(0,0,90,90)),48)
        self.assertEqual(self.world.find_path(0,0,90,90,max_nodes=1),[])
