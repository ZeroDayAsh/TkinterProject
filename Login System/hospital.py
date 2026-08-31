from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
import random
import time
import datetime
from tkinter import messagebox
import mysql.connector
from dummy import dummy_data

tablet = tuple(item[0] for item in dummy_data)
class Hospital:
    def __init__(self,root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1540x800+0+0")
        
        self.style = ttk.Style()
        self.style.theme_use("default")
        
        self.style.configure(
            "Custom.TCombobox",  
            background="#2e769a",        # overall bg
            fieldcolor="#ffffff",
            foreground="#ffffff",          # text color
            arrowcolor="#ffffff"           # dropdown arrow color
        )
        
        self.style.map(
            "Custom.TCombobox",
            fieldbackground=[("readonly","#2e769a")],
            foreground=[("readonly","#ffffff")]
        )
        self.style.map(
            "Custom.Treeview",
            background=[("selected", "#658ee7")],   # selected row bg
            foreground=[("selected", "#eee")]      # selected row text
        )
        
        self.style.configure(
            "Custom.Treeview",
            background="#459ec5",     # row background
            foreground="white",       # text color
            rowheight=28,
            fieldbackground="#0f172a"
        )
        
        self.style.configure(
            "Custom.Treeview.Heading",
            background="#4682B4",
            foreground="#fff",
            font=("Arial", 11, "bold")
        )


        
        
        titleFrame = Frame(self.root,bd=20,relief="ridge",bg="#459ec5")
        titleFrame.place(x=0,y=0,width=1530,height=130)
        titleFrame.columnconfigure(0,minsize=100)
        titleFrame.columnconfigure(2, minsize=10)
        self.img = Image.open('img\\hospital.png').resize((80,80),Image.Resampling.LANCZOS)
        self.img = ImageTk.PhotoImage(self.img)
        logo_img = Label(titleFrame,image=self.img,bg="#459ec5")
        logo_img.grid(row=0,column=1)
        lbtitle = Label(titleFrame,text="HOSPITAL MANAGEMENT SYSTEM",bg="#459ec5",fg="red",font=("times new roman", 50, "bold")
        )
        lbtitle.grid(row=0,column=3)
        logout = Button(titleFrame,text="Logout",bg="#459ec5",fg="white",font=("times new roman",12,"bold"),bd=0,command=self.iLogout)
        logout.place(x=1420,y=30)
        
        # ==================== Dataframe ==================================
        DataFrame = Frame(self.root,bd=20,padx=20,relief="ridge",bg="#459ec5")
        DataFrame.place(x=0,y=130,width=1530,height=400)
        
        DataFrameLeft=LabelFrame(DataFrame,bd=10,padx=20,relief=RIDGE,font=("times new roman",12,"bold"),text="Patient Information",bg="#459ec5",fg="blue")
        DataFrameLeft.place(x=0,y=5,width=980, height=350)
        
        DataFrameRight=LabelFrame(DataFrame,bd=10,padx=20,pady=6,relief=RIDGE,font=("times new roman",12,"bold"),text="Prescription",bg="#459ec5",fg="blue")
        DataFrameRight.place(x=990,y=5,width=480, height=350)
        
        # ===================== Button Frame ==============================
        
        ButtonFrame = Frame(self.root, bd=20,relief="ridge",padx=15,bg="#459ec5")
        ButtonFrame.place(x=0,y=530,width=1530,height=70)
        
        # ===================== Detail Frame ==============================
        
        DetailFrame = Frame(self.root,bd=20,relief="ridge",bg="#459ec5")
        DetailFrame.place(x=0,y=600,width=1530,height=280)
        
        # ===================== Dataframeleft =============================
        
        
        self.fields_col = [
            ("Nameoftablets", "Names of Tablet:"),
            ("Reference_No", "Reference No:"),
            ("Dose", "Dose:"),
            ("Numbersoftablets", "No of Tablets:"),
            ("Lot", "Lot:"),
            ("Issuedate", "Issue Date:"),
            ("ExpDate", "Exp Date:"),
            ("DailyDose", "Daily Dose:"),
            ("SideEffect", "Side Effect:"),
            ("FurtherInformation", "Further Information:"),
            ("Storage", "Storage Advice:"),
            ("BloodPressure","Blood Pressure:"),
            ("Medication","Medication:"),
            ("PatientId", "Patient Id:"),
            ("NHSNumber", "NHS Number:"),
            ("PatientName", "Patient Name:"),
            ("DateOfBirth", "Date of Birth:"),
            ("PatientAddress", "Patient Address:")
        ]
        self.vars = {}
        for name, _ in self.fields_col:
            self.vars[name] = StringVar()
        col = 0
        row = 0
        for name, label_text in self.fields_col:
            if row % 9 == 0:
                row= 0
                col = col+2
            lbl = Label(DataFrameLeft, text=label_text, font=("arial", 12, "bold"), padx=2, pady=6,bg="#459ec5",fg="#fff")
            lbl.grid(row=row, column=col, sticky="w")
            if name == "Nameoftablets":
                global tablet
                comNameTablet = ttk.Combobox(DataFrameLeft,textvariable = self.vars[name],state="readonly",font=("arial",12,"bold"),width=33,style="Custom.TCombobox")
                comNameTablet["values"]=tablet
                comNameTablet.grid(row=0, column=col+1)
                
                root.option_add("*TCombobox*Listbox.background", "#2e769a")
                root.option_add("*TCombobox*Listbox.foreground", "#ffffff")
                root.option_add("*TCombobox*Listbox.selectBackground", "#00AAFF")
                root.option_add("*TCombobox*Listbox.selectForeground", "#2e769a")
            else:
                entry = Entry(DataFrameLeft,textvariable=self.vars[name], font=("arial", 13, "bold"), width=35,bg="#2e769a",fg="#fff")
                entry.grid(row=row, column=col+1)
            row+=1
        # ============================ DataFrameRight ===============================
        self.txtPrescription = Text(DataFrameRight,font=("Comic Sans",12,"bold"),width=47,height=15,padx=4,pady=6,bg="#2e769a",fg="#ffffff")
        self.txtPrescription.grid(row=0,column=0)
        
        self.txtPrescription.tag_configure(
            "heading",
            font=("Arial", 12, "bold"),
            foreground="#222"   
        )

        self.txtPrescription.tag_configure(
            "value",
            font=("Arial", 12),
            foreground="#fff"  
        )
        
        # ============================ Buttons ======================================
        btnfn =[(self.iPrescription,"Prescription",0),(self.iPrescriptionData,"Add Prescription",1),(self.update,"Update",2),(self.idelete,"Delete",3),(self.clear,"Clear",4),(self.iExit,"Exit",5)]
        
        for cmd,txt,i in btnfn:
            btn = Button(ButtonFrame,command=cmd,text=txt,bg="RoyalBlue",fg="white",font=("arial",12,"bold"),width=23)
            btn.grid(row=0,column=i, padx=2)
        
        # =========================TABLE==================================
        # ========================Scrollbar===============================
        scroll_x =ttk.Scrollbar(DetailFrame,orient=HORIZONTAL)
        scroll_y =ttk.Scrollbar(DetailFrame,orient=VERTICAL)

        column_ids = [field_id for field_id, _ in self.fields_col]
        self.hospital_table = ttk.Treeview(DetailFrame, columns=column_ids, xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set,style="Custom.Treeview")
        
        

        scroll_x = ttk.Scrollbar(DetailFrame, orient=HORIZONTAL, command=self.hospital_table.xview)
        scroll_y = ttk.Scrollbar(DetailFrame, orient=VERTICAL, command=self.hospital_table.yview)

        self.hospital_table.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        
        for field_id, heading in self.fields_col:
            self.hospital_table.heading(field_id, text=heading)
            self.hospital_table.column(field_id, width=100)
        
        
        self.hospital_table['show']='headings'
        
        self.hospital_table.pack(fill=BOTH,expand=1)
        self.hospital_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
        
        # =================== Functionality Declaration ====================
    def iPrescriptionData(self):
        if self.vars["Nameoftablets"].get() == "" or self.vars["Reference_No"].get() =="":
            messagebox.showerror("Error","All fields are required")
        else:
            conn = mysql.connector.connect(
                host = "localhost",
                username = "root",
                password = "kfskst",
                database = "my_data"
            )
            my_cursor = conn.cursor()
            field_names = [field[0] for field,_ in self.fields_col]
            placeholder = ",".join(["%s"] * len(self.fields_col))
            sql =f"Insert into Hospital({','.join(field_names)}) VALUES ({placeholder})"
            values = [self.vars[field].get() for field in field_names]
            my_cursor.execute(sql,values)
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success","Record has been Inserted")
    
    def update(self):
        conn = mysql.connector.connect(host="localhost", username="root",password="kfskst",database="my_data")
        my_cursor = conn.cursor()
        fields = [field[0] for field in self.fields_col if field[0] != "Reference_No"]

        set_clause = ', '.join([f"{field}=%s" for field in fields])
        sql = f"UPDATE Hospital SET {set_clause} WHERE Reference_No=%s"

        values = [self.vars[field].get() for field in fields]
        values.append(self.vars["Reference_No"].get())  # WHERE clause

        my_cursor.execute(sql, values)
        conn.commit()
        conn.close()

        self.fetch_data()
        messagebox.showinfo("Success", "Record has been updated")
            
    def fetch_data(self):
        conn= mysql.connector.connect(host="localhost",username="root",password="kfskst",database="my_data")
        my_cursor = conn.cursor()
        my_cursor.execute("select * from hospital")
        rows = my_cursor.fetchall()
        
        if len(rows)!=0:
            self.hospital_table.delete(*self.hospital_table.get_children())
            for row in rows:
                self.hospital_table.insert("",END,values=row)
        conn.close()
        
    def get_cursor(self, event=""):
        cursor_row = self.hospital_table.focus()
        content = self.hospital_table.item(cursor_row)
        row = content["values"]

        if row:
            idx=0
            for field_name, _ in self.fields_col:
                self.vars[field_name].set(row[idx])
                idx+=1
                # self.vars[field_name].set(row[idx])
            
    
    # def iPrescription(self):
    #     self.txtPrescription.delete("1.0",END)
    #     self.txtPrescription.tag_configure("highlight",font=("Times New Roman",16,"bold"),foreground="red",background="cyan",justify="center")
    #     self.txtPrescription.insert(END,"Prescription Data\n","highlight")
    def iPrescription(self):
        self.txtPrescription.delete("1.0", END)

        # Header
        self.txtPrescription.tag_configure(
            "highlight",
            font=("Times New Roman", 16, "bold"),
            foreground="red",
            background="cyan",
            justify="center"
        )
        self.txtPrescription.insert(END, "Prescription Data\n\n", "highlight")

        # Body
        for field_id, field_heading in self.fields_col:
            # Heading part
            self.txtPrescription.insert(
                END,
                f"{field_heading:<25} \t\t\t",
                "heading"
            )

            # Value part
            self.txtPrescription.insert(
                END,
                f"{self.vars[field_id].get()}\n",
                "value"
            )


    
    def idelete(self):
        conn = mysql.connector.connect(host="localhost",username="root",password="kfskst",database="my_data")
        my_cursor = conn.cursor()
        query = "Delete from hospital where Reference_No=%s"
        value = (self.vars["Reference_No"].get(),)
        my_cursor.execute(query,value)
        
        conn.commit()
        conn.close()
        self.fetch_data()
        messagebox.showinfo("Delete","Patient Record has been Deleted Successfully")
    
    def clear(self):
        for field_id,_ in self.fields_col:
            # setattr(self,field_id,"")
            self.vars[field_id].set("")
        self.txtPrescription.delete("1.0", END)
    
    def iExit(self):
        iExit = messagebox.askyesno("Hospital Management System","Confirm you want to Exit")
        if iExit > 0:
            self.root.destroy()
            return
    
    def iLogout(self):
        iLogout = messagebox.askyesno("Logout","Are you sure you want to logout")
        if iLogout > 0:
            self.root.destroy()
            return
    

def open_hospital():
    root = Tk()
    ob = Hospital(root) 
    root.mainloop()
