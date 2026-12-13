"""Dữ liệu và luật trò chơi. Có thể chạy kiểm thử không cần Kivy."""
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODES = {'cards':'Từ vựng','quiz':'Chọn nghĩa','listen':'Luyện nghe',
         'spell':'Ghép chữ','read':'Đọc hiểu','grammar':'Mẫu câu'}

def load_lessons(root=ROOT):
    lessons = {}
    counts = {}
    for line in (root/'lessons.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'): continue
        grade, name, words, passage, translation, question, answer, wrong1, wrong2 = line.split('|')
        grade = int(grade)
        counts[grade] = counts.get(grade, 0)+1
        key = f'{grade}-{counts[grade]}'
        lessons[key] = dict(grade=grade, name=name, words=[tuple(w.split('=',1)) for w in words.split(';')],
            passage=passage, translation=translation, question=question, answer=answer, wrong=[wrong1,wrong2])
    for line in (root/'grammar.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'): continue
        grade, unit, tip, question, answer, wrong1, wrong2 = line.split('|')
        lessons[f'{grade}-{unit}']['grammar'] = dict(tip=tip, question=question, answer=answer, wrong=[wrong1,wrong2])
    return lessons

def audio_name(key, index):
    return f'{key}_{index}.ogg'

def shuffled(items, rng=random):
    result=list(items); rng.shuffle(result); return result

def make_questions(lesson, mode, rng=random):
    if mode in ('quiz','listen','spell'):
        result=[]
        words=lesson['words']
        for i in shuffled(range(len(words)),rng):
            en,vi=words[i]
            if mode=='spell':
                letters=list(re.sub(r'[^a-z]', '', en.lower()))
                mixed=shuffled(letters,rng)
                if mixed==letters and len(set(letters))>1:
                    j=next(j for j,c in enumerate(letters) if c!=letters[0]); mixed[0],mixed[j]=mixed[j],mixed[0]
                result.append(dict(prompt=vi, answer=''.join(letters), letters=mixed, display=en, index=i))
            else:
                col=1 if mode=='quiz' else 0
                answer=words[i][col]
                distractors=list(dict.fromkeys(w[col] for j,w in enumerate(words) if j!=i and w[col]!=answer))
                opts=shuffled([answer]+rng.sample(distractors,min(3,len(distractors))),rng)
                result.append(dict(prompt=en if mode=='quiz' else 'Nghe và chọn từ đúng', answer=answer, options=opts, index=i, display=f'{en} — {vi}'))
        return result
    if mode in ('read','grammar'):
        data=lesson if mode=='read' else lesson['grammar']
        return [dict(prompt=data['question'],answer=data['answer'],options=shuffled([data['answer']]+data['wrong'],rng),display=data['answer'])]
    raise ValueError(mode)

class Session:
    def __init__(self, questions):
        self.questions=questions; self.index=0; self.correct=0; self.answered=False; self.attempts=0
    @property
    def current(self): return self.questions[self.index]
    @property
    def total(self): return len(self.questions)
    def answer(self, value):
        if self.answered: return False
        self.attempts+=1
        if value != self.current['answer']: return False
        self.answered=True
        if self.attempts==1: self.correct+=1
        return True
    def reveal(self):
        if not self.answered:
            self.attempts+=1; self.answered=True
    def next(self):
        if not self.answered: return False
        self.index+=1; self.answered=False; self.attempts=0
        return True
    @property
    def finished(self): return self.index>=self.total

class Progress:
    def __init__(self,path):
        self.path=Path(path); self.data={}
        try:
            obj=json.loads(self.path.read_text(encoding='utf-8'))
            if isinstance(obj,dict):
                self.data={k:v for k,v in obj.items() if isinstance(v,dict) and type(v.get('best')) is int and 0<=v['best']<=3}
        except (OSError,ValueError): pass
    def record(self,key,mode,correct,total):
        if total <= 0 or not 0 <= correct <= total: raise ValueError('Invalid score')
        stars=0 if correct==0 else min(3,1+int(correct/total>=.5)+int(correct==total))
        tag=f'{key}:{mode}'
        old=self.data.get(tag,{}).get('best',0)
        updated=dict(self.data)
        updated[tag]={'best':max(old,stars)}
        self.path.parent.mkdir(parents=True,exist_ok=True)
        tmp=self.path.with_suffix('.tmp')
        tmp.write_text(json.dumps(updated,ensure_ascii=False),encoding='utf-8'); tmp.replace(self.path)
        self.data=updated
        return stars
    def completed(self,key,mode=None):
        return f'{key}:{mode}' in self.data if mode else sum(f'{key}:{m}' in self.data for m in MODES)
    def stars(self,grade=None):
        return sum(v['best'] for k,v in self.data.items() if grade is None or k.startswith(f'{grade}-'))
