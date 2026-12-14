#####Sunrise Hotel Management system####
import random
from tkinter import *
from PIL import Image, ImageTk #pip install pillow 
from CustomerSunriseHotel import Customer_Window
from Room import Room_booking

#Used AI TO teach me how to install pillow 

class SunriseHotelManagerSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Sunrise Hotel Management System")
        self.root.geometry("1550x800+0+0")



#Sunrise Hotel iMAGE 
        img1 = Image.open(r"C:\Users\miche\OneDrive\Документы\luxe hotel lobby.jpeg")
        img1 = img1.resize((1550, 800), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
#Resampling.Lanczos is used to resize the image in python's pillow library.
        label_image = Label(self.root, image =self.photoimg1, bd =4, relief = RIDGE)
        label_image.place(x =0, y = 0, width = 1550, height = 800)

#SunRise Hotel logo
        image_2 = Image.open(r"C:\Users\miche\Downloads\Budget hotel picks without overpaying.jpeg")
        image_2 = image_2.resize((230, 140), Image.Resampling.LANCZOS)
        self.photoimage_2 = ImageTk.PhotoImage(image_2)

        label_image = Label(self.root, image =self.photoimage_2, bd =4, relief = RIDGE)
        label_image.place(x =0, y = 0, width = 230, height = 140)

#Sunrise Hotel Title
        label_title = Label(self.root, text = "Sunrise Hotel Management System", font = ("times new roman",40,"bold"), bg = 'black', fg = 'gold', bd = 4, relief = RIDGE)
        label_title.place( x= 0, y =140, width = 1550, height =50)

#Sunrise Hotel MainFrame
        main_frame = Frame(self.root, bd = 4, relief = RIDGE)
        main_frame.place(x =0, y= 190, width = 1550, height = 620)
#Sunrise Hotel Menu
        label_menu = Label(main_frame, text ="Menu", font = ("times new roman", 20, "bold"), bg = 'black', fg = 'gold', bd = 4, relief = RIDGE)
        label_menu.place(x =0, y =0, width = 230)
#Sunrise Hotel Button Frame
        button_frame = Frame(main_frame, bd = 4, relief = RIDGE)
        button_frame.place( x=0, y= 35, width = 228, height = 190)

        Customer_button = Button(button_frame, text = "Customer",command= self.customer_details, width = 22, font = ("times new roman", 14, "bold"), bg = "black", fg ="gold",bd =0, cursor = "hand1")
        Customer_button.grid(row = 0, column = 0 , pady = 1)

        Room_button = Button(button_frame, text = "Room",command = self.Room_booking, width = 22, font = ("times new roman", 14, "bold"), bg = "black", fg ="gold",bd =0, cursor = "hand1")
        Room_button.grid(row = 1, column = 0 , pady = 1)

        Book_room_button = Button(button_frame, text = "Book Room", width = 22, font = ("times new roman", 14, "bold"), bg = "black", fg ="gold",bd =0, cursor = "hand1")
        Book_room_button.grid(row = 2, column = 0 , pady = 1)

        Cancel_booking_button = Button(button_frame, text = "Cancel Booking", width = 22, font = ("times new roman", 14, "bold"), bg = "black", fg ="gold",bd =0, cursor = "hand1")
        Cancel_booking_button.grid(row = 3, column = 0 , pady = 1)

        Show_booked_button = Button(button_frame, text = "Show Booked Roooms", width = 22, font = ("times new roman", 14, "bold"), bg = "black", fg ="gold",bd =0, cursor = "hand1")
        Show_booked_button.grid(row = 4, column = 0 , pady = 1)



#Sunrise Rightside Image
        image_3 = Image.open(r"C:\Users\miche\Downloads\The desk, on a quiet evening _ The Nightingale.jpeg")
        image_3 = image_3.resize((1310, 590), Image.Resampling.LANCZOS)
        self.photoimage_3 = ImageTk.PhotoImage(image_3)

        label_image3 = Label(main_frame, image = self.photoimage_3, bd =4, relief = RIDGE)
        label_image3.place(x = 225, y =0, width = 1310, height = 590)

#Sunrise Image Bottom
        image_4 = Image.open(r"C:\Users\miche\Downloads\The desk, on a quiet evening _ The Nightingale.jpeg")
        image_4 = image_4.resize((230, 190), Image.Resampling.LANCZOS)
        self.photoimage_4 = ImageTk.PhotoImage(image_4)

        label_image4 = Label(main_frame, image = self.photoimage_4, bd =4, relief = RIDGE)
        label_image4.place(x = 0, y =225, width = 230, height = 210)


        image_5 = Image.open(r"C:\Users\miche\Downloads\The desk, on a quiet evening _ The Nightingale.jpeg")
        image_5 = image_5.resize((230, 190), Image.Resampling.LANCZOS)
        self.photoimage_5 = ImageTk.PhotoImage(image_5)

        label_image5 = Label(main_frame, image = self.photoimage_5, bd =4, relief = RIDGE)
        label_image5.place(x = 0, y =420, width = 230, height = 190)

    def customer_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Customer_Window(self.new_window)

    def Room_booking(self):
        self.new_window = Toplevel(self.root)
        self.app = Room_booking(self.new_window)






if __name__== "__main__":
    root = Tk()
    obj = SunriseHotelManagerSystem(root)
    root.mainloop()