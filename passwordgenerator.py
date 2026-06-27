from tkinter import *
import random 

root=Tk()
root.title("password generator")
root.geometry("600x400")

label=Label(root)
array_3d=[[[1,2,3,4,5,6],["Head","Tail"],["a","b","c","d","e","f","g","h"]]]

def new_password():
    random_no_1=random.randint(0,5)
    random_no_2=random.randint(0,1)
    random_no_3=random.randint(0,7)

    letter1=str(array_3d[0][0][random_no_1])
    letter2=(array_3d[0][1][random_no_2])
    letter3=(array_3d[0][2][random_no_3])
    paswd=letter1+letter2+letter3
    label["text"]=letter1+""+letter2+""+letter3
    print(paswd)

btn=Button(root,text="New password",command=new_password)
btn.place(relx=0.5,rely=0.5,anchor=CENTER)
label.place(relx=0.5,rely=0.6,anchor=CENTER)
root.mainloop()


    
