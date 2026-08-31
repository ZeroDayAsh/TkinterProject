from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import random, os
from tkinter import messagebox
import tempfile
from time import strftime
from app import MultiClock

class Grocery:
    def __init__(self,root):
        self.root = root
        self.root.title("Grocery Management System")
        self.root.geometry("1530x800+0+0")
        
        # ============= Variables =====================
        self.c_name = StringVar()
        self.c_phone = StringVar()
        self.bill_no = StringVar()
        z=random.randint(1000,9999)
        self.bill_no.set(z)
        self.c_email = StringVar()
        self.search_bill = StringVar()
        self.product = StringVar()
        self.prices = IntVar()
        self.qty = IntVar()
        self.sub_total = StringVar()
        self.tax_input = StringVar()
        self.total = StringVar()
        
        # Product Categories List
        self.Category = ["Select Option","Clothing","LifeStyle","Mobiles"]
        self.SubCatClothing = ["Select Clothing","Pant","T-Shirt","Shirt"]
        self.pant = ["Select Brand","Levis","Mufti","Spykar"]
        self.price_levis = 5000
        self.price_mufti = 7000
        self.price_spykar = 8000
        
        self.T_shirt = ["Select Brand",'Polo','Roadster','Jack & Jones']
        self.price_polo = 1500
        self.price_Roadster = 1800
        self.price_JackJones = 1700
        
        self.Shirt = ["Select Brand",'Peter England','Louis Philippe','Park Avenue']
        self.price_Peter = 2100
        self.price_Louis = 2700
        self.price_Park = 1740
        
        # SubCatLiefeStyle
        self.SubCatLifeStyle = ["Select Option","Bath Soap","Face Cream","Hair Oil"]
        self.Bath_Soap = ["Select Brand",'Lifebuoy',"Lux","Santoor","Pearl"]
        self.price_life = float(20)
        self.price_lux = 20
        self.price_santoor = 20
        self.price_pearl = 30
        
        self.Face_Cream = ["Select Brand",'Fair&Lovely','Ponds','Olay','Garnier']
        self.price_fair = 20
        self.price_ponds = 20
        self.price_olay = 20
        self.price_garnier = 30
        
        self.Hair_Oil = ["Select Brand",'Parachute','Jashmin','Bajaj']
        self.price_para = 25
        self.price_jashmin = 22
        self.price_bajaj = 30
        
        # SubCatMobiles
        self.SubCatMobiles = ["Select Brand","Iphone","Samsung","Xiaomi","RealMe","OnePlus","Oppo"]
        self.Iphone = ["Select Iphone Model",'Iphone_14','Iphone_15','Iphone_16','Iphone_17']
        self.price_i14 = 55000
        self.price_i15 = 60000
        self.price_i16 = 70000
        self.price_i17 = 83000
        
        self.Samsung = ["Select Samsung Model",'Samsung M16','Samsung M12','Samsung M21']
        self.price_m16 = 16000
        self.price_m12 = 12000
        self.price_m21 = 18000
        
        self.Xiomei = ["Select Xiaomi Model",'Redme-11','Redme-12','RedmePro']
        self.price_r11 = 11000
        self.price_r12 = 12000
        self.price_rpro = 9000
        
        self.RealMe = ["Select RealMe Model",'RealMe 12','RealMe 13','RealMe Pro']
        self.price_rel12 = 22000
        self.price_rel13 = 25000
        self.price_relpro = 30000
        
        self.OnePlus = ["Select OnePlus Model",'OnePlus1','OnePlus2','OnePlus3']
        self.price_one1 = 45000
        self.price_one2 = 60000
        self.price_one3 = 45800
        
        self.Oppo = ["Select Oppo Model",'OPPO Reno14 5G','OPPO Reno15 5G','OPPO Find X93']
        self.price_oppo14 = 38000
        self.price_oppo15 = 46000
        self.price_ofind = 80000
        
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
        
        # Title
        lb_title = Label(self.root,text="BILLING SOFTWARE USING PYTHON", font=("times new roman",35,"bold"),fg="red",bg="white")
        lb_title.place(x=0,y=130,width=1530,height=45)
        
        def time(): 
            string = strftime("%H:%M:%S %p")
            lb_time.config(text = string)
            lb_time.after(1000, time)
            
        lb_time = Label(lb_title,font=("times new roman",16,"bold"),background="white",fg="blue")
        lb_time.place(x=0,y=0,width=120,height=45)
        time()
        
        # Main Frame
        Main_Frame = Frame(self.root,bd=5,relief=GROOVE,bg="white")
        Main_Frame.place(x=0,y=175,width=1530,height=620)
        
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
        Product_Frame = LabelFrame(Main_Frame,text="Product",font=("Times new roman",12,"bold"),bd=2,fg="red",bg="white")
        Product_Frame.place(x=370,y=5,width=620,height=140)
        
        ### Category
        self.lb_categories = Label(Product_Frame,text="Select Category: ",font=("arial",12,"bold"),bg="white",bd=4)
        self.lb_categories.grid(row=0,column=0,sticky=W,padx=5,pady=2)
        
        self.Combo_Category = ttk.Combobox(Product_Frame,value=self.Category,font=("arial",10,"bold"),width=24,state="readonly")
        self.Combo_Category.current(0)
        self.Combo_Category.grid(row=0,column=1,sticky=W,padx=5,pady=2)
        self.Combo_Category.bind("<<ComboboxSelected>>",self.Categories)
        
        ### Sub Category
        self.lb_subcategories = Label(Product_Frame,text="Subcategory: ",font=("arial",12,"bold"),bg="white",bd=4)
        self.lb_subcategories.grid(row=1,column=0,sticky=W,padx=5,pady=2)
        
        self.ComboSubCategory = ttk.Combobox(Product_Frame,value=[""],font=("arial",10,"bold"),width=24,state="readonly")
        self.ComboSubCategory.grid(row=1,column=1,sticky=W,padx=5,pady=2)
        self.ComboSubCategory.bind("<<ComboboxSelected>>",self.Product_add)
        
        ### Product Name
        self.lb_product = Label(Product_Frame,text="Product Name: ",font=("arial",12,"bold"),bg="white",bd=4)
        self.lb_product.grid(row=2,column=0,sticky=W,padx=5,pady=2)
        
        self.Combo_Product = ttk.Combobox(Product_Frame,textvariable=self.product,font=("arial",10,"bold"),width=24,state="readonly")
        self.Combo_Product.grid(row=2,column=1,sticky=W,padx=5,pady=2)
        self.Combo_Product.bind("<<ComboboxSelected>>",self.price) 
        
        ### Price
        self.lb_price = Label(Product_Frame,text="Price:",font=("arial",12,"bold"),bg="white",bd=4)
        self.lb_price.grid(row=0,column=2,sticky=W,padx=5,pady=2)
        
        self.Combo_Price = ttk.Combobox(Product_Frame,textvariable=self.prices,font=("arial",10,"bold"),width=24,state="readonly")
        self.Combo_Price.grid(row=0,column=3,sticky=W,padx=5,pady=2) 
        
        ### Quantity
        self.lb_quantity = Label(Product_Frame,text="Qty:",font=("arial",12,"bold"),bg="white",bd=4)
        self.lb_quantity.grid(row=1,column=2,sticky=W,padx=5,pady=2)
        
        self.txtQuantity = ttk.Entry(Product_Frame,textvariable=self.qty,font=("times new roman",10,"bold"),width=26)
        self.txtQuantity.grid(row=1,column=3,sticky=W,padx=5,pady=2)
        
        ## Middle Frame
        MiddleFrame = Frame(Main_Frame)
        MiddleFrame.place(x=10,y=150,width=980,height=340)
        
        ### Image6
        img6 = Image.open('img/6.jpg').resize((490,340),Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)
        lb_img6 = Label(MiddleFrame,image=self.photoimg6)
        lb_img6.place(x=0,y=0,width=490,height=340) 
        
         #### Image7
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
        
        self.BtnAddToCart = Button(Btn_Frame,command=self.AddItem,height=2,text="Add to Cart",font=("arial",15,"bold"),bg="#2563EB",fg="white",width=15,relief="raised",cursor="hand2")
        self.BtnAddToCart.grid(row=0,column=0,sticky=W)
        
        self.BtnGenerateBill = Button(Btn_Frame,command=self.gen_bill,height=2,text="Generate Bill",font=("arial",15,"bold"),bg="#0D9488",fg="white",width=15,relief="raised",cursor="hand2")
        self.BtnGenerateBill.grid(row=0,column=1,sticky=W)

        self.BtnSaveBill = Button(Btn_Frame,command=self.save_bill,height=2,text="Save Bill",font=("arial",15,"bold"),bg="#16A34A",fg="white",width=15,relief="raised",cursor="hand2")
        self.BtnSaveBill.grid(row=0,column=2,sticky=W)

        self.BtnPrint = Button(Btn_Frame,command=self.iPrint,height=2,text="Print",font=("arial",15,"bold"),bg="#F59E0B",fg="white",width=15,relief="raised",cursor="hand2")
        self.BtnPrint.grid(row=0,column=3,sticky=W)

        self.BtnClear = Button(Btn_Frame,command=self.clear,height=2,text="Clear",font=("arial",15,"bold"),bg="#DC2626",fg="white",width=15,relief="raised",cursor="hand2")
        self.BtnClear.grid(row=0,column=4,sticky=W) 

        self.BtnExit = Button(Btn_Frame,command=self.iExit,height=2,text="Exit",font=("arial",15,"bold"),bg="#475569",fg="white",width=15,relief="raised",cursor="hand2")
        self.BtnExit.grid(row=0,column=5,sticky=W)
        self.welcome()
        
        self.l = []
        
    # ========================== Function Declaration =========================================
    
    def AddItem(self):
        Tax = 1
        self.n = self.prices.get()
        self.m = self.qty.get() * self.n
        self.l.append(self.m)
        if self.product.get() == "":
            messagebox.showerror("Error","Please Select the Product Name")
        else:
            self.textarea.insert(END,f"\n {self.product.get()}\t\t\t{self.qty.get()}\t\t{self.m}")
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
        
        
    
    def Categories(self,event=""):
        if self.Combo_Category.get() == "Clothing":
            self.ComboSubCategory.config(value=self.SubCatClothing)
            self.ComboSubCategory.current(0)    
        if self.Combo_Category.get() == "LifeStyle":
            self.ComboSubCategory.config(value=self.SubCatLifeStyle)
            self.ComboSubCategory.current(0)    
        if self.Combo_Category.get() == "Mobiles":
            self.ComboSubCategory.config(value=self.SubCatMobiles)
            self.ComboSubCategory.current(0) 
            
    def Product_add(self,event=""):
        
        # Clothing
        if self.ComboSubCategory.get() == "Pant":
            self.Combo_Product.config(value=self.pant)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "T-Shirt":
            self.Combo_Product.config(value=self.T_shirt)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "Shirt":
            self.Combo_Product.config(value=self.Shirt)
            self.Combo_Product.current(0) 
                
        # LifeStyle
        if self.ComboSubCategory.get() == "Bath Soap":
            self.Combo_Product.config(value=self.Bath_Soap)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "Face Cream":
            self.Combo_Product.config(value=self.Face_Cream)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "Hair Oil":
            self.Combo_Product.config(value=self.Hair_Oil)
            self.Combo_Product.current(0) 
            
        # Mobiles
        if self.ComboSubCategory.get() == "Iphone":
            self.Combo_Product.config(value=self.Iphone)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "Samsung":
            self.Combo_Product.config(value=self.Samsung)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "Xiomei":
            self.Combo_Product.config(value=self.Xiomei)
            self.Combo_Product.current(0) 
        if self.ComboSubCategory.get() == "RealMe":
            self.Combo_Product.config(value=self.RealMe)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "OnePlus":
            self.Combo_Product.config(value=self.OnePlus)
            self.Combo_Product.current(0)    
        if self.ComboSubCategory.get() == "Oppo":
            self.Combo_Product.config(value=self.Oppo)
            self.Combo_Product.current(0) 

    def price(self, event=""):
        # Pant
        if self.Combo_Product.get() == "Levis":
            self.Combo_Price.config(value=self.price_levis)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Mufti":
            self.Combo_Price.config(value=self.price_mufti)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Spykar":
            self.Combo_Price.config(value=self.price_spykar)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # T-Shirt
        if self.Combo_Product.get() == "Polo":
            self.Combo_Price.config(value=self.price_levis)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Roadster":
            self.Combo_Price.config(value=self.price_Roadster)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Jack&Jones":
            self.Combo_Price.config(value=self.price_JackJones)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Shirt
        if self.Combo_Product.get() == "Peter England":
            self.Combo_Price.config(value=self.price_Peter)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Louis Phillipe":
            self.Combo_Price.config(value=self.price_Louis)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Park Avenue":
            self.Combo_Price.config(value=self.price_Park)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Bath Soap
        if self.Combo_Product.get() == "LifeBoye":
            self.Combo_Price.config(value=self.price_life)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Lux":
            self.Combo_Price.config(value=self.price_lux)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Santoor":
            self.Combo_Price.config(value=self.price_santoor)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "Pearl":
            self.Combo_Price.config(value=self.price_pearl)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Face Cream
        if self.Combo_Product.get() == "Fair&Lovely":
            self.Combo_Price.config(value=self.price_fair)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Ponds":
            self.Combo_Price.config(value=self.price_ponds)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Olay":
            self.Combo_Price.config(value=self.price_olay)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "Garnier":
            self.Combo_Price.config(value=self.price_garnier)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Hair Oil
        if self.Combo_Product.get() == "Parachute":
            self.Combo_Price.config(value=self.price_para)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Jashmin":
            self.Combo_Price.config(value=self.price_jashmin)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Bajaj":
            self.Combo_Price.config(value=self.price_bajaj)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Iphone
        if self.Combo_Product.get() == "Iphone_14":
            self.Combo_Price.config(value=self.price_i14)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "Iphone_15":
            self.Combo_Price.config(value=self.price_i15)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "Iphone_16":
            self.Combo_Price.config(value=self.price_i16)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "Iphone_17":
            self.Combo_Price.config(value=self.price_i17)
            self.Combo_Price.current(0)
            self.qty.set(1)

        # Samsung
        if self.Combo_Product.get() == "Samsung M16":
            self.Combo_Price.config(value=self.price_m16)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Samsung M12":
            self.Combo_Price.config(value=self.price_m12)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "Samsung M21":
            self.Combo_Price.config(value=self.price_m21)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Redme
        if self.Combo_Product.get() == "Redme-11":
            self.Combo_Price.config(value=self.price_r11)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "Redme-12":
            self.Combo_Price.config(value=self.price_r12)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        if self.Combo_Product.get() == "RedmePro":
            self.Combo_Price.config(value=self.price_rpro)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # RealMe
        if self.Combo_Product.get() == "RealMe 12":
            self.Combo_Price.config(value=self.price_rel12)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "RealMe 13":
            self.Combo_Price.config(value=self.price_rel13)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "RealMe Pro":
            self.Combo_Price.config(value=self.price_relpro)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # One Plus
        if self.Combo_Product.get() == "OnePlus1":
            self.Combo_Price.config(value=self.price_one1)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "OnePlus2":
            self.Combo_Price.config(value=self.price_one2)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "OnePlus3":
            self.Combo_Price.config(value=self.price_one3)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
        # Oppo
        if self.Combo_Product.get() == "OPPO Reno14 5G":
            self.Combo_Price.config(value=self.price_oppo14)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "OPPO Reno15 5G":
            self.Combo_Price.config(value=self.price_oppo15)
            self.Combo_Price.current(0)
            self.qty.set(1)

        if self.Combo_Product.get() == "OPPO Find X93":
            self.Combo_Price.config(value=self.price_ofind)
            self.Combo_Price.current(0)
            self.qty.set(1)
            
if __name__ == "__main__":
    root = Tk()
    app = Grocery(root)
    root.mainloop()
    
