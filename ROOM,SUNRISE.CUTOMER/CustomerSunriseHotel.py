from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import random
import mysql.connector
from tkinter import messagebox



class Customer_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Sunrise Hotel Management System")
        self.root.geometry("1295x550+230+220")
        print("Customer Window Opened")


#Customer Variable
#This helps me generate a different reference number for each customer everytime they want to make a booking. 
#I used the random library to generate a number between 1000 and 9999
        self.var_ref = StringVar()
        x = random.randint(1000,9999)
        self.var_ref.set(str(x))
        
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_mobile = StringVar()
        self.var_email = StringVar()
        self.var_address = StringVar()
        self.var_gender = StringVar()
        self.var_nationality = StringVar()
        self.var_idproof = StringVar()
        self.var_postcode = StringVar()
        self.var_Searchby = StringVar()

#CustomerDetailHeading
        label_title = Label(self.root, text = "Customer Details", font = ("times new roman",18,"bold"), bg = 'black', fg = 'gold', bd = 4, relief = RIDGE)
        label_title.place( x= 0, y =0, width = 1295, height =50)

#CustomerDetailLabelFrame
        labelframeleft = LabelFrame(self.root, bd = 2, relief = RIDGE, text ="Customer Details",font = ("times new roman",15,"bold"), padx = 2)
        labelframeleft.place( x=5, y=50, width = 425, height = 490)

