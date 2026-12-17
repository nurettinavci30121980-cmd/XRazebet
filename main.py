import random, math, wave, struct, os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from kivy.graphics import Color, Line, RoundedRectangle
from kivy.core.audio import SoundLoader

def ses(f, hz, sn):
    if os.path.exists(f): return
    with wave.open(f, 'w') as w:
        w.setparams((1,2,44100,0,'NONE','not compressed'))
        for i in range(int(44100*sn)): w.writeframes(struct.pack('<h', int(12000*math.sin(2*math.pi*hz*i/44100))))

class Kutu(BoxLayout):
    def __init__(self, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            Color(0.06,0.05,0.08,1); self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[18])
            Color(1,0.1,0.2,1); self.c = Line(rounded_rectangle=(self.x,self.y,self.width,self.height,18), width=2.5)
        self.bind(pos=self.g, size=self.g)
    def g(self, *a): self.bg.pos, self.bg.size, self.c.rounded_rectangle = (self.x+5,self.y+5), (self.width-10,self.height-10), (self.x+5,self.y+5,self.width-10,self.height-10,18)

class RazexBet(App):
    def build(self):
        ses("t.wav",650,0.06); ses("k.wav",920,0.35); ses("y.wav",200,0.3)
        self.st, self.sk, self.sy = SoundLoader.load("t.wav"), SoundLoader.load("k.wav"), SoundLoader.load("y.wav")
        self.coin, self.ad_t, self.gec_l = 1000, "", []
        self.ekran = Kutu(orientation='vertical', padding=16, spacing=7); self.giris(); return self.ekran
    def cal(self, s):
        if s: s.stop(); s.play()
    def ust(self): self.ekran.add_widget(Label(text="[b][color=#ff3344]★ SPONSOR: APEXBET ★[/color][/b]", markup=True, font_size='12sp', size_hint=(1,0.14)))
    def giris(self):
        self.ekran.clear_widgets(); self.ust()
        self.ekran.add_widget(Label(text="[b][size=22sp][color=#ff2233]RAZEXBET[/color][/size]\n[color=#ffd700]1000 Beleş Coin![/color][/b]", markup=True, halign='center'))
        self.ad = TextInput(hint_text="Kullanıcı Adı...", multiline=False, size_hint=(1,0.28), background_color=(0.15,0.12,0.18,1), foreground_color=(1,1,1,1))
        self.sf = TextInput(hint_text="Şifre...", password=True, multiline=False, size_hint=(1,0.28), background_color=(0.15,0.12,0.18,1), foreground_color=(1,1,1,1))
        self.uy = Label(text="Giriş yap 1000 Coin kap!", font_size='14sp', color=(0.4,1,0.5,1), size_hint=(1,0.2))
        b = Button(text="[b]GİRİŞ YAP (+1000)[/b]", markup=True, size_hint=(1,0.38), background_normal='', background_color=(0.9,0.1,0.2,1)); b.bind(on_press=self.g_ok)
        for w in [self.ad, self.sf, self.uy, b]: self.ekran.add_widget(w)
    def g_ok(self, *a):
        if not self.ad.text.strip(): self.cal(self.sy); self.uy.text = "Ad yaz!"; return
        self.cal(self.sk); self.ad_t, self.coin = self.ad.text.strip(), 1000; self.gec_l.insert(0, "Bonus: +1000"); self.menu()
    def menu(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust()
        self.ekran.add_widget(Label(text=f"[b]RAZEXBET | {self.ad_t}\n[color=#ffd700]Coin: {self.coin}[/color][/b]", markup=True, halign='center', size_hint=(1,0.28)))
        for t, fn, c in [("1. SLOT",self.slot,(0.85,0.12,0.22,1)),("2. AT YARIŞI",self.at,(0.75,0.1,0.2,1)),("3. RULET",self.rulet,(0.65,0.08,0.18,1)),("4. YAZI-TURA",self.yt,(0.55,0.08,0.16,1)),("5. XOX",self.xox,(0.45,0.08,0.15,1)),("6. GEÇMİŞ",self.gec,(0.25,0.2,0.28,1))]:
            b = Button(text=f"[b]{t}[/b]", markup=True, background_normal='', background_color=c); b.bind(on_press=fn); self.ekran.add_widget(b)
        s = Button(text="Coini 1000 Yap", size_hint=(1,0.35), background_normal='', background_color=(0.18,0.15,0.22,1)); s.bind(on_press=lambda x:[setattr(self,'coin',1000),self.cal(self.sk),self.menu()]); self.ekran.add_widget(s)
    def slot(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust()
        self.sb, self.syz, self.sd = Label(text=f"Coin: {self.coin}"), Label(text="[ ? ] [ ? ] [ ? ]", font_size='28sp', color=(1,0.25,0.35,1)), Label(text="Hadi şansını dene! (10)")
        b = Button(text="ÇEVİR", background_normal='', background_color=(0.9,0.1,0.2,1)); b.bind(on_press=self.s_oy); g = Button(text="< Menü", size_hint=(1,0.38)); g.bind(on_press=self.menu)
        for w in [self.sb, self.syz, self.sd, b, g]: self.ekran.add_widget(w)
    def s_oy(self, *a):
        if self.coin < 10: self.cal(self.sy); self.sd.text = "Bitti!"; return
        self.coin -= 10; s = [random.choice(["7","★","♦","♣","♥"]) for _ in range(3)]; self.syz.text = f"[ {s[0]} ] [ {s[1]} ] [ {s[2]} ]"
        if s[0]==s[1]==s[2]: self.cal(self.sk); self.coin += 100; self.sd.text = "JACKPOT! +100"; self.gec_l.insert(0, "Slot: +90")
        elif len(set(s))==2: self.cal(self.sk); self.coin += 20; self.sd.text = "İkili! +20"; self.gec_l.insert(0, "Slot: +10")
        else: self.cal(self.sy); self.sd.text = "Olmadı!"; self.gec_l.insert(0, "Slot: -10")
        self.sb.text = f"Coin: {self.coin}"
    def at(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust(); self.yar = False
        self.ab, self.pist, self.adl = Label(text=f"Coin: {self.coin} (20)"), Label(text="1.At: >\n2.At: >\n3.At: >", font_size='20sp'), Label(text="At seç:")
        k = BoxLayout(spacing=8, size_hint=(1,0.55))
        for i in range(1,4): b = Button(text=f"{i}.At", background_normal='', background_color=(0.85,0.12,0.22,1)); b.bind(on_press=lambda x,n=i:self.y_b(n)); k.add_widget(b)
        g = Button(text="< Menü", size_hint=(1,0.38)); g.bind(on_press=self.menu)
        for w in [self.ab, self.pist, self.adl, k, g]: self.ekran.add_widget(w)
    def y_b(self, no):
        if self.yar or self.coin < 20: self.cal(self.sy); return
        self.cal(self.st); self.coin -= 20; self.ab.text, self.sec, self.yar, self.kon = f"Coin: {self.coin}", no, True, [0,0,0]; Clock.schedule_interval(self.y_i, 0.3)
    def y_i(self, dt):
        self.cal(self.st)
        for i in range(3): self.kon[i] += random.randint(1,3)
        self.pist.text = "\n".join([f"{i+1}.At: {'='*min(self.kon[i],12)}>" for i in range(3)])
        if max(self.kon) >= 12:
            Clock.unschedule(self.y_i); self.yar = False; kz = self.kon.index(max(self.kon))+1
            if kz == self.sec: self.cal(self.sk); self.coin += 60; self.adl.text = f"{kz}.At Kazandı! +60"; self.gec_l.insert(0, "At: +40")
            else: self.cal(self.sy); self.adl.text = f"{kz}.At Kazandı."; self.gec_l.insert(0, "At: -20")
            self.ab.text = f"Coin: {self.coin}"
    def rulet(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust()
        self.rb, self.rs, self.rd = Label(text=f"Coin: {self.coin} (15)"), Label(text="[ ÇARK ]", font_size='24sp', color=(1,0.25,0.35,1)), Label(text="Renk seç:")
        k = BoxLayout(spacing=8, size_hint=(1,0.55))
        for r, c in [("KIRMIZI",(0.9,0.1,0.15,1)),("SİYAH",(0.22,0.22,0.26,1)),("YEŞİL",(0.1,0.75,0.3,1))]:
            b = Button(text=r, background_normal='', background_color=c); b.bind(on_press=lambda x,s=r:self.r_oy(s)); k.add_widget(b)
        g = Button(text="< Menü", size_hint=(1,0.38)); g.bind(on_press=self.menu)
        for w in [self.rb, self.rs, self.rd, k, g]: self.ekran.add_widget(w)
    def r_oy(self, sec):
        if self.coin < 15: self.cal(self.sy); self.rd.text = "Yetersiz!"; return
        self.coin -= 15; n = random.randint(0,36); g = "YEŞİL" if n==0 else ("SİYAH" if n%2==0 else "KIRMIZI"); self.rs.text = f"[ {n}-{g} ]"
        if sec == g: self.cal(self.sk); od = 210 if g=="YEŞİL" else 30; self.coin += od; self.rd.text = f"+{od} Coin!"; self.gec_l.insert(0, f"Rulet: +{od-15}")
        else: self.cal(self.sy); self.rd.text = "Kaybettin!"; self.gec_l.insert(0, "Rulet: -15")
        self.rb.text = f"Coin: {self.coin}"
    def yt(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust()
        self.yb, self.ys, self.yd = Label(text=f"Coin: {self.coin} (25)"), Label(text="[ PARA ]", font_size='26sp', color=(1,0.25,0.35,1)), Label(text="Seç:")
        k = BoxLayout(spacing=8, size_hint=(1,0.55))
        for s, c in [("YAZI",(0.85,0.12,0.22,1)),("TURA",(0.55,0.1,0.18,1))]:
            b = Button(text=s, background_normal='', background_color=c); b.bind(on_press=lambda x,sc=s:self.yt_oy(sc)); k.add_widget(b)
        g = Button(text="< Menü", size_hint=(1,0.38)); g.bind(on_press=self.menu)
        for w in [self.yb, self.ys, self.yd, k, g]: self.ekran.add_widget(w)
    def yt_oy(self, sec):
        if self.coin < 25: self.cal(self.sy); self.yd.text = "Yetersiz!"; return
        self.coin -= 25; g = random.choice(["YAZI","TURA"]); self.ys.text = f"[ {g} ]"
        if sec == g: self.cal(self.sk); self.coin += 50; self.yd.text = "+50 Coin!"; self.gec_l.insert(0, "YT: +25")
        else: self.cal(self.sy); self.yd.text = "Kaybettin!"; self.gec_l.insert(0, "YT: -25")
        self.yb.text = f"Coin: {self.coin}"
    def xox(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust()
        self.xb, self.xd = Label(text=f"Coin: {self.coin} (30->100)", size_hint=(1,0.2)), Label(text="Kare seç (X)", size_hint=(1,0.2))
        self.t, self.xbtn, self.xa, izg = [""]*9, [], False, GridLayout(cols=3, spacing=6, size_hint=(1,1.2))
        for i in range(9): b = Button(text="", font_size='26sp', background_normal='', background_color=(0.22,0.14,0.2,1)); b.bind(on_press=lambda x,idx=i:self.x_h(idx)); self.xbtn.append(b); izg.add_widget(b)
        alt = BoxLayout(spacing=8, size_hint=(1,0.3)); y = Button(text="Yeni El", background_normal='', background_color=(0.85,0.12,0.22,1)); y.bind(on_press=self.x_b); g = Button(text="< Menü"); g.bind(on_press=self.menu)
        alt.add_widget(y); alt.add_widget(g); [self.ekran.add_widget(w) for w in [self.xb, self.xd, izg, alt]]; self.x_b()
    def x_b(self, *a):
        if self.coin < 30: self.cal(self.sy); self.xd.text = "Yetersiz!"; return
        self.cal(self.st); self.coin -= 30; self.xb.text, self.t, self.xa, self.xd.text = f"Coin: {self.coin}", [""]*9, True, "Sıra sende (X)!"
        for b in self.xbtn: b.text = ""
    def x_k(self, p): return any(self.t[a]==self.t[b]==self.t[c]==p for a,b,c in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)])
    def x_h(self, i):
        if not self.xa or self.t[i]: return
        self.cal(self.st); self.t[i] = self.xbtn[i].text = "X"
        if self.x_k("X"): self.cal(self.sk); self.coin += 100; self.xa = False; self.xd.text = "KAZANDIN! +100"; self.gec_l.insert(0, "XOX: +70"); self.xb.text = f"Coin: {self.coin}"; return
        bos = [k for k,v in enumerate(self.t) if not v]
        if not bos: self.coin += 30; self.xa = False; self.xd.text = "Berabere!"; self.xb.text = f"Coin: {self.coin}"; return
        bot = random.choice(bos); self.t[bot] = self.xbtn[bot].text = "O"
        if self.x_k("O"): self.cal(self.sy); self.xa = False; self.xd.text = "Bot kazandı!"; self.gec_l.insert(0, "XOX: -30")
    def gec(self, *a):
        self.cal(self.st); self.ekran.clear_widgets(); self.ust()
        self.ekran.add_widget(Label(text="SON OYUNLAR\n\n"+("\n".join(self.gec_l[:6]) or "Oyun yok."), halign='center'))
        g = Button(text="< Menü", size_hint=(1,0.35)); g.bind(on_press=self.menu); self.ekran.add_widget(g)

if __name__ == '__main__':
    RazexBet().run()
  
