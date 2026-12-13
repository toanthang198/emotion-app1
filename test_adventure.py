import random, tempfile, unittest
from pathlib import Path
from adventure import Journey, WORLDS
from content import load_lessons, Progress, Session, ROOT

class AdventureTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.p=Progress(Path(self.tmp.name)/'p.json');self.f=Progress(Path(self.tmp.name)/'f.json');self.j=Journey(load_lessons(),self.p,self.f)
    def pass_stage(self,key):
        self.p.record(key,'cards',1,1);self.p.record(key,'quiz',5,10)
    def test_first_stage_all_grades(self):
        for g in WORLDS:
            self.assertEqual(len(WORLDS[g][3]),10);self.assertTrue(self.j.unlocked(f'{g}-1'));self.assertFalse(self.j.unlocked(f'{g}-2'));self.assertFalse(self.j.final_ready(g));self.assertEqual(self.j.next_key(g),f'{g}-1')
    def test_gate(self):
        self.p.record('1-1','cards',1,1);self.p.record('1-1','quiz',4,10);self.assertFalse(self.j.passed('1-1'))
        self.p.record('1-1','listen',5,10);self.assertTrue(self.j.passed('1-1'));self.assertTrue(self.j.unlocked('1-2'));self.assertFalse(self.j.unlocked('1-3'));self.assertEqual(self.j.next_key(1),'1-2')
    def test_badges(self):
        for n in range(1,11):
            self.pass_stage(f'1-{n}');self.assertEqual(self.j.badges(1),[n>=3,n>=6,n>=10,False])
        self.assertTrue(self.j.final_ready(1));self.assertIsNone(self.j.next_key(1));self.f.record('1-final','review',4,10);self.assertFalse(self.j.badges(1)[3]);self.f.record('1-final','review',5,10);self.assertTrue(self.j.badges(1)[3]);self.assertEqual(self.j.count(2),0)
    def test_reviews(self):
        for g in WORLDS:
            q=self.j.review_questions(g,random.Random(42));self.assertEqual(len(q),10);self.assertEqual({x['key'] for x in q},{f'{g}-{i}' for i in range(1,11)});self.assertEqual(sum(x['mode']=='listen' for x in q),5)
            s=Session(q)
            for item in q:self.assertTrue(s.answer(item['answer']));self.assertTrue(s.next())
            self.assertTrue(s.finished);self.assertEqual(s.correct,10)
    def test_reload(self):
        self.pass_stage('3-1');self.f.record('3-final','review',8,10);j=Journey(load_lessons(),Progress(self.p.path),Progress(self.f.path));self.assertTrue(j.unlocked('3-2'));self.assertEqual(j.final_best(3),2);self.assertFalse(j.badges(3)[3])
    def test_art(self):
        from PIL import Image
        for name in ['hero','chest','celebrate','medal']+[f'world_{g}' for g in WORLDS]+[f'tile_{g}_{p}' for g in WORLDS for p in range(2)]+[f'badge_{i}' for i in range(1,5)]:
            with Image.open(ROOT/'assets'/'adventure'/f'{name}.png') as im:im.verify()

if __name__=='__main__':unittest.main()
