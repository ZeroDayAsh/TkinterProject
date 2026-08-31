from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import random, os, tempfile
from tkinter import messagebox
from time import strftime   
from product_data import (
    Category,
    CATEGORY_SUB,
    SUBCATEGORY_PRODUCTS,
    PRODUCT_PRICE
)


class Grocery:
    def __init__(self, root):
        self.root = root
        self.root.title("Grocery Management System")
        self.root.geometry("1530x800+0+0")

        # ================= Variables =================
        self.c_name = StringVar()
        self.c_phone = StringVar()
        self.c_email = StringVar()
        self.search_bill = StringVar()
        self.product = StringVar()
        self.prices = IntVar()
        self.qty = IntVar()
        self.sub_total = StringVar()
        self.tax_input = StringVar()
        self.total = StringVar()

        self.bill_no = StringVar()
        self.bill_no.set(str(random.randint(1000, 9999)))

        # ================= CATEGORY DATA =================
        self.Category = ["Select Option", "Clothing", "LifeStyle", "Mobiles"]

        self.SUBCATEGORY_PRODUCTS = {
            "Pant": ["Levis", "Mufti", "Spykar"],
            "T-Shirt": ["Polo", "Roadster", "Jack&Jones"],
            "Shirt": ["Peter England", "Louis Phillipe", "Park Avenue"],

            "Bath Soap": ["LifeBoye", "Lux", "Santoor", "Pearl"],
            "Face Cream": ["Fair&Lovely", "Ponds", "Olay", "Garnier"],
            "Hair Oil": ["Parachute", "Jashmin", "Bajaj"],

            "Iphone": ["Iphone_14", "Iphone_15", "Iphone_16", "Iphone_17"],
            "Samsung": ["Samsung M16", "Samsung M12", "Samsung M21"],
            "Xiomei": ["Redme-11", "Redme-12", "RedmePro"],
            "RealMe": ["RealMe 12", "RealMe 13", "RealMe Pro"],
            "OnePlus": ["OnePlus1", "OnePlus2", "OnePlus3"],
            "Oppo": ["OPPO Reno14 5G", "OPPO Reno15 5G", "OPPO Find X93"]
        }

        self.CATEGORY_SUB = {
            "Clothing": ["Pant", "T-Shirt", "Shirt"],
            "LifeStyle": ["Bath Soap", "Face Cream", "Hair Oil"],
            "Mobiles": ["Iphone", "Samsung", "Xiomei", "RealMe", "OnePlus", "Oppo"]
        }

        self.PRODUCT_PRICE = {
            "Levis": 5000, "Mufti": 7000, "Spykar": 8000,
            "Polo": 1500, "Roadster": 1800, "Jack&Jones": 1700,
            "Peter England": 2100, "Louis Phillipe": 2700, "Park Avenue": 1740,
            "LifeBoye": 20, "Lux": 20, "Santoor": 20, "Pearl": 30,
            "Fair&Lovely": 20, "Ponds": 20, "Olay": 20, "Garnier": 30,
            "Parachute": 25, "Jashmin": 22, "Bajaj": 30,
            "Iphone_14": 55000, "Iphone_15": 60000, "Iphone_16": 70000, "Iphone_17": 83000,
            "Samsung M16": 16000, "Samsung M12": 12000, "Samsung M21": 18000,
            "Redme-11": 11000, "Redme-12": 12000, "RedmePro": 9000,
            "RealMe 12": 22000, "RealMe 13": 25000, "RealMe Pro": 30000,
            "OnePlus1": 45000, "OnePlus2": 60000, "OnePlus3": 45800,
            "OPPO Reno14 5G": 38000, "OPPO Reno15 5G": 46000, "OPPO Find X93": 80000
        }
        # Image1
        img1 = Image.open('img/1.jpg').resize((306,130),Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        lb_img1 = Label(self.root,image=self.photoimg1)
        lb_img1.place(x=0,y=0,width=306,height=130) 
        
         # Image2
        img2 = Image.open('img/2.jpg').resize((306,130),Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lb_img2 = Label(self.root,image=self.photoimg2)
        lb_img2.place(x=306,y=0,width=306,height=130) 
        
        # Image3
        img3 = Image.open('img/3.jpg').resize((306,130),Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        lb_img3 = Label(self.root,image=self.photoimg3)
        lb_img3.place(x=612,y=0,width=306,height=130) 
        
        # Image4
        img4 = Image.open('img/4.jpg').resize((306,130),Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        lb_img4 = Label(self.root,image=self.photoimg4)
        lb_img4.place(x=918,y=0,width=306,height=130) 
        
        # Image4
        img5 = Image.open('img/5.jpg').resize((306,130),Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        lb_img5 = Label(self.root,image=self.photoimg5)
        lb_img5.place(x=1224,y=0,width=306,height=130) 
        # ================= TITLE =================
        lb_title = Label(self.root, text="BILLING SOFTWARE USING PYTHON",font=("times new roman", 35, "bold"), fg="red", bg="white")
        lb_title.place(x=0, y=130, width=1530, height=45)

        def time():
            lb_time.config(text=strftime("%H:%M:%S %p"))
            lb_time.after(1000, time)

        lb_time = Label(lb_title, font=("times new roman", 16, "bold"),bg="white", fg="purple")
        lb_time.place(x=0, y=0, width=120, height=45)
        time()

        # ================= FRAMES =================
        Main_Frame = Frame(self.root, bd=5, relief=GROOVE, bg="white")
        Main_Frame.place(x=0, y=175, width=1530, height=620)
        
        ## Customer Label Frame
        Cust_Frame = LabelFrame(Main_Frame,text="Customer",font=("Times new roman",12,"bold"),bd=2,fg="red",bg="white")
        Cust_Frame.place(x=10,y=5,width=350,height=140)    
        
        ### Mobile No
        self.lb_mobile = Label(Cust_Frame,text="Mobile No.: ",font=("times new roman",12,"bold"),bg="white")
        self.lb_mobile.grid(row=0,column=0,sticky=W,padx=5,pady=2)
        
        self.entry_mob = ttk.Entry(Cust_Frame,textvariable=self.c_phone,font=("times new roman",12,"bold"),width=24)
        self.entry_mob.grid(row=0,column=1)   
        
        
        ### Customer Name
        self.lb_CustName = Label(Cust_Frame,text="Customer Name: ",font=("times new roman",12,"bold"),bg="white")
        self.lb_CustName.grid(row=1,column=0,sticky=W,padx=5,pady=2)
        
        self.txtCustName = ttk.Entry(Cust_Frame,textvariable=self.c_name,font=("times new roman",12,"bold"),width=24)
        self.txtCustName.grid(row=1,column=1)   
        
        
        ### Email
        self.lb_Email = Label(Cust_Frame,text="Email: ",font=("times new roman",12,"bold"),bg="white")
        self.lb_Email.grid(row=2,column=0,sticky=W,padx=5,pady=2)
        
        self.txtEmail = ttk.Entry(Cust_Frame,textvariable=self.c_email,font=("times new roman",12,"bold"),width=24)
        self.txtEmail.grid(row=2,column=1)  

        ## Product LabelFrame
        Product_Frame = LabelFrame(Main_Frame, text="Product", font=("Times new roman", 12, "bold"),bd=2, fg="red", bg="white")
        Product_Frame.place(x=370, y=5, width=620, height=140)

        Label(Product_Frame, text="Select Category: ", font=("arial", 12, "bold"),bg="white").grid(row=0, column=0, padx=5, pady=2)

        self.Combo_Category = ttk.Combobox(Product_Frame, values=Category,state="readonly", width=24)
        self.Combo_Category.current(0)
        self.Combo_Category.grid(row=0, column=1)
        self.Combo_Category.bind("<<ComboboxSelected>>", self.Categories)

        Label(Product_Frame, text="Subcategory: ", font=("arial", 12, "bold"),bg="white").grid(row=1, column=0,sticky=W,padx=5,pady=2)

        self.ComboSubCategory = ttk.Combobox(Product_Frame, state="readonly", width=24)
        self.ComboSubCategory.grid(row=1, column=1)
        self.ComboSubCategory.bind("<<ComboboxSelected>>", self.Product_add)

        Label(Product_Frame, text="Product Name: ", font=("arial", 12, "bold"),bg="white").grid(row=2, column=0,sticky=W,padx=5,pady=2)

        self.Combo_Product = ttk.Combobox(Product_Frame, textvariable=self.product,state="readonly", width=24)
        self.Combo_Product.grid(row=2, column=1)
        self.Combo_Product.bind("<<ComboboxSelected>>", self.price)

        Label(Product_Frame, text="Price:", font=("arial", 12, "bold"),bg="white").grid(row=0, column=2,sticky=W,padx=5,pady=2)

        self.Combo_Price = ttk.Entry(Product_Frame, textvariable=self.prices, width=26)
        self.Combo_Price.grid(row=0, column=3)

        Label(Product_Frame, text="Qty:", font=("arial", 12, "bold"),bg="white").grid(row=1, column=2,sticky=W,padx=5,pady=2)

        ttk.Entry(Product_Frame, textvariable=self.qty, width=26).grid(row=1, column=3)

        # ================= BILL AREA =================
        RightFrame = LabelFrame(Main_Frame, text="Bill Area",font=("Courier", 12, "bold"),bg="white", fg="red")
        RightFrame.place(x=1000, y=45, width=480, height=440)

        self.textarea = Text(RightFrame, font=("Courier", 12, "bold"),bg="white", fg="blue")
        self.textarea.pack(fill=BOTH, expand=1)

        self.welcome()
        self.l = []
        
                
        ## Middle Frame
        MiddleFrame = Frame(Main_Frame)
        MiddleFrame.place(x=10,y=150,width=980,height=340)
        
        ### Image6
        img6 = Image.open('img/6.jpg').resize((490,340),Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)
        lb_img6 = Label(MiddleFrame,image=self.photoimg6)
        lb_img6.place(x=0,y=0,width=490,height=340) 
        
        ### Image7
        img7 = Image.open('img/7.jpg').resize((490,340),Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)
        lb_img7 = Label(MiddleFrame,image=self.photoimg7)
        lb_img7.place(x=490,y=0,width=490,height=340) 
        
        ## Search Frame
        Search_Frame = Frame(Main_Frame, bd=2, bg="white")
        Search_Frame.place(x=1020,y=15,width=500,height=40)
        
        ### Search
        self.lbBill = Label(Search_Frame,font=("arial",12,"bold"),bg="orangered",fg="white",text="Bill Number")
        self.lbBill.grid(row=0,column=0,sticky=W,padx=1)
        self.txt_Entry_Search=ttk.Entry(Search_Frame,textvariable=self.search_bill,font=("arial",10,"bold"),width=24)
        self.txt_Entry_Search.grid(row=0,column=1,sticky=W,padx=5,pady=2)
        
        ### Search Button
        self.BtnSearch = Button(Search_Frame,command=self.find_bill,width=15,text="Search",font=("arial",10,"bold"),bg="#16A34A",fg="white",relief="raised",cursor="hand2")
        self.BtnSearch.grid(row=0,column=2)
        
        ## RightFrame Bill Area
        RightLabelFrame = LabelFrame(Main_Frame,text="Bill Area",font=("times new roman",12,"bold"),bg="white",fg="red")
        RightLabelFrame.place(x=1000,y=45,width=480,height=440)
        
        scroll_y = Scrollbar(RightLabelFrame,orient=VERTICAL)
        self.textarea = Text(RightLabelFrame,yscrollcommand=scroll_y.set,font=("times new roman",12,"bold"),bg="white",fg="blue")
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_y.config(command=self.textarea.yview)
        self.textarea.pack(fill=BOTH,expand=1)
        
        ## Bill Counter LabelFrame
        Bottom_Frame = LabelFrame(Main_Frame,text="Bill Counter",font=("times new roman",12,"bold"),fg="red",bg="white")
        Bottom_Frame.place(x=0,y=485,width=1520,height=125)
        
        ### Sub Total
        self.lb_SubTotal = Label(Bottom_Frame,text="Sub Total: ",font=("times new roman",12,"bold"),bg="white")
        self.lb_SubTotal.grid(row=0,column=0,sticky=W,padx=5,pady=2)
        
        self.txtSubTotal = ttk.Entry(Bottom_Frame,textvariable=self.sub_total,font=("arial",10,"bold"),width=24)
        self.txtSubTotal.grid(row=0,column=1)   
        
        ### Government Tax
        self.lb_tax = Label(Bottom_Frame,text="Government Tax: ",font=("times new roman",12,"bold"),bg="white")
        self.lb_tax.grid(row=1,column=0,sticky=W,padx=5,pady=2)
        
        self.txt_tax = ttk.Entry(Bottom_Frame,textvariable=self.tax_input,font=("arial",10,"bold"),width=24)
        self.txt_tax.grid(row=1,column=1,sticky=W,padx=5,pady=2)   
        
        ### Total
        self.lb_total = Label(Bottom_Frame,text="Total: ",font=("times new roman",12,"bold"),bg="white")
        self.lb_total.grid(row=2,column=0,sticky=W,padx=5,pady=2)
        
        self.txtTotal = ttk.Entry(Bottom_Frame,textvariable=self.total,font=("arial",10,"bold"),width=24)
        self.txtTotal.grid(row=2,column=1,sticky=W,padx=5,pady=2)  
        
        ### Button Frame
        Btn_Frame = Frame(Bottom_Frame,bd=2,bg="white")
        Btn_Frame.place(x=350,y=5)
        
        buttons = [
            ("Add to Cart", self.AddItem, "#2563EB"),
            ("Generate Bill", self.gen_bill, "#0D9488"),
            ("Save Bill", self.save_bill, "#16A34A"),
            ("Print", self.iPrint, "#F59E0B"),
            ("Clear", self.clear, "#DC2626"),
            ("Exit", self.iExit, "#475569")
        ]

        for col, (text, cmd, color) in enumerate(buttons):
            btn = Button(Btn_Frame,command=cmd,text=text,height=2,width=15,font=("arial", 15, "bold"),bg=color,fg="white",relief="raised",cursor="hand2")
            btn.grid(row=0, column=col, sticky=W, padx=2)
            self.welcome()

    # ================= FUNCTIONS =================
    def Categories(self, event=""):
        cat = self.Combo_Category.get()
        if cat in self.CATEGORY_SUB:
            self.ComboSubCategory.config(values=self.CATEGORY_SUB[cat])
            self.ComboSubCategory.current(0)

    def Product_add(self, event=""):
        sub = self.ComboSubCategory.get()
        if sub in self.SUBCATEGORY_PRODUCTS:
            self.Combo_Product.config(values=self.SUBCATEGORY_PRODUCTS[sub])
            self.Combo_Product.current(0)

    def price(self, event=""):
        prod = self.Combo_Product.get()
        if prod in self.PRODUCT_PRICE:
            self.prices.set(self.PRODUCT_PRICE[prod])
            self.qty.set(1)
            
    def AddItem(self):
        Tax = 1
        self.n = self.prices.get()
        self.m = self.qty.get() * self.n
        self.l.append(self.m)
        if self.product.get() == "":
            messagebox.showerror("Error","Please Select the Product Name")
        else:
            self.textarea.insert(END,f"\n {self.product.get():<30}{self.qty.get():<20}{self.m}")
            self.sub_total.set(str('Rs. %.2f'%(sum(self.l))))
            self.tax_input.set(str('Rs. %.2f'%((((sum(self.l))-(self.prices.get()))*Tax)/100)))
            self.total.set(str('Rs. %.2f'%(((sum(self.l)) + ((((sum(self.l)) - (self.prices.get()))*Tax)/100)))))
     
    def gen_bill(self):
        if self.product.get() == "":
            messagebox.errorbox("Error","Please Add Product to Cart")
        else:
            text = self.textarea.get(10.0,(10.0+float(len(self.l)))) 
            self.welcome()
            self.textarea.insert(END,f"\n{text}")
            self.textarea.insert(END,"\n================================================")  
            self.textarea.insert(END,f"\n Sub Amount:\t\t\t{self.sub_total.get()}")
            self.textarea.insert(END,f"\n Tax Amount:\t\t\t{self.tax_input.get()}")
            self.textarea.insert(END,f"\n Total Amount:\t\t\t{self.total.get()}")
            self.textarea.insert(END,"\n================================================")  
            
    def save_bill(self):
        op = messagebox.askyesno("Save","Do you want to save the Bill?")
        if op>0:
            self.bill_data = self.textarea.get(1.0,END)
            f1 = open('bills/'+str(self.bill_no.get())+".txt","w")
            f1.write(self.bill_data)
            op = messagebox.showinfo("Save",f"Bill No:{self.bill_no.get()} Saved Successfully!")    
            f1.close()
            
    def iPrint(self):
        q = self.textarea.get(1.0,END)
        filename=tempfile.mktemp('.txt')
        open(filename,'w').write(q)
        os.startfile(filename,"print")
        
    def clear(self):
        self.textarea.delete(1.0,END)
        self.c_name.set("")
        self.c_phone.set("")
        self.c_email.set("")
        self.bill_no.set("")
        self.search_bill.set("")
        self.product.set("")
        self.prices.set(0)
        self.qty.set(0)
        self.l=[0]
        self.sub_total.set("")
        self.tax_input.set("")
        self.total.set("")
        self.welcome()
    
    def iExit(self):
        op = messagebox.askyesno("Exit","Do you want to quit the application?")
        if op > 0:
            self.root.destroy()
            
    def find_bill(self):
        found = "no"
        for i in os.listdir("bills/"):
            if i.split('.')[0] == self.search_bill.get():
                f1 = open(f"bills/{i}",'r')
                self.textarea.delete(1.0,END)
                for d in f1:
                    self.textarea.insert(END,d)
                f1.close()
                found = "yes"
        if found=="no":
            messagebox.showerror("Error","Invalid Bill No")

    def welcome(self):
        self.textarea.delete(1.0,END)
        self.textarea.insert(END,"\t\t Welcome to Mini Mall\n")
        self.textarea.insert(END,f"\n Bill Number: {self.bill_no.get()}")
        self.textarea.insert(END,f"\n Customer Name: {self.c_name.get()}")
        self.textarea.insert(END,f"\n Mobile Number: {self.c_phone.get()}")
        self.textarea.insert(END,f"\n Customer Email: {self.c_email.get()}")
        
        self.textarea.insert(END,"\n================================================")
        self.textarea.insert(END,f"\n Products\t\t\tQty\t\tPrice")
        self.textarea.insert(END,"\n================================================")

# ================= RUN =================
if __name__ == "__main__":
    root = Tk()
    app = Grocery(root)
    root.mainloop()
