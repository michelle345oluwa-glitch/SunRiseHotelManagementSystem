from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
import random
import mysql.connector
from tkinter import messagebox
from time import strftime
from datetime import datetime


class Room_booking:
    def __init__(self, root):
        self.root = root
        self.root.title("Sunrise Hotel Management System")
        self.root.geometry("1295x550+230+220")
        print("Customer Window Opened")


        #Variables
        self.var_contact = StringVar()
        self.var_checkin = StringVar()
        self.var_checkout = StringVar()
        self.var_Roomtype = StringVar()
        self.var_RoomNumber = StringVar()
        self.var_availableRoom = StringVar()
        self.var_NumberofNights = StringVar()
        self.var_pricepernight = StringVar()
        self.var_totalcost = StringVar()


#Room Details
        label_title = Label(self.root, text = "Booking Details", font = ("times new roman",18,"bold"), bg = 'black', fg = 'gold', bd = 4, relief = RIDGE)
        label_title.place( x= 0, y =0, width = 1295, height =50)

#logo
        image_2 = Image.open(r"C:\Users\miche\Downloads\Budget hotel picks without overpaying.jpeg")
        image_2 = image_2.resize((230, 140), Image.Resampling.LANCZOS)
        self.photoimage_2 = ImageTk.PhotoImage(image_2)

        label_image = Label(self.root, image =self.photoimage_2, bd =4, relief = RIDGE)
        label_image.place(x =5, y = 2, width = 100, height = 40)

#RoomBookingWindow
        labelframeleft = LabelFrame(self.root, bd = 2, relief = RIDGE, text ="ROOM BOOKING DETAILS",font = ("times new roman",15,"bold"), padx = 2)
        labelframeleft.place( x=5, y=50, width = 425, height = 490)

#Room labels and entries
#Customer Contact
        label_customer_contact = Label(labelframeleft, text = "Customer Contact",font = ("times new roman",12,"bold"), padx = 2, pady = 6)
        label_customer_contact.grid(row = 0, column = 0, sticky = W)

        entry_contact = Entry(labelframeleft, width = 20, textvariable = self.var_contact,font = ("times new roman",13,"bold")) #State ="readonly doesn't allow the user to change the reference number thats generated"
        entry_contact.grid(row = 0, column = 1, sticky = W)
#Fetch Data Button

        buttonFetch_data = Button(labelframeleft, command = self.Fetch_contact,text = "Fetch Data ", font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 8)
        buttonFetch_data.place(x = 340, y = 4)

#Customer Check-in  Date
        checkin_date = Label(labelframeleft, font=("arial", 12, "bold"), text = "Check In Date:", padx = 2, pady = 6)
        checkin_date.grid(row = 1, column = 0, sticky = W)
        
        text_checkin_date = ttk.Entry(labelframeleft, textvariable = self.var_checkin,font=("arial", 12, "bold"), width = 29)
        text_checkin_date.grid(row = 1, column = 1)

#Customer Check-Out Date
        label_checkout_date = Label(labelframeleft, font=("arial", 12, "bold"), text = "Check Out Date:", padx = 2, pady = 6)
        label_checkout_date.grid(row = 2, column = 0, sticky = W)
                   
        text_checkout_date = ttk.Entry(labelframeleft,textvariable= self.var_checkout,font=("arial", 12, "bold"), width = 29)
        text_checkout_date.grid(row = 2, column = 1)

#Room Type
        label_Roomtype = Label(labelframeleft, font=("arial", 12, "bold"), text = "Room Type:", padx = 2, pady = 6)
        label_Roomtype.grid(row = 3, column = 0, sticky = W)
                          
        entry_Roomtype = ttk.Combobox(labelframeleft, width = 29, textvariable=self.var_Roomtype,font = ("times new roman",13,"bold"), state="readonly")
        entry_Roomtype["values"] = ("Single", "Double", "En-suite", "Luxury", "Standard")
        entry_Roomtype.current(0)
        entry_Roomtype.grid(row = 3, column = 1)

#Room Number
        label_RoomNumber = Label(labelframeleft, font=("arial", 12, "bold"), text = "Room Number:", padx = 2, pady = 6)
        label_RoomNumber.grid(row = 4, column = 0, sticky = W)
                                  
        entry_RoomNumber = ttk.Combobox(labelframeleft, width = 29, textvariable=self.var_RoomNumber,font = ("times new roman",13,"bold"), state="readonly")
        entry_RoomNumber["values"] = ("01", "02", "03", "04", "05")
        entry_RoomNumber.current(0)
        entry_RoomNumber.grid(row = 4, column = 1)

