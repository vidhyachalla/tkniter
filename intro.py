import tkinter as tk
from tkinter import ttk

root=tk.Tk()
root.title("My Application")
root.minsize(400, 500)
label=ttk.Label(root, text="Welcome to my application!")
label.pack(pady=10)
custom_font=("Times New Roman", 20, "bold")
label.config(font=custom_font)

label2=ttk.Label(root,text="Please enter your Name:")
label2.pack()

def submit():
    name=user_input.get()
    rad=radio_value.get()
    check=check_box.get()
    list=list_box.curselection()
    combo=combo_box.get()
    print("Name entered:",name)
    print("Gender selected:",rad)
    print("Terms agreed:",check)
    print("Hobbies selected:",list)
    print("Country selected:",combo)

user_input=ttk.Entry(root, width=30) #show("*") for password
user_input.pack()
#RadioButton
label4=ttk.Label(root,text="Your Gender:",font=("Arial", 10,"bold"))
label4.pack()
radio_value=tk.StringVar()
def radio_get():
    print(radio_value.get())
radio1=ttk.Radiobutton(root, text="Male", variable=radio_value, value="male", command=radio_get)
radio2=ttk.Radiobutton(root, text="Female", variable=radio_value, value="female", command=radio_get)
radio1.pack()
radio2.pack()

#spinbox
label5=ttk.Label(root,text="Select your age:",font=("Arial", 10,"bold"))
label5.pack()
spin_box=ttk.Spinbox(root, from_=0, to=25, width=5,wrap=True)
spin_box.set(18) #Set the default value of the spinbox to 18
spin_box.pack(pady=5)

#Combobox
label6=ttk.Label(root,text=" Select your Country:",font=("Arial", 10,"bold"))
label6.pack()
combo_box=ttk.Combobox(root, values=["India", "USA", "UK", "Australia"])
combo_box.pack(pady=5)
combo_box.current(0) #Set the default selected option to the first one

#Listbox
label7=ttk.Label(root,text="Select your hobbies:",font=("Arial", 10,"bold"))
label7.pack()
list_box=tk.Listbox(root, selectmode="multiple", height=5)
list_box.insert(1, "Reading")
list_box.insert(2, "Traveling")
list_box.insert(3, "Cooking")
list_box.insert(4, "Sports")
list_box.insert(5, "Music")
list_box.pack(pady=5)

#CommentBox
text_widget=tk.Text(root, height=5, width=30)
text_widget.pack()
text_widget.focus() #For Cursor to be in the text widget when the application starts
text_widget.insert("1.0","Comment here...")
#text_widget["state"]="disabled"

#checkbutton
check_box=tk.IntVar() #To store the state of the checkbutton (checked or unchecked)
check_button=ttk.Checkbutton(root, text="I agree to the terms and conditions", variable=check_box)
check_button.pack(pady=5)

button=ttk.Button(text="Submit", command=submit)
button.pack(pady=5)

quit_button=ttk.Button(text="Quit",command=root.destroy)
quit_button.pack(pady=5)


root.mainloop()