from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import os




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
        self.root =root
        self.width=1600
        self.height=900
        self.root.title("Register")
        self.root.geometry(f"{self.width}x{self.height}+0+0")
        
        
        
        # ============== Variables =================
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_question = StringVar()
        self.var_answer = StringVar()
        self.var_password = StringVar()
        self.var_cpass = StringVar()
        
        self.style = ttk.Style()
        self.style.theme_use("default")
        
        self.style.configure(
            "Custom.TCombobox",
            fieldbackground="#555",   
            background="#555",        
            foreground="white",        
            arrowcolor="#111"  
        )
        

        
        # =============== bg image ==============================
        self.bg = Image.open('img\\register.jpg').resize((self.width,self.height),Image.Resampling.LANCZOS)
        self.bg=ImageTk.PhotoImage(self.bg)
        bg_img = Label(self.root, image=self.bg)
        bg_img.place(x=0,y=0,relwidth=1,relheight=1)
        
        # =============== Left Image ==============================
        self.bg1 = Image.open('img\\quoto.jpg').resize((530,650),Image.Resampling.LANCZOS)
        self.bg1=ImageTk.PhotoImage(self.bg1)
        bg_img1 = Label(self.root, image=self.bg1)
        bg_img1.place(x=125,y=160,width=470,height=550)
        
        # =============== Main Frame ===============================
        frame = Frame(self.root,bg="#fff")
        frame.place(x=595,y=160,width=800,height=550)
        
        # =========
        register_lb = Label(frame, text="REGISTER HERE", font=("arial", 32, "bold"),bg="white", fg="green")
        register_lb.place(x=50,y=20)
        
        # Label and Entry
        # ====== Row 1 =========
        fname = Label(frame,text="First Name", font=("times new roman",15,"bold"),bg="white",borderwidth=5,bd=2)
        fname.place(x=50,y=100)
        self.fname_entry = Entry(frame,textvariable = self.var_fname,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2)
        self.fname_entry.place(x=50,y=130,width=250)
        
        lname = Label(frame,text="Last Name", font=("times new roman",15,"bold"),bg="white",borderwidth=5)
        lname.place(x=370,y=100)
        self.lname_entry = Entry(frame,textvariable = self.var_lname,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2)
        self.lname_entry.place(x=370,y=130,width=250)
        
        # ====== Row 2 =========
        contact = Label(frame,text="Contact", font=("times new roman",15,"bold"),bg="white",borderwidth=5)
        contact.place(x=50,y=170)
        self.contact_entry = Entry(frame,textvariable = self.var_contact,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2)
        self.contact_entry.place(x=50,y=200,width=250)
        
        email = Label(frame,text="Email", font=("times new roman",15,"bold"),bg="white",borderwidth=5)
        email.place(x=370,y=170)
        email_entry = Entry(frame,textvariable = self.var_email,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2)
        email_entry.place(x=370,y=200,width=250)
        
        # ====== Row 3 =========
        
        security_Q = Label(frame,text="Select Security Question", font=("times new roman",15,"bold"),bg="white" )
        security_Q.place(x=50,y=240)
        self.combo_security_Q = ttk.Combobox(frame,textvariable = self.var_question, font=("times new roman",12), style="TCombobox",state="readonly",width=29)
        self.combo_security_Q['value'] = ques
        self.combo_security_Q.place(x=50,y=270)
        self.combo_security_Q.current(0)
        
        root.option_add("*TCombobox*Listbox.background", "#d9d9d9")
        root.option_add("*TCombobox*Listbox.foreground", "black")
        root.option_add("*TCombobox*Listbox.selectBackground", "#00AAFF")
        root.option_add("*TCombobox*Listbox.selectForeground", "#d9d9d9")
        
        
        
        security_A = Label(frame,text="Security Answer", font=("times new roman",15,"bold"),bg="white",borderwidth=5)
        security_A.place(x=370,y=240)
        self.txt_security = Entry(frame,textvariable = self.var_answer,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2)
        self.txt_security.place(x=370,y=270,width=250)
        
        # ====== Row 4 =========
        
        password = Label(frame,text="Password", font=("times new roman",15,"bold"),bg="white")
        password.place(x=50,y=310)
        password_entry = Entry(frame,textvariable = self.var_password,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2,show="*")
        password_entry.place(x=50,y=340,width=250)
        
        cpass = Label(frame,text="Confirm Password", font=("times new roman",15,"bold"),bg="white",borderwidth=5)
        cpass.place(x=370,y=310)
        cpass_entry = Entry(frame,textvariable = self.var_cpass,font=("times new roman",15),bg="#d9d9d9",fg="green",bd=2,show="*")
        cpass_entry.place(x=370,y=340,width=250)
        
        # =============== checkbox ==================
        self.var_check = IntVar()
        checkbtn = Checkbutton(frame,variable=self.var_check, text="I accept to the Terms and Conditions",font=("times new roman",15),bg="#fff",onvalue=1,offvalue=0)
        checkbtn.place(x=50,y=370)
        
        # =============== Button ====================
        btn1 =Button(frame,font=("times new roman",20,"bold"),text="Register",bg="#f3834f",fg="white",command=lambda:self.register_data())
        btn1.place(x=50,y=420,width=150)
        
        btn2 =Button(frame,font=("times new roman",20,"bold"),text="Login",bg="blue",fg="white",command=self.return_login)
        btn2.place(x=250,y=420,width=150)
        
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
        
def open_register():  
    root =Tk()
    app=Register(root)
    root.mainloop()