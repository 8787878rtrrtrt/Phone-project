from pathlib import Path
from datetime import datetime
import webbrowser

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserIconView

PIN = "MTH1394"
ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "samsung"

def find_asset(name):
    for p in (ICONS / name, ASSETS / name, ROOT / name):
        if p.exists():
            return str(p)
    return None

class PhoneUI(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bg = None
        self.clock_label = Label(text="", color=(0,0,0,1), font_size=dp(30),
            size_hint=(None,None), size=(dp(190),dp(55)),
            pos_hint={"center_x":.5,"top":.75})
        self.pin_label = Label(text="Enter Your Pin:", color=(0,0,0,1),
            font_size=dp(20), size_hint=(None,None), size=(dp(230),dp(40)),
            pos_hint={"center_x":.5,"top":.55})
        self.pin_input = TextInput(password=True, multiline=False, halign="center",
            font_size=dp(20), size_hint=(None,None), size=(dp(310),dp(48)),
            pos_hint={"center_x":.5,"top":.47})
        self.unlock_btn = Button(text="Unlock", background_normal="",
            background_color=(0,.55,.1,1), font_size=dp(20),
            size_hint=(None,None), size=(dp(110),dp(52)),
            pos_hint={"center_x":.5,"top":.29})
        self.unlock_btn.bind(on_release=self.unlock)
        for w in (self.clock_label,self.pin_label,self.pin_input,self.unlock_btn):
            self.add_widget(w)
        Clock.schedule_interval(self.tick, 1)
        self.tick(0)

    def tick(self, _):
        self.clock_label.text = datetime.now().strftime("%H:%M:%S")

    def set_bg(self, path=None):
        path = path or find_asset("bg.png")
        if self.bg:
            self.remove_widget(self.bg)
            self.bg = None
        if path and Path(path).exists():
            self.bg = Image(source=path, allow_stretch=True, keep_ratio=False,
                            size_hint=(1,1), pos=(0,0))
            self.add_widget(self.bg, index=len(self.children))

    def unlock(self, *_):
        if self.pin_input.text.strip() != PIN:
            self.unlock_btn.text = "Unlock\\nincorrect"
            self.unlock_btn.background_color = (.8,0,0,1)
            return
        for w in (self.clock_label,self.pin_label,self.pin_input,self.unlock_btn):
            self.remove_widget(w)
        self.home()

    def icon(self, filename, title, x, y, callback):
        path = find_asset(filename)
        btn = Button(text="" if path else title,
            background_normal=path or "", background_down=path or "",
            size_hint=(None,None), size=(dp(86),dp(86)),
            pos_hint={"x":x,"y":y})
        btn.bind(on_release=lambda *_: callback())
        self.add_widget(btn)
        label = Label(text=title, color=(1,1,1,1), font_size=dp(15),
            size_hint=(None,None), size=(dp(105),dp(25)),
            pos_hint={"x":x-.02,"y":y-.045})
        self.add_widget(label)

    def home(self):
        self.icon("settings.png","Settings",.02,.84,self.settings)
        self.icon("google.png","Google",.39,.84,lambda:self.url("https://www.google.com/"))
        self.icon("googleplay.png","Play Store",.73,.84,lambda:self.url("https://play.google.com/store/games?hl=fa"))
        self.icon("bixby.png","Bixby",.02,.67,self.bixby)
        self.icon("bale.png","Bale",.39,.67,lambda:self.url("https://web.bale.ai/"))
        self.icon("avatalk.png","Avatalk",.73,.67,lambda:self.note("Avatalk","برای این برنامه نشانی وب یا نسخه اندرویدی لازم است."))
        self.icon("aparat.png","Aparat",.02,.49,lambda:self.url("https://www.aparat.com/"))

    def url(self, address):
        webbrowser.open(address)

    def note(self, title, msg):
        Popup(title=title, content=Label(text=msg), size_hint=(.85,.3)).open()

    def bixby(self):
        box = FloatLayout()
        field = TextInput(hint_text="Enter an app to open", multiline=False,
            size_hint=(.9,None), height=dp(48), pos_hint={"center_x":.5,"top":.95})
        box.add_widget(field)
        pop = Popup(title="Bixby", content=box, size_hint=(.9,.35))
        go = Button(text="Open", size_hint=(.45,None), height=dp(46),
                    pos_hint={"center_x":.5,"y":.05})
        box.add_widget(go)
        def launch(*_):
            name = field.text.lower().strip()
            pop.dismiss()
            if name in ("google","google chrome","chrome"):
                self.url("https://www.google.com/")
            elif name in ("play store","google play"):
                self.url("https://play.google.com/store")
            elif name in ("bale","bale web"):
                self.url("https://web.bale.ai/")
            elif name == "aparat":
                self.url("https://www.aparat.com/")
            elif name in ("settings","setting"):
                self.settings()
            elif name == "minecraft":
                self.note("Minecraft","میانبر ویندوزی TLauncher روی اندروید اجرا نمی‌شود.")
            elif name == "avatalk":
                self.note("Avatalk","برای این برنامه نشانی وب یا نسخه اندرویدی لازم است.")
            else:
                self.note("Bixby","Can not find app")
        go.bind(on_release=launch)
        pop.open()

    def settings(self):
        box = FloatLayout()
        choose = Button(text="Change Background", size_hint=(.8,None),
            height=dp(50), pos_hint={"center_x":.5,"top":.9})
        box.add_widget(choose)
        pop = Popup(title="Settings", content=box, size_hint=(.9,.8))
        def open_picker(*_):
            chooser = FileChooserIconView(filters=["*.png","*.jpg","*.jpeg"])
            picker = Popup(title="Choose background", content=chooser,
                           size_hint=(.95,.9))
            def selected(*_):
                if chooser.selection:
                    self.set_bg(chooser.selection[0])
                    picker.dismiss()
                    pop.dismiss()
            chooser.bind(on_submit=lambda *_: selected())
            picker.open()
        choose.bind(on_release=open_picker)
        pop.open()

class SamsungApp(App):
    def build(self):
        Window.clearcolor = (.12,.12,.12,1)
        ui = PhoneUI()
        ui.set_bg()
        return ui

if __name__ == "__main__":
    SamsungApp().run()
