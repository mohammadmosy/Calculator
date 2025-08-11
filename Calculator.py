from tkinter import *
import tkinter.messagebox
root=Tk()
root.geometry('400x200')
root.title("Calculator")
root.resizable(width=FALSE,height=False)
color="gray"
root.configure(bg=color)


num1=IntVar()
num2=IntVar()
result=IntVar()

def erormsg(ms):
    if ms=="error":
        tkinter.messagebox.showerror("error","something went wrong")
    elif ms=="error Division":
        tkinter.messagebox.showerror("Division","can not divide by 0")

def plus():
    try:
        value=float(num1.get()) + float(num2.get())
        result.set(value)
    except:
        erormsg("error")
def minus():
    try:
        value=float(num1.get()) - float(num2.get())
        result.set(value)
    except:
        erormsg("error")
    
def div():
    if num2.get()==0:
        erormsg("error Division")
    elif num2.get() != 0:

        try:
            value=float(num1.get()) / float(num2.get())
            result.set(value)
        except:
            erormsg("error")

def mul():
    try:
        value=float(num1.get()) * float(num2.get())
        result.set(value)
    except:
        erormsg("error")

top_first=Frame(root,width=400,height=50,bg=color)
top_first.pack(side=TOP)
top_second=Frame(root,width=400,height=50,bg=color)
top_second.pack(side=TOP)
top_third=Frame(root,width=400,height=50,bg=color)
top_third.pack(side=TOP)
top_forth=Frame(root,width=400,height=50,bg=color)
top_forth.pack(side=TOP)




btn_plus=Button(top_third,text="+",width=10,highlightbackground=color,command=plus)
btn_plus.pack(side=LEFT,padx=5,pady=5)
btn_minus=Button(top_third,text="-",width=10,highlightbackground=color,command=minus)
btn_minus.pack(side=LEFT,padx=5,pady=5)
btn_div=Button(top_third,text="/",width=10,highlightbackground=color,command=div)
btn_div.pack(side=LEFT,padx=5,pady=5)
btn_mul=Button(top_third,text="*",width=10,highlightbackground=color,command=mul)
btn_mul.pack(side=LEFT,padx=5,pady=5)


labae_first_num=Label(top_first,text="enter nume 1:",bg=color)
labae_first_num.pack(side=LEFT,pady=10,padx=10)

first_nume=Entry(top_first,highlightbackground=color,textvariable=num1)
first_nume.pack(side=LEFT,pady=10,padx=10)

labae_second_num=Label(top_second,text="enter nume 2:",bg=color)
labae_second_num.pack(side=LEFT,pady=10,padx=10)

first_second=Entry(top_second,highlightbackground=color,textvariable=num2)
first_second.pack(side=LEFT,pady=10,padx=10)

res=Label(top_forth,text="Result:",bg=color)
res.pack(side=LEFT,pady=10,padx=10)

res_nume=Entry(top_forth,highlightbackground=color,textvariable=result)
res_nume.pack(side=LEFT,pady=10,padx=10)

root.mainloop()