from tkinter import * 
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
from rich import print
import mysql.connector
from hospital import Hospital
from register import Register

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
        self.root.title("Login Window")
        self.root.geometry("925x500+300+200")
        self.root.configure(bg="#fff")
        self.root.resizable(False, False)
        
        self.img = PhotoImage(file="img\\login1.png")
        Label(self.root, image=self.img, bg="white").place(x=50,y=50)

        frame = Frame(self.root, width=350, height=350,bg="white")
        frame.place(x=480,y=70)

        heading = Label(frame,text="Sign In",fg="#57a1f8",bg="white",font=('Microsoft YaHei UI Light',23,'bold'))
        heading.place(x=100,y=5)


        ######## -------------------- User ------------------------ ########


        self.user = Entry(frame,width=25,fg="black",border=2,bg="white",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        self.user.place(x=30,y=80)
        self.user.insert(0,'Username')
        frame1 = Frame(frame,width=295,height=2,bg="black")
        frame1.place(x=25,y=107)
        self.user.bind("<FocusIn>",lambda e: self.on_enter(e,self.user, frame1, "Username"))
        self.user.bind("<FocusOut>",lambda e: self.on_leave(e,self.user, frame1, "Username"))


        ######## -------------------- Password ------------------------ ########
                
        self.code = Entry(frame,width=25,fg="black",border=2,bg="white",font=('Microsoft YaHei UI Light',11),borderwidth=0)
        self.code.place(x=30,y=150)
        self.code.insert(0,'Password')
        frame2 = Frame(frame,width=295,height=2,bg="black")
        frame2.place(x=25,y=177)
        self.code.bind("<FocusIn>",lambda e: self.on_enter(e,self.code, frame2, "Password"))
        self.code.bind("<FocusOut>",lambda e: self.on_leave(e,self.code, frame2, "Password"))

        ########################################################################

        Button(frame,width=39,pady=7,text='Sign In',bg='#57a1f8',fg='white',border=0,relief="raised",command=self.signin).place(x=35,y=204)
        label = Label(frame,text="Don't have an account?",fg="black",bg="white",font=('Microsoft YaHei UI Light',9))
        label.place(x=70,y=270)

        sign_up = Button(frame,width=6,text='Sign Up',border=0,bg='white',cursor='hand2',fg='#57a1f8',command=self.register_window)
        sign_up.place(x=210,y=270)

        forget_pass = Button(frame,width=12,text='Forget Password',border=0,bg='white',cursor='hand2',fg='#57a1f8',command=self.forgot_password_window)
        forget_pass.place(x=120,y=290)
    
        # to open register windows over login window
    # =========================== Function Declaration ============================
    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)


    def signin(self):
        username = self.user.get()
        password = self.code.get()
        
        if username in ("", "Username") or password in ("", "Password"):
            messagebox.showerror("Error","All field must be filled")
        
        elif username == 'admin' and password == '1234':
            screen = Toplevel(self.root)
            screen.title("App")
            screen.geometry("925x500+300+200")
            screen.config(bg="white")
            
            Label(screen,text="Hello Everyone!",bg="#fff",font=("Calibri(Body)",50,'bold')).pack(expand=True)
            
            screen.mainloop()
        else:
            conn = mysql.connector.connect(host="localhost", user="root", password="kfskst", database="my_data")
            my_cursor = conn.cursor()
            my_cursor.execute("select * from register where email=%s and password=%s", (
                self.user.get(),
                self.code.get()
            ))
            row = my_cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "Invalid Username or Password")
            else:
                open_main = messagebox.askyesno("YesNo", "Access Only for Admin")
                if open_main > 0:
                    new_window = Toplevel(self.root)
                    app = Hospital(new_window)
                else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()
    def on_enter(self,e, entry, line, placeholder):
            if entry.get() == placeholder:
                entry.delete(0, END)
            if placeholder == "Password":
                entry.config(show="•")
            line.config(bg="#57a1f8")
            self.animate_line(line)

    def on_leave(self,e, entry, line, placeholder):
            if entry.get() == "":
                entry.insert(0, placeholder)
                if placeholder == "Password":
                    entry.config(show="•")
            line.config(bg="black")
    def animate_line(self,line, current_width=0):
        if current_width <= 295:
            line.config(width=current_width)
            self.root.after(5, lambda: self.animate_line(line, current_width + 5))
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
            value = (self.user.get(),self.combo_security_Q.get(),self.txt_security.get(),)    
            my_cursor.execute(query,value) 
            row = my_cursor.fetchone() 
            
            if row == None:
                messagebox.showerror("Error","All field should be filled",parent=self.root2)
            else:
                query=("Update Register Set password =%s where email=%s")
                value=(self.txt_newpass.get(),self.user.get())
                my_cursor.execute(query,value)
                
                conn.commit()
                conn.close()
                messagebox.showinfo("Info","Your password has been reset, please login with new password",parent=self.root2)
                self.root2.destroy()
        
   
                
                
                
    # ======================= Forget Password =========================================
    def forgot_password_window(self):
        if self.user.get() == "":
            messagebox.showerror("Error","Please Enter the Email address to reset password")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="kfskst",database="my_data")
            my_cursor=conn.cursor()
            query=("select * from register where email=%s")
            value=(self.user.get(),)
            my_cursor.execute(query, value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("My Error","Please enter the valid user name")
            else:
                conn.close()
                self.root2=Toplevel()
                self.root2.title("Forget Password")
                self.root2.geometry("340x450+610+170")
                self.root2["bg"]="#fff"
                l= Label(self.root2,text="Forget Password",font=("times new roman",20,"bold"),fg="#57a1f8",bg="#fff")
                l.place(x=0,y=10,relwidth=1)
            
                security_Q = Label(self.root2,text="Select Security Question", font=("times new roman",15,"bold"),bg="#fff",fg="#000")
                security_Q.place(x=50,y=80)
                self.combo_security_Q = ttk.Combobox(self.root2,font=("times new roman",12),state="readonly",style="Custom.TCombobox")
                self.combo_security_Q['value'] = ques
                self.combo_security_Q.place(x=50,y=110,width=250)
                self.combo_security_Q.current(0)
                
                security_A = Label(self.root2,text="Security Answer", font=("times new roman",15,"bold"),bg="#fff",fg="#000",borderwidth=5)
                security_A.place(x=50,y=150)
                self.txt_security = Entry(self.root2,font=("times new roman",15),fg="#000",bg="#fff")
                self.txt_security.place(x=50,y=180,width=250)
                
                self.root2.option_add("*TCombobox*Listbox.background", "#fff")
                self.root2.option_add("*TCombobox*Listbox.foreground", "#000")
                self.root2.option_add("*TCombobox*Listbox.selectBackground", "#00AAFF")
                self.root2.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")
                
                new_password = Label(self.root2,text="New Password", font=("times new roman",15,"bold"),bg="#fff",fg="#000")
                new_password.place(x=50,y=220)
                self.txt_newpass = Entry(self.root2,font=("times new roman",15),fg="#000",bg="#fff")
                self.txt_newpass.place(x=50,y=250,width=250)
                
                btn = Button(self.root2,text="Reset",font=("times new roman",15,"bold"),fg="#fff",bg="#57a1f8",padx=10,pady=5,command=self.reset_pass,relief="raised")
                btn.place(x=125,y=290)
        
        



if __name__ == '__main__':
    main()
