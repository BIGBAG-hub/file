from tkinter import*
from tkinter import messagebox
def market():
    item = txtitem.get()
    price = int(txtprice.get())
    b = r"C:\\Users\\HomePC\Desktop"
    with open("b", "a") as file:

     file.write(f"item: {item}, price: {price}\n")
    messagebox.showinfo("sucess", "data saved sucessfully")
root=Tk()
root.title("supermarket")
root.geometry("400x300")
item=Label(root,text="Item",font=("Arial",15))
item.grid(row=1,column=0,padx=10,pady=10)
txtitem=Entry(root)
txtitem.grid(row=1,column=1,padx=10,pady=10)
price=Label(root,text="Price",font=("Arial",15))
price.grid(row=2,column=0,padx=10,pady=10)
txtprice=Entry(root)
txtprice.grid(row=2,column=1,padx=10,pady=10)
btn=Button(root,text="Save Market",command= market,bg="blue",fg="white",relief=RAISED,font=("Arial",10))
btn.grid(row=3,column=0,columnspan=2,pady=10)
root.mainloop()    