#Available Rooms(Booking status)
        label_availablerooms = Label(labelframeleft, font=("arial", 12, "bold"), text = "Rooms Available:", padx = 2, pady = 6)
        label_availablerooms.grid(row = 5, column = 0, sticky = W)
                   
        text_availablerooms = ttk.Entry(labelframeleft, textvariable=self.var_availableRoom,font=("arial", 12, "bold"), width = 29)
        text_availablerooms.grid(row = 5, column = 1)

#Number Of Nights
        label_nights = Label(labelframeleft, font=("arial", 12, "bold"), text = "Number of Nights:", padx = 2, pady = 6)
        label_nights.grid(row = 6, column = 0, sticky = W)
                   
        text_nights = ttk.Entry(labelframeleft,textvariable=self.var_NumberofNights, font=("arial", 12, "bold"), width = 29)
        text_nights.grid(row = 6, column = 1)

#Price Per Night
        label_night_price = Label(labelframeleft, font=("arial", 12, "bold"), text = " Price Per Night:", padx = 2, pady = 6)
        label_night_price.grid(row = 7, column = 0, sticky = W)
                           
        text_night_price = ttk.Entry(labelframeleft,textvariable=self.var_pricepernight, font=("arial", 12, "bold"), width = 29)
        text_night_price.grid(row = 7, column = 1)

#Total Cost 
        label_totalcost = Label(labelframeleft, font=("arial", 12, "bold"), text = " Total Cost:", padx = 2, pady = 6)
        label_totalcost.grid(row = 8, column = 0, sticky = W)
                           
        text_totalcost = ttk.Entry(labelframeleft, textvariable=self.var_totalcost,font=("arial", 12, "bold"), width = 29)
        text_totalcost.grid(row = 8, column = 1)
