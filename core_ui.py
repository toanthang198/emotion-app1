"""English Happy: giao diện Kivy. Dữ liệu bài học nằm trong hai file .txt."""
from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.core.text import LabelBase
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp, sp
from kivy.utils import platform
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from content import ROOT, MODES, load_lessons, audio_name, make_questions, Session, Progress

BG=(.95,.97,1,1); INK=(.10,.19,.31,1); MUTED=(.31,.39,.50,1)
BLUE=(.14,.34,.72,1); GREEN=(.08,.48,.34,1); RED=(.72,.16,.22,1)
WHITE=(1,1,1,1); PALE=(.88,.93,1,1); GOLD=(.63,.36,.04,1)
COLORS=[(.13,.43,.76,1),(.08,.48,.38,1),(.40,.29,.68,1),(.68,.32,.12,1),(.57,.24,.46,1)]
# Dùng font hệ thống nếu có, không cần phân phối file font trong dự án.
FONT='Roboto'
for normal,bold in [
    ('C:/Windows/Fonts/arial.ttf','C:/Windows/Fonts/arialbd.ttf'),
    ('/system/fonts/Roboto-Regular.ttf','/system/fonts/Roboto-Bold.ttf'),
    ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
]:
    if Path(normal).is_file() and Path(bold).is_file():
        LabelBase.register(name='EnglishHappyFont',fn_regular=normal,fn_bold=bold)
        FONT='EnglishHappyFont'; break
MODE_HINT={'cards':'Xem từ, nghe và đọc theo','quiz':'Chọn nghĩa tiếng Việt','listen':'Nghe và tìm từ tiếng Anh','spell':'Chạm chữ cái để tạo từ','read':'Đọc đoạn văn và trả lời','grammar':'Học mẫu câu và điền từ'}

# Các hàm nhỏ để tạo giao diện, dễ thay đổi màu và kích thước.
def panel(widget, color=WHITE, radius=18):
    with widget.canvas.before:
        Color(*color); rect=RoundedRectangle(pos=widget.pos,size=widget.size,radius=[dp(radius)])
    def update(*_): rect.pos=widget.pos; rect.size=widget.size
    widget.bind(pos=update,size=update)
    return widget

def label(text,size=17,color=INK,bold=False,align='left'):
    w=Label(text=text,font_name=FONT,font_size=sp(size),color=color,bold=bold,halign=align,valign='middle',size_hint_y=None)
    def wrap(*_): w.text_size=(max(dp(10),w.width-dp(8)),None)
    def height(*_): w.height=max(dp(32),w.texture_size[1]+dp(12))
    w.bind(width=wrap,texture_size=height); wrap(); height(); return w

def button(text, action, color=BLUE, fg=WHITE, size=17, height=54):
    w=Button(text=text,font_name=FONT,font_size=sp(size),bold=True,color=fg,background_normal='',background_down='',background_disabled_normal='',background_disabled_down='',background_color=(0,0,0,0),size_hint_y=None,height=dp(height),halign='center',valign='middle')
    panel(w,color,14)
    w.bind(size=lambda b,s:setattr(b,'text_size',(max(dp(10),s[0]-dp(12)),s[1]-dp(8))))
    w.bind(on_release=lambda *_:action()); return w

def column(spacing=10,padding=0):
    w=BoxLayout(orientation='vertical',spacing=dp(spacing),padding=dp(padding),size_hint_y=None)
    w.bind(minimum_height=w.setter('height')); return w

def card(): return panel(column(6,12))

def row(height=50): return BoxLayout(spacing=dp(8),size_hint_y=None,height=dp(height))

