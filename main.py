"""English Happy Adventure V3.0 – giao diện chính và hành trình.
Các bài học cũ nằm trong core_ui.py; luật mở khóa nằm trong adventure.py.
"""
from pathlib import Path
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.animation import Animation
from kivy.utils import platform
from core_ui import (EnglishHappy, panel, label, button, column, card, row,
                     BG, INK, MUTED, BLUE, GREEN, RED, WHITE, PALE, GOLD, COLORS)
from content import ROOT, MODES, Progress, Session
from adventure import Journey, WORLDS

ART = ROOT/'assets'/'adventure'
BADGES = [('Mầm khám phá','Hoàn thành 3 chặng'),('Nhà phiêu lưu','Hoàn thành 6 chặng'),('Kho báu của vùng đất','Hoàn thành 10 chặng'),('Huy chương Anh ngữ','Đạt từ 2 sao ở thử thách cuối')]

class AdventureApp(EnglishHappy):
    def build(self):
        # Giữ dữ liệu V2.0 nguyên vẹn; nếu có, sao chép thành tích một lần.
        # Không gọi build của lớp cha vì cần khởi tạo Journey trước trang chủ.
        from kivy.uix.boxlayout import BoxLayout
        from content import load_lessons
        import shutil
        self.title='English Happy Adventure'
        Window.clearcolor=BG
        if platform not in ('android','ios'): Window.size=(420,780)
        self.lessons=load_lessons()
        folder=Path(self.user_data_dir)
        old=folder/'progress_v2.json'; new=folder/'progress_v3.json'
        if not new.exists() and old.is_file():
            try: shutil.copyfile(old,new)
            except OSError: pass
        self.progress=Progress(new)
        self.finals=Progress(folder/'adventure_review_v3.json')
        self.journey=Journey(self.lessons,self.progress,self.finals)
        self.illustrated=set((ROOT/'illustrated.txt').read_text(encoding='utf-8').splitlines())
        self.grade=1; self.key='1-1'; self.sound=None; self.back=None
        self.rootbox=BoxLayout(orientation='vertical',padding=dp(10),spacing=dp(7))
        Window.bind(on_keyboard=self.keyboard)
        self.home(); return self.rootbox

    def art(self,name,height):
        return Image(source=str(ART/f'{name}.png'),size_hint_y=None,height=dp(height),fit_mode='contain')

    def meter(self, count, total, color=GREEN):
        track=FloatLayout(size_hint_y=None,height=dp(12));panel(track,PALE,8)
        if count:
            bar=FloatLayout(size_hint=(min(1,count/total),1),pos_hint={'x':0,'y':0});panel(bar,color,8);track.add_widget(bar)
        return track

    def home(self):
        body=self.page('English Happy Adventure','Học tiếng Anh qua hành trình phiêu lưu')
        hero=card(); hero.add_widget(self.art('hero',210))
        hero.add_widget(label('Chào nhà thám hiểm!',25,BLUE,True,'center'))
        hero.add_widget(label('Cùng cú Happy khám phá 5 vùng đất và tìm kho báu tiếng Anh.',16,MUTED,False,'center'))
        hero.add_widget(label(f'{sum(self.journey.count(g) for g in WORLDS)}/50 chặng  •  {self.progress.stars()} sao',17,GOLD,True,'center'));body.add_widget(hero)
        for g,(name,story,_,_) in WORLDS.items():
            p=card(); p.add_widget(self.art(f'world_{g}',124))
            p.add_widget(label(f'Lớp {g}  |  {name}',21,COLORS[g-1],True))
            n=self.journey.count(g);p.add_widget(label(f'{n}/10 chặng  •  100 từ và cụm từ',15,MUTED))
            p.add_widget(self.meter(n,10,COLORS[g-1]))
            p.add_widget(button('Tiếp tục phiêu lưu' if n else 'Bắt đầu phiêu lưu',lambda g=g:self.units(g),COLORS[g-1]));body.add_widget(p)
        body.add_widget(button('Bộ sưu tập huy hiệu',self.achievements,PALE,BLUE,height=58))
        body.add_widget(label('Học ngoại tuyến • Không cần tài khoản',13,MUTED,False,'center'))

    def units(self,grade):
        self.grade=grade; name,story,_,stages=WORLDS[grade]; n=self.journey.count(grade)
        body=self.page(name,f'Lớp {grade} • Bản đồ phiêu lưu',self.home)
        p=card();p.add_widget(self.art(f'world_{grade}',132));p.add_widget(label(story,17,INK,True));p.add_widget(label(f'Đã khám phá {n}/10 chặng',16,GOLD,True));p.add_widget(self.meter(n,10,COLORS[grade-1]));body.add_widget(p)
        nxt=self.journey.next_key(grade)
        if nxt: body.add_widget(button('Đi đến nhiệm vụ tiếp theo',lambda k=nxt:self.unit(k),GREEN))
        else: body.add_widget(button('Đến thử thách kho báu',lambda:self.final_intro(grade),GREEN))
        body.add_widget(button('Kho từ vựng tự do',lambda:self.word_bank(grade),PALE,BLUE))
        body.add_widget(label('Đường tới kho báu',22,BLUE,True,'center'))
        # Mỗi khúc đường là một phần của bản đồ dọc, nút nằm xen kẽ hai bên.
        route=column(0,0);body.add_widget(route)
        for i,stage in enumerate(stages,1):
            key=f'{grade}-{i}'; done=self.journey.passed(key); opened=self.journey.unlocked(key)
            tile=FloatLayout(size_hint_y=None,height=dp(145))
            img=Image(source=str(ART/f'tile_{grade}_{i%2}.png'),fit_mode='fill',size_hint=(1,1),pos_hint={'x':0,'y':0});tile.add_widget(img)
            left=i%2==1
            b=button(f'{i}\n'+('Xong' if done else 'Đi!' if opened else 'Khóa'),lambda k=key:self.unit(k),GREEN if done else COLORS[grade-1] if opened else (.39,.45,.52,1),size=16,height=75)
            b.size_hint=(.24,.52);b.pos_hint={'x':.05 if left else .71,'center_y':.50};tile.add_widget(b)
            info=panel(column(1,8),WHITE,15);info.size_hint=(.62,None);info.pos_hint={'x':.34 if left else .04,'center_y':.5}
            info.add_widget(label(stage,17,INK,True));info.add_widget(label(self.lessons[key]['name'],14,MUTED))
            info.add_widget(label('Đã vượt chặng' if done else 'Sẵn sàng khám phá' if opened else 'Hoàn thành chặng trước',13,GREEN if done else BLUE if opened else MUTED,True))
            tile.add_widget(info);route.add_widget(tile)
        p=card();p.add_widget(self.art('chest',135));p.add_widget(label('Kho báu cuối hành trình',22,GOLD,True,'center'));p.add_widget(label('10 câu ôn tập từ 10 chủ đề',16,MUTED,False,'center'))
        p.add_widget(button('Mở thử thách' if self.journey.final_ready(grade) else 'Kho báu đang khóa',lambda:self.final_intro(grade),COLORS[grade-1]));body.add_widget(p)
        body.add_widget(button('Xem huy hiệu của vùng đất',lambda:self.achievements(grade),PALE,BLUE))

    def unit(self,key):
        self.key=key; grade,stage=map(int,key.split('-'));self.grade=grade
        if not self.journey.unlocked(key):
            body=self.page('Chặng chưa mở','Mỗi bước nhỏ đưa em gần hơn tới kho báu.',lambda:self.units(grade))
            body.add_widget(self.art('chest',160));body.add_widget(label('Hãy hoàn thành những chặng trước nhé!',21,BLUE,True,'center'))
            body.add_widget(button('Đến chặng đang mở',lambda:self.unit(self.journey.next_key(grade)),GREEN));return
        l=self.lessons[key]; name=WORLDS[grade][3][stage-1]
        body=self.page(name,f'Chặng {stage}/10 • {l["name"]}',lambda:self.units(grade))
        p=card();p.add_widget(Image(source=str(ROOT/'assets'/'banners'/f'{key}.png'),size_hint_y=None,height=dp(142),fit_mode='contain'))
        p.add_widget(label(f'Nhiệm vụ: khám phá 10 từ về {l["name"].lower()} và chứng minh em đã nhớ chúng.',18,INK,True))
        cards=self.journey.best(key,'cards')>0; practiced=max(self.journey.best(key,'quiz'),self.journey.best(key,'listen'))>=2
        p.add_widget(label(('Đã xong' if cards else 'Chưa xong')+'  |  Xem hết 10 thẻ từ',16,GREEN if cards else MUTED))
        p.add_widget(label(('Đã xong' if practiced else 'Chưa xong')+'  |  Đạt 2 sao ở Chọn nghĩa hoặc Luyện nghe',16,GREEN if practiced else MUTED))
        p.add_widget(self.meter(int(cards)+int(practiced),2))
        if self.journey.passed(key):p.add_widget(button('Chặng đã hoàn thành! Về bản đồ',lambda:self.units(grade),GREEN))
        body.add_widget(p)
        for mode,title in MODES.items():
            stars=self.journey.best(key,mode);p=card();p.add_widget(label(f'{title}  •  {stars}/3 sao',19,INK,True))
            p.add_widget(button('Học lại' if self.progress.completed(key,mode) else 'Bắt đầu',lambda m=mode:self.start(m),GREEN if mode=='cards' else BLUE));body.add_widget(p)

    def finish(self,correct,total):
        was=self.journey.passed(self.key);grade=int(self.key.split('-')[0]); old=self.journey.count(grade)
        try: stars=self.progress.record(self.key,self.mode,correct,total);error=False
        except OSError: stars=0;error=True
        passed=self.journey.passed(self.key);now=self.journey.count(grade)
        body=self.page('Nhiệm vụ hoàn thành!','Mỗi lần luyện tập là một bước tiến.',lambda:self.unit(self.key))
        p=card(); art=self.art('chest' if passed and not was else 'celebrate',180);art.opacity=.35;p.add_widget(art)
        Animation(opacity=1,duration=.35).start(art)
        p.add_widget(label(f'{stars}/3 sao',37,GOLD,True,'center'))
        p.add_widget(label('Đã xem hết thẻ từ' if self.mode=='cards' else f'{correct}/{total} câu đúng ngay lần đầu',19,INK,True,'center'))
        if passed and not was: p.add_widget(label('Tuyệt vời! Em đã vượt chặng và tiến gần kho báu!',20,GREEN,True,'center'))
        for threshold,(title,_) in zip((3,6,10),BADGES):
            if old<threshold<=now:p.add_widget(label('Huy hiệu mới: '+title,18,GOLD,True,'center'))
        if error:p.add_widget(label('Không lưu được kết quả trên thiết bị. Hãy thử lại.',15,RED))
        body.add_widget(p)
        body.add_widget(button('Về bản đồ phiêu lưu',lambda:self.units(grade),GREEN))
        body.add_widget(button('Chọn nhiệm vụ khác',lambda:self.unit(self.key),PALE,BLUE))
        body.add_widget(button('Luyện tập lại',lambda:self.start(self.mode),PALE,BLUE))

    def final_intro(self,grade):
        self.grade=grade; ready=self.journey.final_ready(grade);body=self.page('Thử thách kho báu',WORLDS[grade][0],lambda:self.units(grade))
        p=card();p.add_widget(self.art('chest',200));p.add_widget(label('10 câu hỏi bí mật',24,GOLD,True,'center'))
        p.add_widget(label('Ôn tập từ vựng và nghe tiếng Anh của cả 10 chặng. Đúng ít nhất 5 câu ngay lần đầu để nhận huy chương.',17,INK));body.add_widget(p)
        if ready:
            body.add_widget(label(f'Kỷ lục: {self.journey.final_best(grade)}/3 sao',18,GOLD,True,'center'))
            body.add_widget(button('Bắt đầu thử thách',lambda:self.start_final(grade),GREEN))
        else:body.add_widget(label(f'Cần hoàn thành 10 chặng. Hiện có {self.journey.count(grade)}/10.',18,MUTED,True,'center'))
    def start_final(self,grade):
        if not self.journey.final_ready(grade):return self.final_intro(grade)
        self.review_grade=grade;self.review=Session(self.journey.review_questions(grade));self.final_question()
    def final_question(self):
        s=self.review;q=s.current;self.key=q['key']
        body=self.page('Thử thách kho báu',f'Câu {s.index+1}/{s.total} • Đúng lần đầu: {s.correct}',lambda:self.final_intro(self.review_grade))
        body.add_widget(self.meter(s.index,s.total));p=card();p.add_widget(label(q['prompt'],25,BLUE,True,'center'))
        if q['mode']=='listen':
            status=label('Nghe rồi chọn từ đúng.',15,MUTED,False,'center');p.add_widget(button('Nghe tiếng Anh',lambda:self.play(q['index'],status),GREEN));p.add_widget(status)
        else:p.add_widget(label('Chọn nghĩa tiếng Việt.',16,MUTED,False,'center'))
        body.add_widget(p);self.final_buttons=[]
        for a in q['options']:
            b=button(a,lambda a=a:self.final_answer(a),PALE,INK,height=56);body.add_widget(b);self.final_buttons.append(b)
        self.final_feedback=label('Em có thể thử lại nếu chưa đúng.',17,MUTED,True,'center');body.add_widget(self.final_feedback)
        self.final_reveal=button('Xem đáp án',self.reveal_final,PALE,BLUE);body.add_widget(self.final_reveal)
        self.final_next=button('Tiếp tục',self.advance_final,GREEN);self.final_next.disabled=True;self.final_next.opacity=.5;body.add_widget(self.final_next)
    def final_answer(self,value):
        if self.review.answered:return
        if self.review.answer(value):self.lock_final('Chính xác! '+self.review.current['display'],GREEN)
        else:self.final_feedback.text='Chưa đúng. Em thử lại nhé!';self.final_feedback.color=RED
    def reveal_final(self):
        self.review.reveal();self.lock_final('Đáp án: '+self.review.current['display'],BLUE)
    def lock_final(self,msg,color):
        self.final_feedback.text=msg;self.final_feedback.color=color
        for b in self.final_buttons:b.disabled=True
        self.final_reveal.disabled=True;self.final_next.disabled=False;self.final_next.opacity=1
    def advance_final(self):
        if not self.review.next():return
        if not self.review.finished:return self.final_question()
        g=self.review_grade;old=self.journey.final_best(g)
        try: stars=self.finals.record(f'{g}-final','review',self.review.correct,self.review.total);error=False
        except OSError:stars=0;error=True
        body=self.page('Kết quả thử thách',WORLDS[g][0],lambda:self.units(g));p=card();p.add_widget(self.art('medal' if stars>=2 else 'celebrate',200))
        p.add_widget(label(f'{stars}/3 sao',36,GOLD,True,'center'));p.add_widget(label(f'{self.review.correct}/10 câu đúng lần đầu',19,INK,True,'center'))
        p.add_widget(label(('Huy chương mới: ' if old<2 else 'Huy chương: ')+WORLDS[g][2] if stars>=2 else 'Cố lên! Em hãy luyện lại những từ chưa nhớ.',19,GREEN,True,'center'))
        if error:p.add_widget(label('Chưa lưu được kết quả.',15,RED))
        body.add_widget(p);body.add_widget(button('Về bản đồ',lambda:self.units(g),GREEN));body.add_widget(button('Thử lại',lambda:self.start_final(g),PALE,BLUE))
    def achievements(self,grade=None):
        body=self.page('Bộ sưu tập huy hiệu','Phần thưởng cho những nỗ lực của em.',lambda:self.units(grade) if grade else self.home())
        p=card();p.add_widget(self.art('medal',130));p.add_widget(label(f'{sum(sum(self.journey.badges(g)) for g in WORLDS)}/20 huy hiệu',27,GOLD,True,'center'));p.add_widget(label(f'{self.progress.stars()}/900 sao học tập • {sum(self.journey.final_best(g) for g in WORLDS)}/15 sao thử thách',16,MUTED,False,'center'));body.add_widget(p)
        for g in ([grade] if grade else WORLDS):
            p=card();p.add_widget(label(f'Lớp {g} | {WORLDS[g][0]}',21,COLORS[g-1],True));p.add_widget(self.meter(self.journey.count(g),10,COLORS[g-1]))
            for i,((name,desc),earned) in enumerate(zip(BADGES,self.journey.badges(g))):
                r=row(70);im=Image(source=str(ART/f'badge_{i+1}.png'),size_hint_x=None,width=dp(62),opacity=1 if earned else .32);r.add_widget(im)
                r.add_widget(label(f'{name}\n'+('Đã nhận!' if earned else desc),15,GREEN if earned else MUTED,True));p.add_widget(r)
            p.add_widget(button('Về vùng đất',lambda g=g:self.units(g),COLORS[g-1]));body.add_widget(p)

if __name__=='__main__': AdventureApp().run()
