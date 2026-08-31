from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from rich import print
import mysql.connector

ques = ("Select",
    "What is your mother's maiden name?",
    "What was the name of your first pet?",
    "What is your favorite food?",
    "What is your favorite color?",
    "What is your father's middle name?",
    "In what city were you born?",
    "What is your favorite sports team?",
    "What was your childhood nickname?"
)

class Register:
     def __init__(self,root):

        self.root = root
        self.root.title("SignUp")
        self.root.geometry("1200x700+300+200")
        self.root.config(bg="#f8f3de")
        self.style = ttk.Style()
        self.style.theme_use("default")
        self.root.resizable(False,False)

        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_question = StringVar()
        self.var_answer = StringVar()
        self.var_password = StringVar()
        self.var_cpass = StringVar()

        self.style.configure(
            "Borderless.TCombobox", 
            background="#f8f3de", 
            fieldbackground="#ffffff",
            fieldforeground="#000000",
            fieldcolor="#000000",    
            arrowcolor="black",
            arrowbackground="#f8f3de",
            borderwidth=1,
            padding=2,
            relief="flat" 
        )

        self.style.map(
            "Borderless.TCombobox",
            fieldbackground=[("readonly","#f8f3de")],
            foreground=[("readonly","#000000")]
        )


        self.img = PhotoImage(file="img\\register1.png")
        Label(root,image=self.img,bg="#f8f3de").place(x=50,y=200)

        frame = Frame(root, width=750, height=600,bg="#f8f3de")
        frame.place(x=480,y=100)

        heading = Label(frame,text="Sign Up",fg="#57a1f8",bg="#f8f3de",font=('Microsoft YaHei UI Light',30,'bold'))
        heading.place(x=260,y=20)


        ######## -------------------- Row 1 ------------------------ ########

        first = Entry(frame,width=25,textvariable=self.var_fname,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        first.place(x=30,y=130)
        first.insert(0,'First Name')
        first.bind("<FocusIn>", lambda e: self.on_enter(e, first, frame1, "First Name"))
        first.bind("<FocusOut>", lambda e: self.on_leave(e, first, frame1, "First Name"))

        frame1 = Frame(frame,width=295,height=2,bg="black")
        frame1.place(x=25,y=157)
            
                
        last = Entry(frame,width=25,textvariable=self.var_lname,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        last.place(x=350,y=130)
        last.insert(0,'Last Name')
        last.bind("<FocusIn>", lambda e: self.on_enter(e, last, frame2, "Last Name"))
        last.bind("<FocusOut>", lambda e: self.on_leave(e, last, frame2, "Last Name"))


        frame2 = Frame(frame,width=295,height=2,bg="black")
        frame2.place(x=345,y=157)

        ######## -------------------- Row 2 ------------------------ ########
                
        contact = Entry(frame,width=25,textvariable=self.var_contact,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        contact.place(x=30,y=200)
        contact.insert(0,'Contact')
        contact.bind("<FocusIn>", lambda e: self.on_enter(e, contact, frame3, "Contact"))
        contact.bind("<FocusOut>", lambda e: self.on_leave(e, contact, frame3, "Contact"))


        frame3 = Frame(frame,width=295,height=2,bg="black")
        frame3.place(x=25,y=227)


                
        email = Entry(frame,width=25,textvariable=self.var_email,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        email.place(x=350,y=200)
        email.insert(0,'Email Id')
        email.bind("<FocusIn>", lambda e: self.on_enter(e, email, frame4, "Email Id"))
        email.bind("<FocusOut>", lambda e: self.on_leave(e, email, frame4, "Email Id"))


        frame4 = Frame(frame,width=295,height=2,bg="black")
        frame4.place(x=345,y=227)
        ########################################################################
        ######## -------------------- Row 3 ------------------------ ########

                
        security_Q = ttk.Combobox(frame,width=35,textvariable=self.var_question,font=('Microsoft YaHei UI Light',11),state="readonly",style="Borderless.TCombobox")
        security_Q['value'] = ques
        security_Q.place(x=25,y=270)
        security_Q.current(0)

        root.option_add("*TCombobox*Listbox.background", "#f8f3de")
        root.option_add("*TCombobox*Listbox.foreground", "#000000")
        root.option_add("*TCombobox*Listbox.selectBackground", "#00AAFF")
        root.option_add("*TCombobox*Listbox.selectForeground", "#f8f3de")


                
        answer = Entry(frame,width=25,textvariable=self.var_answer,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        answer.place(x=350,y=265)
        answer.insert(0,'Security Answer')
        answer.bind("<FocusIn>", lambda e: self.on_enter(e, answer, frame5, "Security Answer"))
        answer.bind("<FocusOut>", lambda e: self.on_leave(e, answer, frame5, "Security Answer"))


        frame5 = Frame(frame,width=295,height=2,bg="black")
        frame5.place(x=345,y=297)
        ########################################################################
        ######## -------------------- Row 4 ------------------------ ########


                
        code = Entry(frame,width=25,textvariable=self.var_password,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        code.place(x=30,y=340)
        code.insert(0,'Password')
        code.bind("<FocusIn>", lambda e: self.on_enter(e, code, frame6, "Password"))
        code.bind("<FocusOut>", lambda e: self.on_leave(e, code, frame6, "Password"))


        frame6 = Frame(frame,width=295,height=2,bg="black")
        frame6.place(x=25,y=367)

                
        cpass = Entry(frame,width=25,textvariable=self.var_cpass,fg="black",border=2,bg="#f8f3de",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        cpass.place(x=350,y=340)
        cpass.insert(0,'Confirm Password')
        cpass.bind("<FocusIn>", lambda e: self.on_enter(e, cpass, frame7, "Confirm Password"))
        cpass.bind("<FocusOut>", lambda e: self.on_leave(e, cpass, frame7, "Confirm Password"))


        frame7 = Frame(frame,width=295,height=2,bg="black")
        frame7.place(x=345,y=367)
        ########################################################################

        self.var_check = IntVar()
        checkbtn = Checkbutton(frame,variable=self.var_check, text="I accept to the Terms and Conditions",font=('Microsoft YaHei UI Light',11),bg="#f8f3de",onvalue=1,offvalue=0)
        checkbtn.place(x=140,y=390)

        Button(frame,width=39,pady=7,text='Sign Up',bg='#57a1f8',fg='white',border=0,relief="raised",command=lambda:self.register_data()).place(x=180,y=430)
        label =Label(frame,text="I have an account |",fg='black',bg="#f8f3de",font=('Microsoft YaHei UI Light',12))
        label.place(x=200,y=490)

        sign_in = Button(frame,width=6,text='Sign In',font=('Microsoft YaHei UI Light',12),border=0,bg="#f8f3de",cursor='hand2',fg='#57a1f8',command=self.return_login)
        sign_in.place(x=355,y=487)

        def animate_line(self,line, current_width=0):
            if current_width <= 295:
                line.config(width=current_width)
                self.root.after(5, lambda: animate_line(line, current_width + 5))

        # ================== Function Declaration =================
     def register_data(self):
            if self.var_fname.get() == "" or self.var_email.get() == "" or self.var_question.get() == "Select":
                messagebox.showerror("Error","All fields are required")
            elif self.var_password.get() != self.var_cpass.get():
                messagebox.showerror("Error","password & confirm password must be same")
            elif len(self.var_password.get()) < 3:
                messagebox.showerror("Error","Password is too short")
            elif self.var_check.get() == 0:
                messagebox.showerror("Error","Please agree to our terms and condition")
            elif len(self.var_contact.get()) != 10:
                messagebox.showerror("Error","Invalid Mobile Number!!")
            else:
                conn=mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="kfskst",
                    database="my_data")
                my_cursor=conn.cursor()
                query=("select * from register where email=%s")
                value=(self.var_email.get(),)
                my_cursor.execute(query, value)
                row=my_cursor.fetchone()
                if row != None:
                    messagebox.showerror("Error","User already exist, plaese try another email")
                else:
                    my_cursor.execute("Insert into Register values(%s,%s, %s, %s,%s,%s,%s)", (

                    self.var_fname.get(),
                    self.var_lname.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.var_question.get(),
                    self.var_answer.get(),
                    self.var_password.get()
                    ))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success","Your Account has be Successfully Created!!")
                    
     def return_login(self):
            self.root.destroy()

     def on_enter(self,e, entry, line, placeholder):
            if entry.get() == placeholder:
                entry.delete(0, END)
            line.config(bg="#57a1f8")
            self.animate_line(line)

     def on_leave(self,e, entry, line, placeholder):
            if entry.get() == "":
                entry.insert(0, placeholder)
            line.config(bg="black")
     def animate_line(self,line, current_width=0):
        if current_width <= 295:
            line.config(width=current_width)
            self.root.after(5, lambda: self.animate_line(line, current_width + 5))
                


def open_register():  
    root =Tk()
    app=Register(root)
    root.mainloop()