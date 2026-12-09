from tkinter import *
from PIL import Image, ImageTk
import os
import webbrowser
from tkinter import filedialog
import datetime


pin = [
      "MTH1394"
]

def bale():
     baljoin = os.path.join(project_path, "Bale.lnk")
     os.startfile(baljoin)
def aparat():
     apjoin = os.path.join(project_path, "Aparat.lnk")
     os.startfile(apjoin)

def avatalk():
     avajoin = os.path.join(project_path, "avatalk.lnk")
     os.startfile(avajoin)


def minecraft():
     minepath = os.path.join(project_path, ".minecraft", "TLauncher.exe")
     os.startfile(minepath)


def bixby():
     def openapp():
               

               app = ent.get().lower().strip()
               if app in ["google", "google chrome", "chrome"]:
                    google()
               elif app in ["play store"]:
                    googleplay()
               elif app in ["minecraft"]:
                    minecraft()
               elif app in ["avatalk"]:
                    avatalk()
               elif app in ["aparat"]:
                    aparat()
               elif app in ["bale", "bale web"]:
                    bale()
               elif app in ["settings", "setting"]:
                    settings()

               else:
                    error = Label(root, text="Can not find app", bg="red")
                    error.place(y=730, x=137)
     lbl = Label(root,height=20,width=100,bg="#202020")
     lbl.place(y=500,x=0)

     bixby_lbl = Label(root,text="Bixby",font=("times new roman",30),bg="#202020",fg="#3374FF")
     bixby_lbl.place(y=500,x=140)

     helper = Label(root,text="Enter an app to open:",bg="#202020",fg="white",font=("",20))
     helper.place(y=550,x=60)

     ent = Entry(root,font=("",20))
     ent.place(y=600,x=37)

     btn = Button(root,text="Open",bg="red",font=("",20),command=openapp)
     btn.place(y=670,x=140)
     def exits():
                              ent.destroy()
                              lbl.destroy()
                              bixby_lbl.destroy()
                              back.destroy()
                              helper.destroy()
                              btn.destroy()

     back = Button(root,text="❌",bg="white",font=("",20),command=exits)
     back.place(y=500,x=0)
     
     
def googleplay():
     webbrowser.open_new_tab("https://play.google.com/store/games?hl=fa")

def settings():





    root2 = Tk()
    root2.title("Settings")
    root2.geometry("376x749")
    root2.resizable(False, False)
                    

    def change():
        global new_bg

        ask = filedialog.askopenfilename(
            filetypes=[("PNG Files", "*.png"), ("JPG Files", "*.jpg")]
        )

        if ask:
            img = Image.open(ask)
            img = img.resize((376, 749))

            new_bg = ImageTk.PhotoImage(img)

            bground.config(image=new_bg)
            bground.image = new_bg
    def cbg():
            lbl = Label(root2,height=100,width=30,bg="pink")
            lbl.place(y=0,x=190)

            btn = Button(root2,text="change",font=("",20),command=change)
            btn.place(y=100,x=220)

        




    ch_bg = Button(root2,text="Change Background",width=20,bg="green",command=cbg)
    ch_bg.place(y=100,x=0)




    root2.mainloop()
    
    

    

    


def google():
    webbrowser.open_new_tab("https://www.google.com/")








root = Tk()
root.title("Samsung Galaxy A57")
root.geometry("376x749")
root.resizable(False, False)

#bg

project_path = os.path.dirname(os.path.abspath(__file__))

join = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bg.png")



img = Image.open(join)
imgtk = ImageTk.PhotoImage(img)


bground = Label(root,image=imgtk)
bground.place(y=0,x=-2)

#settings

project_path = os.path.dirname(os.path.abspath(__file__))

join_s = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "settings.png")