#CustomerLabelAndEntry
#Customer Reference
        label_customer_reference = Label(labelframeleft, text = "Customer Reference",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_reference.grid(row = 0, column = 0, sticky = W)

        entry_reference = Entry(labelframeleft, textvariable=self.var_ref, width = 22, font = ("times new roman",13,"bold"), state = "readonly") #State ="readonly doesn't allow the user to change the reference number thats generated"
        entry_reference.grid(row = 0, column = 1, padx = 2, pady = 6)

#CustomerFirstName
        label_customer_first_name = Label(labelframeleft, text = "Customer First Name",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_first_name.grid(row = 1, column = 0, sticky = W)

        entry_first_name = Entry(labelframeleft, textvariable=self.var_fname, width = 22, font = ("times new roman",13,"bold"))
        entry_first_name.grid(row = 1, column = 1, padx = 2, pady = 6)

#CustomerLastName
        label_customer_last_name = Label(labelframeleft, text = "Customer Last Name",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_last_name.grid(row = 2, column = 0, sticky = W)

        entry_last_name = Entry(labelframeleft, textvariable=self.var_lname, width = 22, font = ("times new roman",13,"bold"))
        entry_last_name.grid(row = 2, column = 1, padx = 2, pady = 6)

#CustomerPhone number
        label_customer_phone = Label(labelframeleft, text = "Customer Phone",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_phone.grid(row = 3, column = 0, sticky = W)

        entry_phone = Entry(labelframeleft, textvariable=self.var_mobile, width = 22, font = ("times new roman",13,"bold"))
        entry_phone.grid(row = 3, column = 1, padx = 2, pady = 6)

#CustomerEmail
        label_customer_email = Label(labelframeleft, text = "Customer Email",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_email.grid(row = 4, column = 0, sticky = W)

        entry_email = Entry(labelframeleft, textvariable=self.var_email, width = 22, font = ("times new roman",13,"bold"))
        entry_email.grid(row = 4, column = 1, padx = 2, pady = 6)

#Customer Address
        label_customer_address = Label(labelframeleft, text = "Customer Address",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_address.grid(row = 5, column = 0, sticky = W)

        entry_address = Entry(labelframeleft, textvariable=self.var_address, width = 22, font = ("times new roman",13,"bold"))
        entry_address.grid(row = 5, column = 1, padx = 2, pady = 6)

#Customer gender 
        label_customer_gender = Label(labelframeleft, text = "Customer Gender",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_gender.grid(row = 6, column = 0, sticky = W)

        entry_gender = ttk.Combobox(labelframeleft, textvariable=self.var_gender, width = 20, font = ("times new roman",13,"bold"), state="readonly")
        entry_gender["values"] = ("Male", "Female", "Other")
        entry_gender.grid(row = 6, column = 1, padx = 2, pady = 6)
#Customer Nationality
        label_customer_nationality = Label(labelframeleft, text = "Customer Nationality",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_nationality.grid(row = 7, column = 0, sticky = W)

        entry_nationality = ttk.Combobox(labelframeleft, textvariable=self.var_nationality, width = 20, font = ("times new roman",13,"bold"), state="readonly")
        entry_nationality["values"] = ("American", "British", "Canadian", "Australian", "Other")
        entry_nationality.grid(row = 7, column = 1, padx = 2, pady = 6)
        
#Customer ID Proof Type
        label_customer_id_proof = Label(labelframeleft, text = "Customer ID Proof",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_id_proof.grid(row = 8, column = 0, sticky = W)

        entry_id_proof = ttk.Combobox(labelframeleft, textvariable=self.var_idproof, width = 20, font = ("times new roman",13,"bold"), state="readonly")
        entry_id_proof["values"] = ("Passport", "Driver's License", "National ID", "Other")
        entry_id_proof.grid(row = 8, column = 1, padx = 2, pady = 6)

#Customer PostCode
        label_customer_postcode = Label(labelframeleft, text = "Customer PostCode",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_postcode.grid(row = 9, column = 0, sticky = W)

        entry_postcode = Entry(labelframeleft, textvariable=self.var_postcode, width = 22, font = ("times new roman",13,"bold"))
        entry_postcode.grid(row = 9, column = 1, padx = 2, pady = 6)

#ExtraButtons
        
        button_frame = Frame(labelframeleft, bd = 2, relief = RIDGE)
        button_frame.place(x = 0, y= 400, width = 412, height = 40)

        buttonAdd = Button(button_frame, text = "Add", command = self.add_data, font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonAdd.grid(row = 0, column = 0, padx = 1)

        buttonUpdate = Button(button_frame, text = "Update", command = self.update,  font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonUpdate.grid(row = 0, column = 1, padx = 1)

        buttonDelete = Button(button_frame, text = "Delete", command= self.delete, font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonDelete.grid(row = 0, column = 2, padx = 1)

        buttonReset = Button(button_frame, text = "Reset",  command = self.reset,font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonReset.grid(row = 0, column = 3, padx = 1)
        

#View Details and search system     
        table_frame  = LabelFrame(self.root, bd = 2, relief = RIDGE, text = "View Details And Search System", font = ("Times New Roman", 15, "bold"), padx = 2)
        table_frame.place (x=435, y =50, width  =860 , height  =490)

        label_SearchBy = Label(table_frame, text = "Search By:",font = ("times new roman",12,"bold"), bg = 'red', fg = 'white')
        label_SearchBy.grid(row = 0, column = 0, sticky = W)

        entry_SearchBy = ttk.Combobox(table_frame, textvariable=self.var_Searchby, width = 24, font = ("times new roman",13,"bold"), state="readonly")
        entry_SearchBy["values"] = ("Mobile Number", "Reference", "Other")
        entry_SearchBy.grid(row = 0, column = 1, padx = 2, pady = 6)

        entry_Search = Entry(table_frame, width = 24, font = ("times new roman",13,"bold"))
        entry_Search.grid(row = 0, column = 2, padx = 2, pady = 6)

        button_Search = Button(table_frame, text = "Search", width = 10, font = ("arial", 11, "bold"), bg = "black", fg = "gold")
        button_Search.grid(row = 0, column = 4 ,padx = 1)

        button_ShowAll = Button(table_frame, text = "Show All", width = 10, font = ("arial", 11, "bold"), bg = "black", fg = "gold")
        button_ShowAll.grid(row = 0, column = 5 ,padx = 1)

#Show Data Table
        details_table = Frame(table_frame, bd = 2, relief = RIDGE)
        details_table.place (x = 0, y =50, width = 860, height = 350)

        scroll_x = ttk.Scrollbar(details_table, orient = HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient = VERTICAL)

        self.customer_details_table = ttk.Treeview(details_table, column = ("Customer Ref","FName","LName","Phone Number",
                                                                            "Email","Address","Gender", "nationality","IDproof","postcode"), xscrollcommand = scroll_x.set, yscrollcommand = scroll_y.set)

        scroll_x.pack(side = BOTTOM, fill = X)
        scroll_y.pack(side = RIGHT, fill = Y)

        scroll_x.config(command = self.customer_details_table.xview)
        scroll_y.config(command = self.customer_details_table.yview)
#heading
        self.customer_details_table.heading("Customer Ref", text = "Customer Reference")
        self.customer_details_table.heading("FName", text = "First Name")
        self.customer_details_table.heading("LName", text = "Last Name")
        self.customer_details_table.heading("Phone Number", text = "Phone Number")
        self.customer_details_table.heading("Email", text = "Email")
        self.customer_details_table.heading("Address", text = "Address")
        self.customer_details_table.heading("Gender", text = "Gender")
        self.customer_details_table.heading("nationality", text = "Nationality")
        self.customer_details_table.heading("IDproof", text = "ID Proof")
        self.customer_details_table.heading("postcode", text = "Postcode")

        self.customer_details_table["show"] = "headings" #Show only headings 
#column
        self.customer_details_table.column("Customer Ref", width = 100)
        self.customer_details_table.column("FName", width = 100)
        self.customer_details_table.column("LName", width = 100)
        self.customer_details_table.column("Phone Number", width = 100)
        self.customer_details_table.column("Email", width = 100)
        self.customer_details_table.column("Address", width = 100)
        self.customer_details_table.column("Gender", width = 100)
        self.customer_details_table.column("nationality", width = 100)
        self.customer_details_table.column("IDproof", width = 100)
        self.customer_details_table.column("postcode", width = 100)

        self.customer_details_table.pack(fill = BOTH, expand= 1)
        self.customer_details_table.bind("<Button Release -1>".self.get_cursor)
        self.fetch_data()
     
    def add_data(self):
        if self.var_mobile.get() == "" or self.var_lname.get() =="":
             messagebox.showerror("Error","All fields are required to make a booking", parent = self.root)
        else:
                
             try:
                   conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
                   my_cursor=conn.cursor()
                   my_cursor.execute("Insert into customers values(%s,%s,%s,%s,%s,%s,%s,%s,%s, %s)",(
                                                                                   self.var_ref.get(),
                                                                                   self.var_fname.get(), 
                                                                                   self.var_lname.get(), 
                                                                                   self.var_mobile.get(),
                                                                                   self.var_email.get(),
                                                                                   self.var_address.get(), 
                                                                                   self.var_nationality.get(),
                                                                                   self.var_idproof.get(),
                                                                                   self.var_postcode.get(),
                                                                                   self.var_gender.get()
                                                                                    ))
                   conn.commit()

                   self.fetch_data()
                   conn.close()
                   messagebox.showinfo("Success Customer Has Been added", parent = self.root)
  #Remeember SELECT * FROM customers helps you view whether the customer's details have been added to the database.                 
             except Exception as es:
                  messagebox.showwarning("Warning", f"something went wrong:{str(es)}", parent = self.root)

    def fetch_data(self):
             conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
             my_cursor=conn.cursor()
             my_cursor.execute("select * from customers")
             rows = my_cursor.fetchall()
             if len(rows)!= 0:
                  self.customer_details_table.delete(*self.customer_details_table.get_children())
                  for i in rows:
                       self.customer_details_table.insert("", END, values=i)
                  conn.commit()
             conn.close()
             
    def get_cursor(self,event=""):
             cursor_row=self.customer_details_table.focus()
             content=self.customer_details_table.item(cursor_row)
             row=content["values"]

             self.var_ref.set(row[0]),
             self.var_fname.set(row[1]), 
             self.var_lname.set(row[2]), 
             self.var_mobile.set(row[3]),
             self.var_email.set(row[4]),
             self.var_address.set(row[5]),
             self.var_gender.set(row[6]),
             self.var_nationality.set(row[7]),
             self.var_idproof.set(row[8]),
             self.var_postcode.set(row[9])
             
    def update(self):
         if self.var_mobile.get()=="":
          messagebox.showerror("Error","Please enter mobile number", parent = self.root)
         else:
          
          conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
          my_cursor=conn.cursor()
          my_cursor.execute("Update customer set FirstName=%s, LastName=%s, PhoneNumber=%s, Email=%s, Address=%s, Nationality=%s, IDproof=%s, PostCode=%s, Gender=%s where Ref=%s",(
                                                                                                               
                                                                                                               self.var_fname.get(), 
                                                                                                               self.var_lname.get(), 
                                                                                                               self.var_mobile.get(),
                                                                                                               self.var_email.get(),
                                                                                                               self.var_address.get(), 
                                                                                                               self.var_gender.get(),
                                                                                                               self.var_nationality.get(),
                                                                                                               self.var_idproof.get(),
                                                                                                               self.var_postcode.get(),
                                                                                                               self.var_ref.get()
                                                                                                                 ))          
         
         conn.commit()
         self.fetch_data()
         conn.close()
         messagebox.showinfor("Update","Customer details has been updated", parent = self.root)

    def delete(self):
         delete=messagebox.askyesorno("Hotel Management System", "DO YOU WANT TO DELETE THIS CUSTOMER?", parent = self.root)
         if delete>0:
             conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
             my_cursor=conn.cursor() 
             query = "delete from customers where qqRef=%s"
             values=(self.var_ref.get(),)
             my_cursor.execute(query, values)

         else:

              if not delete:
                   return
              conn.commit()
              self.fetch_data()

              conn.close()

    def reset(self):
             self.var_ref.set(""),
             self.var_fname.set(""), 
             self.var_lname.set(""), 
             self.var_mobile.set(""),
             self.var_email.set(""),
             self.var_address.set(""),
             self.var_gender.set(""),
             self.var_nationality.set(""),
             self.var_idproof.set(""),
             self.var_postcode.set("")
             
         

              

if __name__=="__main__":
    root = Tk()
    object = Customer_Window(root)
    root.mainloop()