#Bill Button
        buttonBill = Button(labelframeleft, text = "Bill", command= self.total, font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonBill.grid(row = 10, column = 0, padx = 1, sticky = W)



#Buttons

        button_frame = Frame(labelframeleft, bd = 2, relief = RIDGE)
        button_frame.place(x = 0, y= 400, width = 412, height = 40)

        buttonAdd = Button(button_frame, text = "Add", command = self.add_data, font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonAdd.grid(row = 0, column = 0, padx = 1)

        buttonUpdate = Button(button_frame, text = "Update", command = self.update,  font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonUpdate.grid(row = 0, column = 1, padx = 1)

        buttonDelete = Button(button_frame, text = "Delete", font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonDelete.grid(row = 0, column = 2, padx = 1)

        buttonReset = Button(button_frame, text = "Reset",  font = ("arial",11, "bold"), bg = "black", fg ="gold", width = 10)
        buttonReset.grid(row = 0, column = 3, padx = 1)

#Rightside Image

        image_3= Image.open(r"C:\Users\miche\Downloads\download (5).jpeg")
        image_3 = image_3.resize((300,300), Image.Resampling.LANCZOS)
        self.photoimage_3 = ImageTk.PhotoImage(image_3)

        label_image = Label(self.root, image =self.photoimage_3, bd =4, relief = RIDGE)
        label_image.place(x =760, y = 55, width = 520, height = 300)

#View Details and search system     
        table_frame  = LabelFrame(self.root, bd = 2, relief = RIDGE, text = "View Details And Search System", font = ("Times New Roman", 15, "bold"), padx = 2)
        table_frame.place (x=435, y =280, width  =860 , height  =260)

        label_SearchBy = Label(table_frame, text = "Search By:",font = ("times new roman",12,"bold"), bg = 'red', fg = 'white')
        label_SearchBy.grid(row = 0, column = 0, sticky = W)

        self.search_var = StringVar()
        entry_SearchBy = ttk.Combobox(table_frame, textvariable=self.search_var, width = 24, font = ("times new roman",13,"bold"), state="readonly")
        entry_SearchBy["values"] = ("Contact", "Room")
        entry_SearchBy.grid(row = 0, column = 1, padx = 2, pady = 6)

        self.txt_search=StringVar()
        entry_Search = Entry(table_frame, width = 24, textvariable=self.txt_search,font = ("times new roman",13,"bold"))
        entry_Search.grid(row = 0, column = 2, padx = 2, pady = 6)

        button_Search = Button(table_frame, text = "Search", width = 10, font = ("arial", 11, "bold"), bg = "black", fg = "gold")
        button_Search.grid(row = 0, column = 4 ,padx = 1)

        button_ShowAll = Button(table_frame, text = "Show All", width = 10, font = ("arial", 11, "bold"), bg = "black", fg = "gold")
        button_ShowAll.grid(row = 0, column = 5 ,padx = 1)


#Show Data Table
        details_table = Frame(table_frame, bd = 2, relief = RIDGE)
        details_table.place (x = 0, y =50, width = 860, height = 180)

        scroll_x = ttk.Scrollbar(details_table, orient = HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient = VERTICAL)

        self.hotelrooms_table = ttk.Treeview(details_table, column = ("Contact","checkin","checkout","Roomtype","RoomNumber","availableRoom","NumberofNights",
                                                                            ), xscrollcommand = scroll_x.set, yscrollcommand = scroll_y.set)

        scroll_x.pack(side = BOTTOM, fill = X)
        scroll_y.pack(side = RIGHT, fill = Y)

        scroll_x.config(command = self.hotelrooms_table.xview)
        scroll_y.config(command = self.hotelrooms_table.yview)
#heading
        self.hotelrooms_table.heading("Contact", text = "Contact")
        self.hotelrooms_table.heading("checkin", text = "Check-in")
        self.hotelrooms_table.heading("checkout", text = "Check-out")
        self.hotelrooms_table.heading("Roomtype", text = "Room Type")
        self.hotelrooms_table.heading("RoomNumber", text = "Room Number")
        self.hotelrooms_table.heading("availableRoom", text = "Rooms Available")
        self.hotelrooms_table.heading("NumberofNights", text = "Number of Nights ")
        

        self.hotelrooms_table["show"] = "headings" #Show only headings 
#column
        self.hotelrooms_table.column("Contact", width = 100)
        self.hotelrooms_table.column("checkin", width = 100)
        self.hotelrooms_table.column("checkout", width = 100)
        self.hotelrooms_table.column("Roomtype", width = 100)
        self.hotelrooms_table.column("RoomNumber", width = 100)
        self.hotelrooms_table.column("availableRoom", width = 100)
        self.hotelrooms_table.column("NumberofNights", width = 100)
     

        self.hotelrooms_table.pack(fill = BOTH, expand= 1)
        self.hotelrooms_table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()
         
    def add_data(self):
         if self.var_contact.get() == "" or self.var_checkin.get() =="":
             messagebox.showerror("Error","All fields are required to make a booking", parent = self.root)
         else:
             try:
                   conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
                   my_cursor=conn.cursor()
                   my_cursor.execute("Insert into hotelrooms values(%s,%s,%s,%s,%s,%s,%s)",(
                                                                                   self.var_contact.get(),
                                                                                   self.var_checkin.get(),
                                                                                   self.var_checkout.get(),
                                                                                   self.var_Roomtype.get(),
                                                                                   self.var_RoomNumber.get(),
                                                                                   self.var_availableRoom.get(),
                                                                                   self.var_NumberofNights.get()
                                                                               
                                                                                   ))
                   conn.commit()
                   
                   self.fetch_data()
                   conn.close()
                   messagebox.showinfo("Success","Room Booked", parent = self.root)
                     #Remeember SELECT * FROM customers helps you view whether the customer's details have been added to the database.                 
             except Exception as es:
                 messagebox.showwarning("Warning", f"Room Unavailable:{str(es)}", parent = self.root)


#the rooom number serves as the primary key. That way should another person want to book the same room twice , it wont be allowed.
#Ive used only 5 rooms in this project because its a more controlled setting.
#The test for '070030660575' shows that room 04 has been booked and can't be bookedd again.

#fetch data
    def fetch_data(self):
             conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
             my_cursor=conn.cursor()
             my_cursor.execute("select * from hotelrooms")
             rows = my_cursor.fetchall()
             if len(rows)!= 0:
                  self.hotelrooms_table.delete(*self.hotelrooms_table.get_children())
                  for i in rows:
                       self.hotelrooms_table.insert("", END, values=i)
                  conn.commit()
             conn.close()


#I wanted a particular customers details to pop up when clicked but It didn't work.
#This get cursor function needs more work
#GetCursor
    def get_cursor(self,event=""):
             cursor_row=self.hotelrooms_table.focus()
             content=self.hotelrooms_table.item(cursor_row)
             row=content["values"]

             self.var_contact.set(row[0]),
             self.var_checkin.set(row[1]), 
             self.var_checkout.set(row[2]), 
             self.var_Roomtype.set(row[3]),
             self.var_RoomNumber.set(row[4]),
             self.var_availableRoom.set(row[5]),
             self.var_NumberofNights.set(row[6])


    def update(self):
         if self.var_contact.get()=="":
          messagebox.showerror("Error","Please enter contact number", parent = self.root)
         else:
          
          conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
          my_cursor=conn.cursor()
          my_cursor.execute("UPDATE hotelrooms SET checkin=%s, checkout=%s, Roomtype=%s, RoomNumber=%s, availableRoom=%s, NumberofNights=%s where contact=%s",(
                                                                                                               
                                                                                                               self.var_checkin.get(), 
                                                                                                               self.var_checkout.get(), 
                                                                                                               self.var_Roomtype.get(),
                                                                                                               self.var_RoomNumber.get(),
                                                                                                               self.var_availableRoom.get(), 
                                                                                                               self.var_NumberofNights.get(),
                                                                                                               self.var_contact.get()
                                                                                                        
                                                                                                                 ))          
         
         conn.commit()
         self.fetch_data()
         conn.close()
         messagebox.showinfor("Update","Hotel Room details has been updated", parent = self.root)

#delete button
#not needed so it won';t be written. but the delete button would work in the manner which allows acutomer's room details to be deleted then the room becomes available for booking again

#All data fetched
    
    def Fetch_contact(self):
        if self.var_contact.get() == "":
             messagebox.showerror("Error","Please Enter Contact Number",parent=self.root)
        else:
             conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
             my_cursor=conn.cursor()
             query=("select FirstName from customers where PhoneNumber=%s")
             value=(self.var_contact.get(),)
             my_cursor.execute(query,value)
             row=my_cursor.fetchone()

             if row == None:
                 messagebox.showerror("Error", "This number Not Found", parent=self.root)
             else:
                 conn.commit()
                 conn.close()
#name
                 showDataframe=Frame(self.root, bd = 4, relief = RIDGE, padx = 2)
                 showDataframe.place(x=455, y=55, width=300, height=180)

                 labelname=Label(showDataframe, text ="Name:", font = ("arial", 12, "bold"))
                 labelname.place(x=0, y=0)

                 label=Label(showDataframe, text=row, font = ("arial", 12, "bold"))
                 label.place(x=90, y=0)
#Gender
                 conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
                 my_cursor=conn.cursor()
                 query=("select Gender FROM customers where PhoneNumber=%s")
                 value=(self.var_contact.get(),)
                 my_cursor.execute(query,value)
                 row=my_cursor.fetchone()

                 
                 labelGender=Label(showDataframe, text ="Gender:", font = ("arial", 12, "bold"))
                 labelGender.place(x=0, y=30)

                 label_1=Label(showDataframe, text=row, font = ("arial", 12, "bold"))
                 label_1.place(x=90, y=30)
#Email
                 conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
                 my_cursor=conn.cursor()
                 query=("select Email FROM customers where PhoneNumber=%s")
                 value=(self.var_contact.get(),)
                 my_cursor.execute(query,value)
                 row=my_cursor.fetchone()

                 
                 labelEmail=Label(showDataframe, text ="Email:", font = ("arial", 12, "bold"))
                 labelEmail.place(x=0, y=60)

                 label_2=Label(showDataframe, text=row, font = ("arial", 12, "bold"))
                 label_2.place(x=90, y=60)

#Nationality
                 conn=mysql.connector.connect(host = "localhost", username = "root", password = "Test@123", database = "hotel_management")
                 my_cursor=conn.cursor()
                 query=("select Nationality FROM customers where PhoneNumber=%s")
                 value=(self.var_contact.get(),)
                 my_cursor.execute(query,value)
                 row=my_cursor.fetchone()

                 
                 labelNationality=Label(showDataframe, text ="Nationality:", font = ("arial", 12, "bold"))
                 labelNationality.place(x=0, y=90)

                 label_3=Label(showDataframe, text=row, font = ("arial", 12, "bold"))
                 label_3.place(x=90, y=90)


#DATE AND TIME FUNCTION
    def total(self):
         inDate = self.var_checkin.get()
         outDate =self.var_checkout.get()
         inDate=datetime.strptime(inDate, "%d/%m/%Y")
         outDate=datetime.strptime(outDate, "%d/%m/%Y")
         self.var_NumberofNights.set(abs(outDate-inDate).days)
         





    
    










if __name__=="__main__":
    root = Tk()
    object = Room_booking(root)
    root.mainloop()