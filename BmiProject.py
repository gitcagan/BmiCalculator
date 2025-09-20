from tkinter import *
from tkinter.ttk import Combobox


window = Tk()
window.title("Boy-Kilo Endeksi")
window.minsize(width=600, height=600)

dis_frame = Frame(window, bg="#F2F2F2", borderwidth=1.5, relief="solid")
ust_frame = Frame(dis_frame,bg="#E3DEDE", padx=5, pady=5,width=300, height=300)
alt_frame = Frame(dis_frame,bg="red")
orta_frame = Frame(dis_frame,bg="white", padx=20, pady=30)
widget1_frame= Frame(orta_frame,bg="white", padx=10, pady=15)
widget2_frame = Frame(orta_frame,bg="white", padx=5, pady=5)
widget0_frame = Frame(orta_frame,bg="white", padx=5, pady=5)
widget3_frame = Frame(orta_frame,bg="white", padx=5, pady=10)
bmi_frame= Frame(alt_frame,bg="white", borderwidth=1,relief="solid")
ust_frame.pack(fill=X)
orta_frame.pack(fill=X)
widget0_frame.pack(anchor=CENTER)
widget1_frame.pack(anchor=CENTER)
widget2_frame.pack(anchor=CENTER)
widget3_frame.pack(anchor=CENTER)
alt_frame.pack(expand=True)
bmi_frame.pack(anchor=CENTER)
dis_frame.pack(padx=10, pady=10, fill="both", expand=True)


##tepe
informLabel = Label(ust_frame,font=("Medium 500", 22,"bold"))
informLabel.config( text="Yetişkin Ve Çocuklar İçin Boy/Kilo Endeksi",background="#B33219",foreground="white")
informLabel.pack(side=TOP,fill=BOTH)

##orta bölüm
Label1 = Label(widget1_frame, font=("Arial", 15, "bold"))
Label1.config(text="Weight:", background="white")
Label1.pack(side=TOP)
Label1.pack(side=LEFT, padx=5)

myEntry1 = Entry(widget1_frame, font=("Roboto", 12))
myEntry1.config(bg="white", fg="black")
myEntry1.pack(side=LEFT, padx=5)

mycombobox1 = Combobox(widget1_frame, font=("Roboto", 12,"italic"))
mycombobox1.config(values=["Pound", "Kilogram"])
mycombobox1.pack(side=LEFT, padx=5)

Label2 = Label(widget2_frame, font=("Arial", 15, "bold"))
Label2.config(text="Height:", background="white")
Label2.pack(side=LEFT, padx=5)

myEntry2 = Entry(widget2_frame, font=("Roboto", 12))
myEntry2.config(bg="white", fg="black")
myEntry2.pack(side=LEFT, padx=5)

mycombobox2 = Combobox(widget2_frame, font=("Roboto", 12,"italic"))
mycombobox2.config(values=["İnç", "Santimetre"])
mycombobox2.pack(side=LEFT, padx=5)

Label0 = Label(widget0_frame, font=("Arial", 15, "bold"))
Label0.config(text="Boy/Kilo Endeksiniz İçin Yaşınızı Seçin:", background="white")
Label0.pack(side=LEFT, padx=5)

mycombobox0 = Combobox(widget0_frame, font=("Roboto", 12,"italic"))
mycombobox0.config(values=["65 Yaş Üstü", "50-65", "30-50", "18-30", "18 Yaş Altı"])
mycombobox0.pack(side=LEFT, padx=5)

#ilgili fonksiyonlar
def getBmi(weight,height):
    boy = height/100
    bmi = weight/(boy**2)
    return bmi


def getInputValue():
    yasValue = mycombobox0.get()
    kiloValue = mycombobox1.get()
    boyValue = mycombobox2.get()
    if yasValue != "":
        if kiloValue !="" and boyValue !="":
            if kiloValue == "Kilogram" and boyValue == "Santimetre":
                try:
                    entry1Value = float(myEntry1.get())
                    entry2Value = float(myEntry2.get())
                    NeededBmi = getBmi(entry1Value, entry2Value)
                    NeededBmiStr = str(NeededBmi)[0:4]
                    if float(NeededBmiStr) <= 18.4:
                        resultLabel.config(text=f"Bmi'niz: {NeededBmi:.1f} yani zayıfsınız!")
                    elif float(NeededBmiStr) >= 18.5 and float(NeededBmiStr) <= 24.9:
                        resultLabel.config(text=f"Bmi'niz: {NeededBmi:.1f} yani normalsiniz!")
                    elif float(NeededBmiStr) >= 25 and float(NeededBmiStr) <= 39.9:
                        resultLabel.config(text=f"Bmi'niz: {NeededBmi:.1f} yani şişmansınız!")
                    elif float(NeededBmiStr) >= 40:
                        resultLabel.config(text=f"Bmi'niz: {NeededBmi:.1f} yani obezsiniz!")

                except:
                    resultLabel.config(text=f"Lütfen geçerli bir sayı giriniz")
            else:
                resultLabel.config(text=f"Maalesef teknik bir arızadan ötürü Pound veya İnç ile işlem yapamıyoruz")
        else:
            resultLabel.config(text=f"lütfen kilo ve boy tercihinizden uygun olanı işaretleyiniz")
    else:
        resultLabel.config(text=f"Lütfen geçerli bir yaş aralığı giriniz")







mybutton = Button(widget3_frame,bg="black", fg="white", font=("Arial", 15, "bold"),command=getInputValue)
mybutton.config(text="Hesapla!")
mybutton.pack(side=LEFT,padx=5)

resultLabel = Label(widget3_frame, font=("Arial", 15, "bold"))
resultLabel.config(bg="white",text=f"")
resultLabel.pack(side=LEFT, padx=5)

##alt kısım

#first row
bmiLabel = Label(bmi_frame,font=("Arial", 20, "bold"))
bmiLabel.config(bg="#E3DEDE", fg="black",text="BMI")
bmiLabel.grid(row=0, column=0, sticky="nsew")

statusLabel = Label(bmi_frame,font=("Arial", 20, "bold"))
statusLabel.config(bg="#E3DEDE", fg="black",text="Status")
statusLabel.grid(row=0, column=1, sticky="nsew")

#second row
lb1 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb1.config(bg="yellow", fg="black",text="≤ 18.4")
lb1.grid(row=1, column=0, sticky="nsew")

lb2 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb2.config(bg="white",fg="black",text="Zayıf")
lb2.grid(row=1, column=1, sticky="nsew")

#third row
lb3 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb3.config(bg="green", fg="black",text="18.5-24.9")
lb3.grid(row=2, column=0, sticky="nsew")

lb4 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb4.config(bg="white",fg="black",text="Normal")
lb4.grid(row=2, column=1, sticky="nsew")

#fourth row
lb5 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb5.config(bg="orange", fg="black",text="25-39.9")
lb5.grid(row=3, column=0, sticky="nsew")

lb6 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb6.config(bg="white",fg="black",text="Şişman")
lb6.grid(row=3, column=1, sticky="nsew")

#fifth row
lb7 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb7.config(bg="red", fg="black",text="≥40")
lb7.grid(row=4, column=0, sticky="nsew")

lb8 = Label(bmi_frame,font=("Arial", 15, "bold"))
lb8.config(bg="white",fg="black",text="Obez")
lb8.grid(row=4, column=1, sticky="nsew")




window.mainloop()
