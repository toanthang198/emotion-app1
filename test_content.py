import random, tempfile, unittest
from pathlib import Path
from content import *

class Tests(unittest.TestCase):
    def setUp(self):self.lessons=load_lessons()
    def test_content(self):
        self.assertEqual(len(self.lessons),50)
        for g in range(1,6):self.assertEqual(sum(l['grade']==g for l in self.lessons.values()),10)
        for g in range(1,6):
            self.assertEqual(len({en.lower() for l in self.lessons.values() if l['grade']==g for en,vi in l['words']}),100)
        for key,l in self.lessons.items():
            self.assertTrue((ROOT/'assets'/'banners'/f'{key}.png').is_file())
            for i in range(10): self.assertTrue((ROOT/'assets'/'pictures'/f'{key}_{i}.png').is_file())
            self.assertEqual(len(l['words']),10)
            self.assertEqual(len(set(l['words'])),10)
            self.assertIn('grammar',l)
            for i in [*range(10),'read']:
                p=ROOT/'assets'/'audio'/audio_name(key,i)
                self.assertEqual(p.read_bytes()[:4],b'OggS')
    def test_questions(self):
        for l in self.lessons.values():
            for mode in ('quiz','listen','spell','read','grammar'):
                qs=make_questions(l,mode,random.Random(123))
                self.assertEqual(len(qs),10 if mode in ('quiz','listen','spell') else 1)
                for q in qs:
                    if mode=='spell':self.assertEqual(sorted(q['letters']),sorted(q['answer']))
                    else:
                        self.assertEqual(q['options'].count(q['answer']),1)
                        self.assertEqual(len(q['options']),len(set(q['options'])))
    def test_session(self):
        s=Session([{'answer':'a'},{'answer':'b'},{'answer':'c'}])
        self.assertFalse(s.next());self.assertFalse(s.answer('x'));self.assertTrue(s.answer('a'))
        self.assertFalse(s.answer('a'));self.assertEqual(s.correct,0);self.assertTrue(s.next())
        self.assertTrue(s.answer('b'));self.assertEqual(s.correct,1);s.next();s.reveal();s.next();self.assertTrue(s.finished)
    def test_progress(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'progress.json'; store=Progress(p)
            self.assertEqual(store.record('1-1','quiz',0,6),0)
            self.assertEqual(store.record('1-1','quiz',2,6),1)
            self.assertEqual(store.record('1-1','quiz',3,6),2)
            self.assertEqual(store.record('1-1','quiz',6,6),3)
            store.record('1-1','quiz',0,6);store.record('2-1','cards',1,1)
            reloaded=Progress(p);self.assertEqual(reloaded.stars(),6);self.assertEqual(reloaded.stars(1),3);self.assertEqual(reloaded.completed('1-1'),1)
            p.write_text('bad');self.assertEqual(Progress(p).stars(),0)
if __name__=='__main__':unittest.main()