class EnglishHappy(App):
    def build(self):
        self.title='English Happy'
        Window.clearcolor=BG
        if platform not in ('android','ios'): Window.size=(420,740)
        self.lessons=load_lessons(); self.progress=Progress(Path(self.user_data_dir)/'progress_v2.json')
        self.illustrated=set((ROOT/'illustrated.txt').read_text(encoding='utf-8').splitlines())
        self.grade=1; self.key='1-1'; self.sound=None; self.back=None
        self.rootbox=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8))
        Window.bind(on_keyboard=self.keyboard)
        self.home(); return self.rootbox
    def keyboard(self,window,key,*args):
        if key==27 and self.back:
            self.back(); return True
        return False
    def stop_audio(self):
        if self.sound: self.sound.stop(); self.sound.unload(); self.sound=None
    def on_stop(self): self.stop_audio()
    def on_pause(self): self.stop_audio(); return True
    def play(self,index,status=None):
        self.stop_audio()
        self.sound=SoundLoader.load(str(ROOT/'assets'/'audio'/audio_name(self.key,index)))
        if self.sound:
            self.sound.play()
            if status is not None: status.text='Đang phát âm thanh...'
        elif status is not None: status.text='Không phát được âm thanh trên thiết bị này.'
    def page(self,title,subtitle='',back=None):
        self.stop_audio(); self.back=back; self.rootbox.clear_widgets()
        top=row(52)
        if back:
            b=button('Trở về',back,PALE,BLUE,14,52); b.size_hint_x=None; b.width=dp(86); top.add_widget(b)
        top.add_widget(label(title,23,INK,True))
        self.rootbox.add_widget(top)
        if subtitle: self.rootbox.add_widget(label(subtitle,14,MUTED))
        scroll=ScrollView(do_scroll_x=False,bar_width=dp(4)); self.body=column(10,2)
        scroll.add_widget(self.body); self.rootbox.add_widget(scroll)
        return self.body
    def home(self):
        body=self.page('English Happy','Vui học tiếng Anh mỗi ngày')
        hero=card(); logo=Image(source=str(ROOT/'assets'/'hero.png'),size_hint_y=None,height=dp(174)); hero.add_widget(logo)
        hero.add_widget(label('Hello, my friend!',28,BLUE,True,'center'))
        hero.add_widget(label('Chọn lớp của em để bắt đầu học nhé!',17,MUTED,False,'center')); body.add_widget(hero)
        for g in range(1,6):
            done=sum(self.progress.completed(k) for k,l in self.lessons.items() if l['grade']==g)
            body.add_widget(button(f'Lớp {g}  •  {done}/{self.grade_total(g)} hoạt động',lambda g=g:self.units(g),COLORS[g-1],height=58))
        body.add_widget(button(f'Thành tích của em  •  {self.progress.stars()} sao',self.achievements,PALE,BLUE,height=58))
        body.add_widget(label('Không quảng cáo • Học ngoại tuyến',13,MUTED,False,'center'))
    def grade_total(self,grade):
        return sum(len(MODES) for l in self.lessons.values() if l['grade']==grade)
    def units(self,grade):
        self.grade=grade; body=self.page(f'Tiếng Anh lớp {grade}','100 từ và cụm từ • 10 chủ đề',self.home)
        body.add_widget(button('Kho từ vựng của lớp',lambda:self.word_bank(grade),GREEN,height=56))
        for key,lesson in self.lessons.items():
            if lesson['grade']!=grade: continue
            p=card(); p.add_widget(Image(source=str(ROOT/'assets'/'banners'/f'{key}.png'),size_hint_y=None,height=dp(116))); p.add_widget(label(f'Bài {key.split("-")[1]}  |  {lesson["name"]}',20,INK,True))
            p.add_widget(label(f'10 từ • {self.progress.completed(key)}/{len(MODES)} hoạt động',14,MUTED))
            p.add_widget(button('Bắt đầu học',lambda k=key:self.unit(k),COLORS[grade-1])); body.add_widget(p)
    def word_bank(self,grade):
        body=self.page(f'Kho từ vựng lớp {grade}','Chạm từ để mở thẻ học và nghe phát âm.',lambda:self.units(grade))
        search=TextInput(hint_text='Tìm từ Anh hoặc Việt',font_name=FONT,font_size=sp(17),multiline=False,size_hint_y=None,height=dp(52),padding=[dp(12),dp(12)])
        body.add_widget(search); results=column(7,0);body.add_widget(results)
        def refresh(*_):
            results.clear_widgets();q=search.text.strip().casefold();found=0
            for key,l in self.lessons.items():
                if l['grade']!=grade: continue
                for i,(en,vi) in enumerate(l['words']):
                    if q and q not in en.casefold() and q not in vi.casefold(): continue
                    found+=1; p=row(65)
                    p.add_widget(Image(source=str(ROOT/'assets'/'pictures'/f'{key}_{i}.png'),size_hint_x=None,width=dp(78)))
                    p.add_widget(button(f'{en} — {vi}',lambda k=key,j=i:self.open_word(k,j),WHITE,INK,16,65));results.add_widget(p)
            if not found:results.add_widget(label('Không tìm thấy từ này.',17,MUTED))
        search.bind(text=refresh);refresh()
    def open_word(self,key,index):
        self.key=key;self.lesson=self.lessons[key];self.mode='cards';self.card_index=index;self.from_bank=True;self.flashcard()
    def unit(self,key):
        self.key=key; l=self.lessons[key]; body=self.page(l['name'],f'Lớp {l["grade"]} • Bài {key.split("-")[1]}',lambda:self.units(l['grade']))
        body.add_widget(Image(source=str(ROOT/'assets'/'banners'/f'{key}.png'),size_hint_y=None,height=dp(140)))
        for mode,name in MODES.items():
            p=card(); tag='Đã học' if self.progress.completed(key,mode) else 'Chưa học'
            p.add_widget(label(f'{name}  |  {tag}',19,INK,True)); p.add_widget(label(MODE_HINT[mode],14,MUTED))
            p.add_widget(button('Mở bài',lambda m=mode:self.start(m),GREEN if mode=='cards' else BLUE)); body.add_widget(p)
    def start(self,mode):
        self.mode=mode; self.lesson=self.lessons[self.key]; self.card_index=0; self.from_bank=False
        if mode=='cards': self.flashcard(); return
        self.session=Session(make_questions(self.lesson,mode)); self.question()
    def flashcard(self):
        en,vi=self.lesson['words'][self.card_index]; n=len(self.lesson['words'])
        body=self.page('Học từ vựng',f'{self.card_index+1}/{n} • {self.lesson["name"]}',lambda:self.word_bank(self.lesson['grade']) if self.from_bank else self.unit(self.key))
        p=card(); img=ROOT/'assets'/'pictures'/f'{self.key}_{self.card_index}.png'
        if img.exists(): p.add_widget(Image(source=str(img),size_hint_y=None,height=dp(220)))
        if f'{self.key}_{self.card_index}' not in self.illustrated: p.add_widget(label('Hình trang trí • Học nghĩa ở bên dưới',12,MUTED,False,'center'))
        p.add_widget(label(en,32,BLUE,True,'center')); p.add_widget(label(vi,22,INK,False,'center'))
        status=label('Nghe và đọc lại từ tiếng Anh.',15,MUTED,False,'center')
        p.add_widget(button('Nghe phát âm',lambda:self.play(self.card_index,status),GREEN)); p.add_widget(status); body.add_widget(p)
        nav=row(58)
        if self.card_index>0: nav.add_widget(button('Từ trước',self.previous_card,PALE,BLUE,height=58))
        nav.add_widget(button('Từ tiếp theo' if self.card_index<n-1 else ('Về kho từ' if self.from_bank else 'Hoàn thành'),self.next_card,height=58)); body.add_widget(nav)
    def previous_card(self): self.card_index-=1; self.flashcard()
    def next_card(self):
        if self.card_index+1==len(self.lesson['words']):
            if self.from_bank: self.word_bank(self.lesson['grade'])
            else: self.finish(1,1)
            return
        self.card_index+=1; self.flashcard()
    def question(self):
        s=self.session; q=s.current; body=self.page(MODES[self.mode],f'Câu {s.index+1}/{s.total} • Đúng lần đầu: {s.correct}',lambda:self.unit(self.key))
        p=card()
        if self.mode=='read':
            p.add_widget(label(self.lesson['passage'],21,INK,True))
            p.add_widget(button('Nghe đoạn văn',lambda:self.play('read',self.audio_status),GREEN))
            self.audio_status=label('',14,MUTED); p.add_widget(self.audio_status)
            self.translation=label('',16,MUTED); p.add_widget(self.translation)
            p.add_widget(button('Xem nghĩa tiếng Việt',lambda:setattr(self.translation,'text',self.lesson['translation']),PALE,BLUE))
        elif self.mode=='grammar': p.add_widget(label(self.lesson['grammar']['tip'],17,GREEN))
        elif self.mode=='quiz':
            img=ROOT/'assets'/'pictures'/f'{self.key}_{q["index"]}.png'
            if img.exists() and f'{self.key}_{q["index"]}' in self.illustrated: p.add_widget(Image(source=str(img),size_hint_y=None,height=dp(145)))
            p.add_widget(label('Từ này có nghĩa là gì?',15,MUTED))
        elif self.mode=='spell': p.add_widget(label('Ghép chữ theo nghĩa tiếng Việt. Bỏ dấu cách, gạch nối và dấu nháy khi ghép.',15,MUTED))
        p.add_widget(label(q['prompt'],25,BLUE,True,'center'))
        if self.mode=='listen':
            self.audio_status=label('Bấm nút để nghe từ.',15,MUTED,False,'center')
            p.add_widget(button('Nghe từ tiếng Anh',lambda:self.play(q['index'],self.audio_status),GREEN)); p.add_widget(self.audio_status)
        body.add_widget(p); self.feedback=label('Em hãy chọn đáp án nhé!',17,MUTED,True,'center')
        self.answer_buttons=[]
        if self.mode=='spell': self.spelling(body,q)
        else:
            for option in q['options']:
                b=button(option,lambda a=option:self.answer(a),PALE,INK,height=58); self.answer_buttons.append(b); body.add_widget(b)
        body.add_widget(self.feedback)
        self.reveal_button=button('Xem đáp án',self.reveal,PALE,BLUE,15,48); body.add_widget(self.reveal_button)
        self.next_button=button('Tiếp theo',self.advance); self.next_button.disabled=True; self.next_button.opacity=.5; body.add_widget(self.next_button)
    def spelling(self,body,q):
        self.selected=[]; self.letter_buttons=[]
        self.assembled=label('...',26,BLUE,True,'center'); body.add_widget(self.assembled)
        grid=GridLayout(cols=5,spacing=dp(7),size_hint_y=None); grid.bind(minimum_height=grid.setter('height'))
        for i,letter in enumerate(q['letters']):
            b=button(letter.upper(),lambda i=i:self.pick(i),PALE,INK,20,48); self.letter_buttons.append(b); grid.add_widget(b)
        body.add_widget(grid); nav=row(52)
        undo=button('Xóa chữ cuối',self.undo,PALE,BLUE,15,52); check=button('Kiểm tra',lambda:self.answer(''.join(q['letters'][i] for i in self.selected)),height=52)
        self.answer_buttons.extend([undo,check]); nav.add_widget(undo); nav.add_widget(check); body.add_widget(nav)
    def pick(self,i):
        if self.session.answered or i in self.selected:return
        self.selected.append(i); self.letter_buttons[i].disabled=True; self.letter_buttons[i].opacity=.35; self.update_letters()
    def undo(self):
        if not self.selected or self.session.answered:return
        i=self.selected.pop(); self.letter_buttons[i].disabled=False; self.letter_buttons[i].opacity=1; self.update_letters()
    def update_letters(self):
        q=self.session.current; self.assembled.text=''.join(q['letters'][i] for i in self.selected).upper() or '...'
    def answer(self,value):
        if self.session.answered:return
        if self.mode=='spell' and len(value)!=len(self.session.current['answer']):
            self.feedback.text='Em hãy ghép đủ chữ trước nhé!'; return
        if self.session.answer(value): self.lock_answer('Chính xác! '+self.session.current['display'],GREEN)
        else:
            self.feedback.text='Chưa đúng. Em thử lại nhé!'; self.feedback.color=RED
    def reveal(self):
        self.session.reveal(); self.lock_answer('Đáp án: '+self.session.current['display'],BLUE)
    def lock_answer(self,message,color):
        self.feedback.text=message; self.feedback.color=color
        for b in self.answer_buttons: b.disabled=True
        if self.mode=='spell':
            for b in self.letter_buttons: b.disabled=True
        self.reveal_button.disabled=True; self.next_button.disabled=False; self.next_button.opacity=1
    def advance(self):
        if not self.session.next():return
        if self.session.finished:self.finish(self.session.correct,self.session.total)
        else:self.question()
    def finish(self,correct,total):
        error=False
        try: stars=self.progress.record(self.key,self.mode,correct,total)
        except OSError: stars=0; error=True
        body=self.page('Hoàn thành!','Em đã làm rất tốt khi kiên trì học tập.',lambda:self.unit(self.key))
        p=card(); p.add_widget(label(f'{stars} / 3 sao',36,GOLD,True,'center'))
        p.add_widget(label('Đã xem hết thẻ từ' if self.mode=='cards' else f'{correct}/{total} câu đúng ngay lần đầu',20,INK,True,'center'))
        p.add_widget(label('Luyện tập mỗi ngày để nhớ lâu hơn nhé!',16,MUTED,False,'center'))
        if error:p.add_widget(label('Thiết bị chưa lưu được tiến độ.',15,RED))
        body.add_widget(p); body.add_widget(button('Học lại',lambda:self.start(self.mode),GREEN)); body.add_widget(button('Chọn hoạt động khác',lambda:self.unit(self.key)))
    def achievements(self):
        body=self.page('Thành tích','Điểm cao nhất của từng hoạt động được lưu trên máy.',self.home)
        p=card(); p.add_widget(label(f'{self.progress.stars()} / {len(self.lessons)*len(MODES)*3} sao',32,GOLD,True,'center')); body.add_widget(p)
        for g in range(1,6):
            done=sum(self.progress.completed(k) for k,l in self.lessons.items() if l['grade']==g)
            p=card(); p.add_widget(label(f'Lớp {g}',22,COLORS[g-1],True)); p.add_widget(label(f'{done}/{self.grade_total(g)} hoạt động • {self.progress.stars(g)}/{self.grade_total(g)*3} sao',17,MUTED))
            p.add_widget(button('Tiếp tục học',lambda g=g:self.units(g),COLORS[g-1])); body.add_widget(p)

if __name__=='__main__': EnglishHappy().run()