img_s = Image.open(join_s)
img_s = img_s.resize((img_s.width // 6, img_s.height // 6))

imgtk_s = ImageTk.PhotoImage(img_s)


setting = Button(root,image=imgtk_s,command=settings)
setting.place(y=10,x=10)

s_lbl = Label(root,text="settings",bg="black",fg="white",font=("",17))
s_lbl.place(y=100,x=15)


#google


project_path = os.path.dirname(os.path.abspath(__file__))

join_g = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "google.png")



img_g = Image.open(join_g)
img_g = img_g.resize((img_g.width // 15, img_g.height // 15))

imgtk_g = ImageTk.PhotoImage(img_g)


gog = Button(root,image=imgtk_g,command=google)
gog.place(y=10,x=140)

g_lbl = Label(root,text="Google",bg="black",fg="white",font=("",17))
g_lbl.place(y=100,x=145)



#google play






project_path = os.path.dirname(os.path.abspath(__file__))

join_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "googleplay.png")



img_p = Image.open(join_p)
img_p = img_p.resize((85, 85))

imgtk_p = ImageTk.PhotoImage(img_p)


gog_p = Button(root,image=imgtk_p,command=googleplay)
gog_p.place(y=10,x=270)

gp_lbl = Label(root,text="play store",bg="black",fg="white",font=("",17))
gp_lbl.place(y=100,x=265)


#bixby






project_path = os.path.dirname(os.path.abspath(__file__))

join_b = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "bixby.png")



img_b = Image.open(join_b)
img_b = img_b.resize((85, 85))

imgtk_b = ImageTk.PhotoImage(img_b)


b = Button(root,image=imgtk_b,command=bixby)
b.place(y=140,x=10)

b_lbl = Label(root,text="Bixby",bg="black",fg="white",font=("",17))
b_lbl.place(y=230,x=25)





#Avatalk






project_path = os.path.dirname(os.path.abspath(__file__))

join_a = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "avatalk.png")



img_a = Image.open(join_a)
img_a = img_a.resize((87, 87))

imgtk_a = ImageTk.PhotoImage(img_a)


a = Button(root,image=imgtk_a,command=avatalk)
a.place(y=140,x=270)

a_lbl = Label(root,text="Avatalk",bg="black",fg="white",font=("",17))
a_lbl.place(y=230,x=275)



#Aparat






project_path = os.path.dirname(os.path.abspath(__file__))

join_ap = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "aparat.png")



img_ap = Image.open(join_ap)
img_ap = img_ap.resize((87, 87))

imgtk_ap = ImageTk.PhotoImage(img_ap)


ap = Button(root,image=imgtk_ap,command=aparat)
ap.place(y=270,x=10)

ap_lbl = Label(root,text="Aparat",bg="black",fg="white",font=("",17))
ap_lbl.place(y=360,x=18)




#bale






project_path = os.path.dirname(os.path.abspath(__file__))

join_ba = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"samsung", "bale.png")



img_ba = Image.open(join_ba)
img_ba = img_ba.resize((87, 87))

imgtk_ba = ImageTk.PhotoImage(img_ba)


ba = Button(root,image=imgtk_ba,command=bale)
ba.place(y=140,x=140)

ba_lbl = Label(root,text="Bale",bg="black",fg="white",font=("",17))
ba_lbl.place(y=230,x=160)



#task


task = Label(root,height=6,width=47,bg="white")
task.place(y=630,x=20)




#pin

def mypin():
      if ent.get() not in pin:
            btn.config(
                  text="Unlock\nuncorrect",
                  bg="red"
            )
      else:
            page.destroy()
            btn.destroy()
            ent.destroy()
            pin_lbl.destroy()

            lbl.config(
                  font=("",30),
                  bg="white"
            )
            lbl.place_configure(y=650,x=110)
     






page = Label(root,height=100,width=1000,bg="#3F3F3F")
page.place(y=0,x=0)

lbl = Label(root, text="", font=("", 30), bg="#3F3F3F", fg="black")
lbl.place(y=200, x=105)

def update_time():
    lbl.config(text=datetime.datetime.now().strftime("%H:%M:%S"))
    root.after(1000, update_time)

update_time()

pin_lbl = Label(root,text="Enter Your Pin:",font=("",20),bg="#3F3F3F")
pin_lbl.place(y=350,x=95)

ent = Entry(root,font=("",20))
ent.place(y=400,x=33)

btn = Button(root,text="Unlock",bg="green",font=("",20),command=mypin)
btn.place(y=550,x=130)




root.mainloop()