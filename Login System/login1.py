from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
from register import Register
import mysql.connector
from hospital import Hospital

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

def main():
    win = Tk()
    app = Login_Window(win)
    win.mainloop()
    
class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.geometry("1550x800+0+0")

        
        self.bg = ImageTk.PhotoImage(Image.open('img\\bridge.jpg'))
        lb_bg = Label(self.root,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)
        
        self.style = ttk.Style()
        self.style.theme_use("default")
        
        self.style.configure(
            "Custom.TCombobox",
            fieldbackground="#555",           
            foreground="white",        
            arrowcolor="#111"  
        )
        
        self.style.map(
            "Custom.TCombobox",
            fieldbackground=[("readonly","#191d24")],
            foreground=[("readonly","#ffffff")]
        )
        
        frame =Frame(self.root,bg="#000")
        frame.place(x=610,y=170,width=340,height=450)
        img = Image.open('img\\user-profile.png').resize((100,100),Image.Resampling.LANCZOS)
        self.photoimage = ImageTk.PhotoImage(img)
        lbimg=Label(image=self.photoimage,bg="black",borderwidth=0).place(x=730,y=175,width=100,height=100)
        get_str =Label(frame,text="Get Started",font=("times new roman",20,"bold"),fg="white",bg="black") 
        get_str.place(x=95,y=100)
        
        # user label
        username = Label(frame,text="Username", font=('times new roman',15,'bold'),fg='white',bg='black')
        username.place(x=70,y=155)
        
        # user entry
        self.txtuser=Entry(frame,font=('times new roman',12,'bold'),bd=2,bg="#191d24",fg="#ffffff")
        self.txtuser.place(x=40,y=180,width=270)
        
        # password label
        password = Label(frame,text="Password", font=('times new roman',15,'bold'),fg='white',bg="black")
        password.place(x=70,y=225)
        
        # password entry
        self.txtpass=Entry(frame,font=('times new roman',12,'bold'),bd=2,show="*",bg="#191d24",fg="#ffffff")
        self.txtpass.place(x=40,y=250,width=270)
        
        # =========Icon Images ==================
        logo1=Image.open(r"img\\user-profile.png").resize((25,25),Image.Resampling.LANCZOS)
        self.photoimage1=ImageTk.PhotoImage(logo1)
        lblogo1=Label(image=self.photoimage1,bg="black",borderwidth=0)
        lblogo1.place(x=652,y=323,width=25,height=25)
        
        logo2=Image.open(r"img\\lock.png").resize((25,25),Image.Resampling.LANCZOS)
        self.photoimage2=ImageTk.PhotoImage(logo2)
        lblogo2=Label(image=self.photoimage2,bg="black",borderwidth=0)
        lblogo2.place(x=650,y=392,width=25,height=25)
        
        # ============ Button =================
        loginbtn = Button(frame, text="login",font=("times new roman",15,'bold'),bd=3,bg='#f3834f',fg='#fff',relief='raised', activebackground='#f3834f', activeforeground='#fff',command=self.login)
        loginbtn.place(x=115,y=300,width=120,height=35)
        
        def newuser_enter(e):
            new_user.config(font=("times new roman",10,'bold','underline'))
            
        def forget_enter(e):
            forget_password.config(font=("times new roman",10,'bold','underline'))
        
        def newuser_leave(e):
            new_user.config(font=("times new roman",10,'bold'))
            
        def forget_leave(e):
            forget_password.config(font=("times new roman",10,'bold'))
        
        new_user = Button(frame, text="New User Register",font=("times new roman",10,'bold'),activebackground="#000",activeforeground='lightblue',bg='#000',fg='white',relief='ridge',bd=0, command=self.register_window)
        new_user.place(x=20,y=350,width=160)
        new_user.bind("<Enter>",newuser_enter)
        new_user.bind("<Leave>",newuser_leave)
        
        forget_password = Button(frame, text="Forget Password",font=("times new roman",10,'bold'),activebackground="#000",activeforeground='lightblue',bg='#000',fg='white',relief='ridge',bd=0, command=self.forgot_password_window)
        forget_password.place(x=13,y=380,width=160)
        forget_password.bind("<Enter>",forget_enter)
        forget_password.bind("<Leave>",forget_leave)
    
    # to open register windows over login window
    # =========================== Function Declaration ============================
    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)
        
    def login(self):
        if self.txtuser.get() == '' or self.txtpass.get() == '':
            messagebox.showerror("Error","All Field are Required")
            
        elif self.txtuser.get() =="ashfaque" and self.txtpass.get()=="123":
            messagebox.showinfo("Success","Welcome to CodewithAshfaque Channel Please like and subscribe")
        else:
            conn = mysql.connector.connect(host="localhost", user="root", password="kfskst", database="my_data")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from register where email=%s and password=%s", (
                self.txtuser.get(),
                self.txtpass.get()
            ))
            row = my_cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "Invalid Username or Password")
            else:
                open_main = messagebox.askyesno("YesNo", "Access Only for Admin")
                if open_main > 0:
                    self.new_window = Toplevel(self.root)
                    self.app = Hospital(self.new_window)
                else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()
                    
    # ======================= Reset Password =========================================
    def reset_pass(self):
        if self.combo_security_Q.get() == "Select":
            messagebox.showerror("Error","Select the security question",parent=self.root2)
        elif self.txt_security.get() == "":
            messagebox.showerror("Error","Please Enter the answer",parent=self.root2)
        elif self.txt_newpass.get() == "":
            messagebox.showerror("Error","Please Enter new password",parent=self.root2)
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="kfskst",database="my_data")
            my_cursor = conn.cursor()
            query = ("select * from register where email=%s and question=%s and answer=%s")
            value = (self.txtuser.get(),self.combo_security_Q.get(),self.txt_security.get(),)    
            my_cursor.execute(query,value) 
            row = my_cursor.fetchone() 
            
            if row == None:
                messagebox.showerror("Error","All field should be filled",parent=self.root2)
            else:
                query=("Update Register Set password =%s where email=%s")
                value=(self.txt_newpass.get(),self.txtuser.get())
                my_cursor.execute(query,value)
                
                conn.commit()
                conn.close()
                messagebox.showinfo("Info","Your password has been reset, please login with new password",parent=self.root2)
                self.root2.destroy()
        
   
                
                
                
    # ======================= Forget Password =========================================
    def forgot_password_window(self):
        if self.txtuser.get() == "":
            messagebox.showerror("Error","Please Enter the Email address to reset password")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="kfskst",database="my_data")
            my_cursor=conn.cursor()
            query=("select * from register where email=%s")
            value=(self.txtuser.get(),)
            my_cursor.execute(query, value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("My Error","Please enter the valid user name")
            else:
                conn.close()
                self.root2=Toplevel()
                self.root2.title("Forget Password")
                self.root2.geometry("340x450+610+170")
                self.root2["bg"]="#000"
                l= Label(self.root2,text="Forget Password",font=("times new roman",20,"bold"),fg="red",bg="#000")
                l.place(x=0,y=10,relwidth=1)
            
                security_Q = Label(self.root2,text="Select Security Question", font=("times new roman",12,"bold"),bg="#111",fg="#fff")
                security_Q.place(x=50,y=80)
                self.combo_security_Q = ttk.Combobox(self.root2,font=("times new roman",12),state="readonly",style="Custom.TCombobox")
                self.combo_security_Q['value'] = ques
                self.combo_security_Q.place(x=50,y=110,width=250)
                self.combo_security_Q.current(0)
                
                security_A = Label(self.root2,text="Security Answer", font=("times new roman",15,"bold"),bg="#111111",fg="#ffffff",borderwidth=5)
                security_A.place(x=50,y=150)
                self.txt_security = Entry(self.root2,font=("times new roman",15),fg="#fff",bg="#191d24")
                self.txt_security.place(x=50,y=180,width=250)
                
                self.root2.option_add("*TCombobox*Listbox.background", "#191d24")
                self.root2.option_add("*TCombobox*Listbox.foreground", "#ffffff")
                self.root2.option_add("*TCombobox*Listbox.selectBackground", "#191d24")
                self.root2.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")
                
                new_password = Label(self.root2,text="New Password", font=("times new roman",15,"bold"),bg="#111",fg="#fff")
                new_password.place(x=50,y=220)
                self.txt_newpass = Entry(self.root2,font=("times new roman",15),fg="#fff",bg="#191d24")
                self.txt_newpass.place(x=50,y=250,width=250)
                
                btn = Button(self.root2,text="Reset",font=("times new roman",15,"bold"),fg="white",bg="green",padx=10,pady=5,command=self.reset_pass,relief="raised")
                btn.place(x=125,y=290)
                
                
                
                    

           

if __name__ == '__main__':
    main()
        