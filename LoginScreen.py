import customtkinter
from PIL import Image
import os
import gspread
import threading
from tkcalendar import DateEntry
from datetime import datetime
import time
from bs4 import BeautifulSoup
import requests
import webbrowser


customtkinter.set_appearance_mode("dark")

class sDeletableFrame(customtkinter.CTkFrame):
    gc = gspread.service_account(filename = 'key.json')
    sh = gc.open_by_key('1vlhQThm7a_ww0vbf5H6mwLdl6oOkR9YvSQEbsg77dMs')
    def __init__(self, parent, name, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.name = name
        name = customtkinter.CTkLabel(self, text = name, bg_color = "#202020", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        name.grid(row = 0, columnspan = 3, sticky = "nw")
        self.button1 = customtkinter.CTkButton(self, text = "📦 Ship", height = 10, width=100, command = self.ship)
        self.button1.grid(row=1, column=0, sticky="nsew", padx=3, pady=(15, 15))
        self.button2 = customtkinter.CTkButton(self, text = "✏️ Edit", height = 10, width=100, command = self.ship)
        self.button2.grid(row=1, column=1, sticky="nsew", padx=3, pady=(15, 15))
        self.button3 = customtkinter.CTkButton(self, fg_color = "#FF0000", hover_color = "#840808", text = "🗑️ Delete", height = 10, width=100, command = self.delete)
        self.button3.grid(row=1, column=2, sticky="nsew", padx=3, pady=(15, 15))
        self.button4 = customtkinter.CTkButton(self, text = "👁️ View", height = 10, command = self.delete)
        self.button4.grid(row=2, columnspan = 3, sticky="nsew", padx=3)
    
    def delete(self):
        data_set = self.sh.worksheet(username)
        row = data_set.find(self.name,in_column=2).row
        data_set.delete_rows(row)
        self.destroy()

    def ship(self):
        data_set = self.sh.worksheet(username)
        row = data_set.find(self.name,in_column=2).row
        quantity = data_set.cell(row, 3).value
        expiry = data_set.cell(row, 4).value
        common_data = self.sh.worksheet("CommonDataSet")
        storing_mode = data_set.cell(row, 5).value
        data = [f"{username}", f"{self.name}", quantity, X, Y, f"{expiry}", f"{storing_mode}"]
        common_data.append_row(data)
        row1 = common_data.find(self.name,in_column=2).row
        common_data.update_cell(row1, 11, "U")
        data_set.delete_rows(row)
        self.destroy()


class cDeletableFrame(customtkinter.CTkFrame):
    gc = gspread.service_account(filename = 'key.json')
    sh = gc.open_by_key('1vlhQThm7a_ww0vbf5H6mwLdl6oOkR9YvSQEbsg77dMs')
    def __init__(self, parent, name, Supplier, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.name = name
        self.Supplier = Supplier
        name = customtkinter.CTkLabel(self, text = name, bg_color = "#202020", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        name.grid(row = 0, columnspan = 3, sticky = "nw")
        self.button1 = customtkinter.CTkButton(self, text = "📦 Ship", height = 10, width=100, command = self.cship)
        self.button1.grid(row=1, column=0, sticky="nsew", padx=3, pady=(15, 15))
        self.button2 = customtkinter.CTkButton(self, text = "✏️ Edit", height = 10, width=100, command = self.cship)
        self.button2.grid(row=1, column=1, sticky="nsew", padx=3, pady=(15, 15))
        self.button3 = customtkinter.CTkButton(self, fg_color = "#FF0000", hover_color = "#840808", text = "🗑️ Delete", height = 10, width=100, command = self.cdelete)
        self.button3.grid(row=1, column=2, sticky="nsew", padx=3, pady=(15, 15))
        self.button4 = customtkinter.CTkButton(self, text = "👁️ View", height = 10, command = self.cdelete)
        self.button4.grid(row=2, columnspan = 3, sticky="nsew", padx=3)

    def cdelete(self):
        common_data = self.sh.worksheet("CommonDataSet")
        cell_list = common_data.findall(self.name)
        for cell in cell_list:
            row = cell.row
            if(common_data.cell(row, 8).value == username and common_data.cell(row, 1).value == self.Supplier and common_data.cell(row, 11).value == "NS"):
                for i in range(3):
                    a = 8
                    common_data.update_cell(row, a, "")
                    a += 1
                break
        self.destroy()

    def cship(self):
        common_data = self.sh.worksheet("CommonDataSet")
        cell_list = common_data.findall(self.name)
        for cell in cell_list:
            row = cell.row
            if(common_data.cell(row, 1).value == self.Supplier and common_data.cell(row, 11).value == "U"):
                common_data.update_cell(row, 8, username)
                common_data.update_cell(row, 9, X)
                common_data.update_cell(row, 10, Y)
                common_data.update_cell(row, 11, "NS")
        self.destroy()

class tDeletableFrame(customtkinter.CTkFrame):
    gc = gspread.service_account(filename = 'key.json')
    sh = gc.open_by_key('1vlhQThm7a_ww0vbf5H6mwLdl6oOkR9YvSQEbsg77dMs')
    def __init__(self, parent, name, Supplier, SupplierX, SupplierY, ConsumerX, ConsumerY, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        headers = {
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
        }
        self.Supplier = Supplier
        self.SX = SupplierX
        self.SY = SupplierY
        self.CX = ConsumerX
        self.CY = ConsumerY
        URL = "https://www.google.com/search?q=from+" + SupplierX + "%2C" + SupplierY + "+to+" + ConsumerX + "%2C+" + ConsumerY
        page = requests.get(URL, headers=headers)
        soup = BeautifulSoup(page.content, 'html.parser')
        flag = 0
        try:
            result = soup.find(class_='UdvAnf').get_text()
        except Exception as e:
            flag = 1
        if flag == 1:
            flag = 0
            try:
                result = soup.find(class_='UdvAnf').get_text()
            except Exception as e:
                flag = 1
        if flag == 1:
            flag = 0
            try:
                result = soup.find(class_='UgZKXd clearfix yYG3jf').get_text()
            except Exception as e:
                flag = 1
                print("Error")
        distancetime = result
        self.name = name
        name = customtkinter.CTkLabel(self, text = name, bg_color = "#202020", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        name.grid(row = 0, column = 0, sticky = "nw")
        name = customtkinter.CTkLabel(self, text = distancetime, bg_color = "#202020", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        name.grid(row = 0, column = 1, sticky = "nw")
        self.button1 = customtkinter.CTkButton(self, text = "📦 Ship", height = 10, width=100, command = self.tship)
        self.button1.grid(row=1, column=0, sticky="nsew", padx=3, pady=(15, 15))
        self.button2 = customtkinter.CTkButton(self, text = "🚚 Route", height = 10, width=100, command = self.troute)
        self.button2.grid(row=1, column=1, sticky="nsew", padx=3, pady=(15, 15))
        self.button3 = customtkinter.CTkButton(self, fg_color = "#FF0000", hover_color = "#840808", text = "🗑️ Delete", height = 10, width=100, command = self.tdelete)
        self.button3.grid(row=1, column=2, sticky="nsew", padx=3, pady=(15, 15))
        self.button4 = customtkinter.CTkButton(self, text = "👁️ View", height = 10, command = self.tdelete)
        self.button4.grid(row=2, columnspan = 3, sticky="nsew", padx=3)

    def tdelete(self):
        pass

    def troute(self):
        # search = "https://www.google.com/maps/dir/" + X + "," + Y + "/" + self.SX + "," + self.SY + "/"+ self.CX + "," + self.CY
        search = "https://www.google.com/maps/dir/" + self.SX + "," + self.SY + "/"+ self.CX + "," + self.CY
        webbrowser.open(search)

    def tship(self):
        common_data = self.sh.worksheet("CommonDataSet")
        cell_list = common_data.findall(self.name)
        for cell in cell_list:
            row = cell.row
            if(common_data.cell(row, 1).value == self.Supplier and common_data.cell(row, 11).value == "NS"):
                common_data.update_cell(row, 11, "S")
                common_data.update_cell(row, 12, username)
                common_data.update_cell(row, 13, X)
                common_data.update_cell(row, 14, Y)
        self.destroy()

class App(customtkinter.CTk):
    width = 926
    height = 617
    temp = "S"
    tempmode = "RT"
    gc = gspread.service_account(filename = 'key.json')
    sh = gc.open_by_key('1vlhQThm7a_ww0vbf5H6mwLdl6oOkR9YvSQEbsg77dMs')
    ws0 = sh.get_worksheet(0)
    current_path = os.path.dirname(os.path.realpath(__file__))
    today = datetime.today()
    date_format = "%d-%m-%Y"
    sframes = []
    cframes = []
    tframes = []
    all_items = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        self.title("Login")
        x = (screen_width // 2) - (self.width // 2)
        y = (screen_height // 2) - (self.height // 2)
        self.geometry(f'{self.width}x{self.height}+{x}+{y}')
        self.resizable(False, False)

        # Background Image
        current_path = os.path.dirname(os.path.realpath(__file__))
        self.bg_image = customtkinter.CTkImage(Image.open(current_path + "/test_images/8.jpg"), size=(self.width, self.height))
        self.bg_image_label = customtkinter.CTkLabel(self, image=self.bg_image)
        self.bg_image_label.grid(row=0, column=0)

        # Login Frame
        self.login_frame = customtkinter.CTkFrame(self, corner_radius=0)
        self.login_frame.grid(row=0, column=0, sticky="ns")

        self.food_organizer_label = customtkinter.CTkLabel(self.login_frame, text="Food Organizer", font=customtkinter.CTkFont(family = 'cascadia code', size=28, weight="bold"))
        self.food_organizer_label.grid(row=0, column=0, padx=30, pady=(15, 15))
        self.login_label = customtkinter.CTkLabel(self.login_frame, text="Login", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.login_label.grid(row=1, column=0, padx=30, pady=(15, 15))
        self.invalid_label = customtkinter.CTkLabel(self.login_frame, text="", text_color = "#FF0000", font=customtkinter.CTkFont(family = 'cascadia code', size=10))
        self.invalid_label.grid(row=2, column=0, padx=30, pady=(15, 15))
        self.username_entry = customtkinter.CTkEntry(self.login_frame, width=200, placeholder_text="Username")
        self.username_entry.grid(row=3, column=0, padx=30, pady=(15, 15))
        self.password_entry = customtkinter.CTkEntry(self.login_frame, width=200, show="*", placeholder_text="Password")
        self.password_entry.grid(row=4, column=0, padx=30, pady=(0, 15))
        self.login_button = customtkinter.CTkButton(self.login_frame, text="Login", command=self.logging_in, width=200)
        self.login_button.grid(row=5, column=0, padx=30, pady=(15, 15))
        self.signup_button = customtkinter.CTkButton(self.login_frame, fg_color = "transparent", hover_color = "#343638", text="Sign Up", command=self.signup_event, width=200)
        self.signup_button.grid(row=6, column=0, padx=30, pady=(15, 15))

        # Signup Frame
        self.signup_frame = customtkinter.CTkFrame(self, corner_radius = 0)

        self.signup_label = customtkinter.CTkLabel(self.signup_frame, text="Sign Up", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.signup_label.grid(row=0, column=0, padx=30, pady=(7, 7))
        self.back_button = customtkinter.CTkButton(self.signup_frame, fg_color = "transparent", hover_color = "#343638", text="⬅️         Back", command=self.back_event, width=200)
        self.back_button.grid(row=1, column=0, padx=30, pady=(7, 7))
        self.user_optionemenu = customtkinter.CTkOptionMenu(self.signup_frame, width = 600, values=["Shopkeaper", "Transporter", "Consumer"], command=self.change_user)
        self.user_optionemenu.grid(row=2, column=0, padx=20, pady=(5, 5))
        self.signup_invalid_label = customtkinter.CTkLabel(self.signup_frame, text="", text_color = "#FF0000", font=customtkinter.CTkFont(family = 'cascadia code', size=10))
        self.signup_invalid_label.grid(row=3, column=0, padx=30, sticky="w")
        self.signup_username_label = customtkinter.CTkLabel(self.signup_frame, text="Username", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.signup_username_label.grid(row=4, column=0, padx=30, sticky="w")
        self.signup_username_entry = customtkinter.CTkEntry(self.signup_frame, width=600, placeholder_text="Username")
        self.signup_username_entry.grid(row=5, column=0, padx=30, pady=(0, 7))
        self.x_label = customtkinter.CTkLabel(self.signup_frame, text="X Coordinates", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.x_label.grid(row=6, column=0, padx=30, pady=(7, 0), sticky="w")
        self.x_entry = customtkinter.CTkEntry(self.signup_frame, width=600, placeholder_text="X Coordinates")
        self.x_entry.grid(row=7, column=0, padx=30, pady=(0, 7))
        self.y_label = customtkinter.CTkLabel(self.signup_frame, text="Y Coordinates", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.y_label.grid(row=8, column=0, padx=30, pady=(7, 0), sticky="w")
        self.y_entry = customtkinter.CTkEntry(self.signup_frame, width=600, placeholder_text="Y Coordinates")
        self.y_entry.grid(row=9, column=0, padx=30, pady=(0, 7))
        self.signup_password_label = customtkinter.CTkLabel(self.signup_frame, text="Password", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.signup_password_label.grid(row=10, column=0, padx=30, pady=(7, 0), sticky="w")
        self.signup_password_entry = customtkinter.CTkEntry(self.signup_frame, width=600, show="*", placeholder_text="Password")
        self.signup_password_entry.grid(row=11, column=0, padx=30, pady=(0, 7))
        self.confirm_password_label = customtkinter.CTkLabel(self.signup_frame, text="Confirm Password", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.confirm_password_label.grid(row=12, column=0, padx=30, pady=(7, 0), sticky="w")
        self.confirm_password_entry = customtkinter.CTkEntry(self.signup_frame, width=600, show="*", placeholder_text="Confirm Password")
        self.confirm_password_entry.grid(row=13, column=0, padx=30, pady=(0, 7))
        self.signup_button = customtkinter.CTkButton(self.signup_frame, text="Signup", command=self.signing_up, width=600)
        self.signup_button.grid(row=14, column=0, padx=30, pady=(15, 15))

        # Main Frame Supplier
        self.s_topbar = customtkinter.CTkFrame(self, corner_radius=0, height = 50)
        self.s_topbar.grid_rowconfigure(0, weight=1)
        for i in range(10):
            self.s_topbar.grid_columnconfigure(i, weight = 1)
        self.topbar_label = customtkinter.CTkLabel(self.s_topbar, text = "", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.topbar_label.grid(row=0, column=0, sticky="nsw")
        logout_image = customtkinter.CTkImage(Image.open(current_path + "/test_images/logout_image.png"), size=(20, 20))
        self.topbar_logout_button = customtkinter.CTkButton(self.s_topbar, image = logout_image, fg_color = "#FF0000", hover_color = "#840808", text = "", width=60, command = self.slogging_out)
        self.topbar_logout_button.grid(row=0, column=10, sticky="nsw")
        self.topbar_additem_button = customtkinter.CTkButton(self.s_topbar, text = "➕ Add Item", command = self.add_item)
        self.topbar_additem_button.grid(row=0, column=9, sticky="nsew")
        self.topbar_refreash_button = customtkinter.CTkButton(self.s_topbar, text = "🔁 Refreash", command = self.srefreashing)
        self.topbar_refreash_button.grid(row=0, column=8, sticky="nse")
        self.topbar_all_items_label = customtkinter.CTkLabel(self.s_topbar, text = "", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.topbar_all_items_label.grid(row=0, column=7, sticky="nse")

        self.s_searchbar = customtkinter.CTkFrame(self, corner_radius = 0, height = 20)
        self.s_searchbar.grid_rowconfigure(0, weight = 1)
        for i in range(3):
            self.s_searchbar.grid_columnconfigure(i, weight = 1)
        self.search_entry = customtkinter.CTkEntry(self.s_searchbar, width = 1200, placeholder_text = "Search")
        self.search_entry.grid(row = 0, column = 0, sticky = "nsw")
        self.topbar_logout_button = customtkinter.CTkButton(self.s_searchbar, text = "🔍 Search", width=150, height = 30, command = self.slogging_out)
        self.topbar_logout_button.grid(row = 0, column =1, sticky="e")
        self.topbar_logout_button = customtkinter.CTkButton(self.s_searchbar, text = "❌ Clear", width=150, height = 30, command = self.slogging_out)
        self.topbar_logout_button.grid(row = 0, column = 2, sticky="e")

        self.s_frame1 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "All Items")

        self.s_frame2 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Expiring Items")

        self.s_frame3 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Shipments")

        self.s_frame4 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Confirmed Items")

        # Main Frame Consumer
        self.c_topbar = customtkinter.CTkFrame(self, corner_radius=0, height = 50)
        self.c_topbar.grid_rowconfigure(0, weight=1)
        for i in range(10):
            self.c_topbar.grid_columnconfigure(i, weight = 1)
        self.ctopbar_label = customtkinter.CTkLabel(self.c_topbar, text = "", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.ctopbar_label.grid(row=0, column=0, sticky="nsw")
        logout_image = customtkinter.CTkImage(Image.open(current_path + "/test_images/logout_image.png"), size=(20, 20))
        self.ctopbar_logout_button = customtkinter.CTkButton(self.c_topbar, image = logout_image, fg_color = "#FF0000", hover_color = "#840808", text = "", width=60, command = self.clogging_out)
        self.ctopbar_logout_button.grid(row=0, column=10, sticky="nsw")
        self.ctopbar_additem_button = customtkinter.CTkButton(self.c_topbar, text = "➕ Add Item", command = self.add_item)
        self.ctopbar_additem_button.grid(row=0, column=9, sticky="nsew")
        self.ctopbar_refreash_button = customtkinter.CTkButton(self.c_topbar, text = "🔁 Refreash", command = self.crefreashing)
        self.ctopbar_refreash_button.grid(row=0, column=8, sticky="nse")
        self.ctopbar_all_items_label = customtkinter.CTkLabel(self.c_topbar, text = "", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.ctopbar_all_items_label.grid(row=0, column=7, sticky="nse")

        self.c_searchbar = customtkinter.CTkFrame(self, corner_radius = 0, height = 20)
        self.c_searchbar.grid_rowconfigure(0, weight = 1)
        for i in range(3):
            self.c_searchbar.grid_columnconfigure(i, weight = 1)
        self.csearch_entry = customtkinter.CTkEntry(self.c_searchbar, width = 1200, placeholder_text = "Search")
        self.csearch_entry.grid(row = 0, column = 0, sticky = "nsw")
        self.ctopbar_logout_button = customtkinter.CTkButton(self.c_searchbar, text = "🔍 Search", width=150, height = 30, command = self.clogging_out)
        self.ctopbar_logout_button.grid(row = 0, column =1, sticky="e")
        self.ctopbar_logout_button = customtkinter.CTkButton(self.c_searchbar, text = "❌ Clear", width=150, height = 30, command = self.clogging_out)
        self.ctopbar_logout_button.grid(row = 0, column = 2, sticky="e")

        self.c_frame1 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Listed Items")

        self.c_frame2 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Shipments")

        self.c_frame3 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Confirmed")

        # Main Frame Transporter
        self.t_topbar = customtkinter.CTkFrame(self, corner_radius=0, height = 50)
        self.t_topbar.grid_rowconfigure(0, weight=1)
        for i in range(10):
            self.t_topbar.grid_columnconfigure(i, weight = 1)
        self.ttopbar_label = customtkinter.CTkLabel(self.t_topbar, text = "", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.ttopbar_label.grid(row=0, column=0, sticky="nsw")
        logout_image = customtkinter.CTkImage(Image.open(current_path + "/test_images/logout_image.png"), size=(20, 20))
        self.ttopbar_logout_button = customtkinter.CTkButton(self.t_topbar, image = logout_image, fg_color = "#FF0000", hover_color = "#840808", text = "", width=60, command = self.tlogging_out)
        self.ttopbar_logout_button.grid(row=0, column=10, sticky="nsw")
        self.ttopbar_additem_button = customtkinter.CTkButton(self.t_topbar, text = "➕ Add Item", command = self.add_item)
        self.ttopbar_additem_button.grid(row=0, column=9, sticky="nsew")
        self.ttopbar_refreash_button = customtkinter.CTkButton(self.t_topbar, text = "🔁 Refreash", command = self.trefreashing)
        self.ttopbar_refreash_button.grid(row=0, column=8, sticky="nse")
        self.ttopbar_all_items_label = customtkinter.CTkLabel(self.t_topbar, text = "", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.ttopbar_all_items_label.grid(row=0, column=7, sticky="nse")

        self.t_searchbar = customtkinter.CTkFrame(self, corner_radius = 0, height = 20)
        self.t_searchbar.grid_rowconfigure(0, weight = 1)
        for i in range(3):
            self.t_searchbar.grid_columnconfigure(i, weight = 1)
        self.tsearch_entry = customtkinter.CTkEntry(self.t_searchbar, width = 1200, placeholder_text = "Search")
        self.tsearch_entry.grid(row = 0, column = 0, sticky = "nsw")
        self.ttopbar_logout_button = customtkinter.CTkButton(self.t_searchbar, text = "🔍 Search", width=150, height = 30, command = self.tlogging_out)
        self.ttopbar_logout_button.grid(row = 0, column =1, sticky="e")
        self.ttopbar_logout_button = customtkinter.CTkButton(self.t_searchbar, text = "❌ Clear", width=150, height = 30, command = self.tlogging_out)
        self.ttopbar_logout_button.grid(row = 0, column = 2, sticky="e")

        self.t_frame1 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Listed Items")

        self.t_frame2 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Shipments")

        self.t_frame3 = customtkinter.CTkScrollableFrame(self, corner_radius = 0, orientation = "vertical", label_text = "Confirmed")

    def srefreash(self):
        self.topbar_refreash_button.configure(text = "🔁 Refreashing 🔃")
        self.sdelete_all_frames()
        data_set = self.sh.worksheet(username)
        column_values = data_set.col_values(2)
        column_values.pop(0)
        self.total_items = 0
        for i in column_values:
            item_row = data_set.find(i,in_column=2).row
            item_expiry = data_set.cell(item_row, 4).value
            today_date = self.today.strftime("%d-%m-%Y")
            date1 = datetime.strptime(item_expiry, self.date_format)
            date2 = datetime.strptime(today_date, self.date_format)
            difference = date1 - date2
            remaining_days = difference.days
            if(remaining_days <= 7):
                self.add_frame(i, self.s_frame2)
                self.total_items += 1
            else:
                self.add_frame(i, self.s_frame1)
                self.total_items += 1
        common_data = self.sh.worksheet("CommonDataSet")
        name = common_data.col_values(1)
        t = 0
        for i in name:
            t = t + 1
            if(i == username):
                if(common_data.cell(t, 11).value == "U" or common_data.cell(t, 11).value == "NS"):
                    self.add_frame(common_data.cell(t, 2).value, self.s_frame3)
                else:
                    self.add_frame(common_data.cell(t, 2).value, self.s_frame4)
        self.topbar_all_items_label.configure(text = "Total Items: " + str(self.total_items))
        self.topbar_refreash_button.configure(text = "🔁 Refreash")

    def crefreash(self):
        self.ctopbar_refreash_button.configure(text = "🔁 Refreashing 🔃")
        self.cdelete_all_frames()
        self.total_items = 0
        common_data = self.sh.worksheet("CommonDataSet")
        cname = common_data.col_values(8)
        cname.pop(0)
        column_values = common_data.col_values(1)
        column_values.pop(0)
        t = 1
        for i in column_values:
            t = t + 1
            if(common_data.cell(t, 11).value == "U"):
                self.cadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, self.c_frame1)
                self.total_items += 1
        for a in cname:
            if(a == username and common_data.cell(t, 11).value == "NS"):
                self.cadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, self.c_frame2)
                self.total_items += 1
        self.ctopbar_all_items_label.configure(text = "Total Items: " + str(self.total_items))
        self.ctopbar_refreash_button.configure(text = "🔁 Refreash")

    def trefreash(self):
        self.ttopbar_refreash_button.configure(text = "🔁 Refreashing 🔃")
        self.tdelete_all_frames()
        self.total_items = 0
        common_data = self.sh.worksheet("CommonDataSet")
        tname = common_data.col_values(8)
        tname.pop(0)
        column_values = common_data.col_values(1)
        column_values.pop(0)
        t = 1
        for i in column_values:
            t = t + 1
            if(common_data.cell(t, 11).value == "NS"):
                self.tadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, common_data.cell(t, 4).value, common_data.cell(t, 5).value, common_data.cell(t, 9).value, common_data.cell(t, 10).value, self.t_frame1)
                self.total_items += 1
            elif(common_data.cell(t, 11).value == "S"):
                self.tadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, common_data.cell(t, 4).value, common_data.cell(t, 5).value, common_data.cell(t, 9).value, common_data.cell(t, 10).value, self.t_frame2)
                self.total_items += 1
        self.ttopbar_all_items_label.configure(text = "Total Items: " + str(self.total_items))
        self.ttopbar_refreash_button.configure(text = "🔁 Refreash")

    def cdelete_all_frames(self):
        for frame in self.cframes:
            self.update_idletasks()
            frame.destroy()
        self.cframes.clear()

    def tdelete_all_frames(self):
        for frame in self.tframes:
            self.update_idletasks()
            frame.destroy()
        self.tframes.clear()

    def sdelete_all_frames(self):
        for frame in self.sframes:
            self.update_idletasks()
            frame.destroy()
        self.sframes.clear()


    def add_frame(self, item_name,  scrollable_frame):
        self.new_frame = sDeletableFrame(scrollable_frame, item_name, corner_radius=0)
        self.new_frame.grid(padx=10, pady=(15, 15))
        for a in range(3):
            self.new_frame.grid_rowconfigure(a, weight=1)
        for i in range(3):
            self.new_frame.grid_columnconfigure(i, weight=1)
        self.sframes.append(self.new_frame)

    def cadd_frame(self, item_name, Supplier,  scrollable_frame):
        self.new_frame = cDeletableFrame(scrollable_frame, item_name, Supplier, corner_radius=0)
        self.new_frame.grid(padx=10, pady=(15, 15))
        for a in range(3):
            self.new_frame.grid_rowconfigure(a, weight=1)
        for i in range(3):
            self.new_frame.grid_columnconfigure(i, weight=1)
        self.cframes.append(self.new_frame)

    def tadd_frame(self, item_name, Supplier, SupplierX, SupplierY, ConsumerX, ConsumerY,  scrollable_frame):
        self.new_frame = tDeletableFrame(scrollable_frame, item_name, Supplier, SupplierX, SupplierY, ConsumerX, ConsumerY, corner_radius=0)
        self.new_frame.grid(padx=10, pady=(15, 15))
        for a in range(3):
            self.new_frame.grid_rowconfigure(a, weight=1)
        for i in range(3):
            self.new_frame.grid_columnconfigure(i, weight=1)
        self.tframes.append(self.new_frame)

    def s_logout(self):
        self.sdelete_all_frames()
        self.s_topbar.grid_forget()
        self.s_frame1.grid_forget()
        self.s_frame2.grid_forget()
        self.s_frame3.grid_forget()
        self.s_frame4.grid_forget()
        self.s_searchbar.grid_forget()

        self.title("Login")
        self.invalid_label.configure(text="")
        self.geometry(f"{self.width}x{self.height}")
        self.state("normal")
        self.resizable(False, False)
        self.bg_image_label.grid(row=0, column=0)
        self.login_frame.grid(row=0, column=0, sticky="ns")
        
    def c_logout(self):
        self.cdelete_all_frames()
        self.c_topbar.grid_forget()
        self.c_frame1.grid_forget()
        self.c_frame2.grid_forget()
        self.c_frame3.grid_forget()
        self.c_searchbar.grid_forget()

        self.title("Login")
        self.invalid_label.configure(text="")
        self.geometry(f"{self.width}x{self.height}")
        self.state("normal")
        self.resizable(False, False)
        self.bg_image_label.grid(row=0, column=0)
        self.login_frame.grid(row=0, column=0, sticky="ns")
        
    def t_logout(self):
        self.tdelete_all_frames()
        self.t_topbar.grid_forget()
        self.t_frame1.grid_forget()
        self.t_frame2.grid_forget()
        self.t_frame3.grid_forget()
        self.t_searchbar.grid_forget()

        self.title("Login")
        self.invalid_label.configure(text="")
        self.geometry(f"{self.width}x{self.height}")
        self.state("normal")
        self.resizable(False, False)
        self.bg_image_label.grid(row=0, column=0)
        self.login_frame.grid(row=0, column=0, sticky="ns")

    def login(self):
        if(self.ws0.find(self.username_entry.get(),in_column=1)):
            self.temp = self.ws0.find(self.username_entry.get(),in_column=1).row
            if(self.password_entry.get() == self.ws0.cell(self.temp, 2).value):
                self.invalid_label.configure(text="Logging In...")
                global username
                global X
                global Y
                username = self.username_entry.get()
                X = self.ws0.cell(self.temp, 3).value
                Y = self.ws0.cell(self.temp, 4).value
                self.password = self.password_entry.get()
                self.username_entry.delete(0, 'end')
                self.password_entry.delete(0, 'end')
                data_set = self.sh.worksheet(username)
                global mode
                mode = self.ws0.cell(self.temp, 5).value
                if(self.ws0.cell(self.temp, 5).value == "S"):
                    column_values = data_set.col_values(2)
                    column_values.pop(0)
                    self.total_items = 0
                    for i in column_values:
                        item_row = data_set.find(i,in_column=2).row
                        item_expiry = data_set.cell(item_row, 4).value
                        today_date = self.today.strftime("%d-%m-%Y")
                        date1 = datetime.strptime(item_expiry, self.date_format)
                        date2 = datetime.strptime(today_date, self.date_format)
                        difference = date1 - date2
                        remaining_days = difference.days
                        if(remaining_days <= 7):
                            self.add_frame(i, self.s_frame2)
                            self.total_items += 1
                        else:
                            self.add_frame(i, self.s_frame1)
                            self.total_items += 1
                    common_data = self.sh.worksheet("CommonDataSet")
                    name = common_data.col_values(1)
                    t = 0
                    for i in name:
                        t = t + 1
                        if(i == username):
                            if(common_data.cell(t, 11).value == "U" or common_data.cell(t, 11).value == "NS"):
                                self.add_frame(common_data.cell(t, 2).value, self.s_frame3)
                            else:
                                self.add_frame(common_data.cell(t, 2).value, self.s_frame4)
                    self.topbar_label.configure(text=username)
                    self.topbar_all_items_label.configure(text = "Total Items: " + str(self.total_items))
                    self.login_frame.grid_forget()
                    self.bg_image_label.grid_forget()
                    self.title("Food Organizer")
                    self.resizable(True, True)
                    self.geometry(f"{1100}x{580}")
                    for i in range(20):
                        self.grid_rowconfigure(i, weight=1)
                    for i in range(4):
                        self.grid_columnconfigure(i, weight=1)
                    self.state("zoomed")
                    self.s_topbar.grid(row = 0, column = 0, columnspan = 4, sticky="nsew", padx = 5, pady = 5)
                    self.s_searchbar.grid(row = 1, columnspan = 4, sticky = "nsew", padx = 5, pady = 5)
                    self.s_frame1.grid(row = 2, column = 0, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.s_frame2.grid(row = 2, column = 1, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.s_frame3.grid(row = 2, column = 2, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.s_frame4.grid(row = 2, column = 3, rowspan = 19, sticky="nsew", padx = 5, pady = 5)

                    
                if(self.ws0.cell(self.temp, 5).value == "C"):
                    self.total_items = 0
                    common_data = self.sh.worksheet("CommonDataSet")
                    cname = common_data.col_values(8)
                    cname.pop(0)
                    column_values = common_data.col_values(1)
                    column_values.pop(0)
                    t = 1
                    for i in column_values:
                        t = t + 1
                        if(common_data.cell(t, 11).value == "U"):
                            self.cadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, self.c_frame1)
                            self.total_items += 1
                    for a in cname:
                        if(a == username and common_data.cell(t, 11).value == "NS"):
                            self.cadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, self.c_frame2)
                            self.total_items += 1
                    self.ctopbar_label.configure(text=username)
                    self.ctopbar_all_items_label.configure(text = "Total Items: " + str(self.total_items))
                    self.login_frame.grid_forget()
                    self.bg_image_label.grid_forget()
                    self.title("Food Organizer")
                    self.resizable(True, True)
                    self.geometry(f"{1100}x{580}")
                    for i in range(20):
                        self.grid_rowconfigure(i, weight=1)
                    for i in range(3):
                        self.grid_columnconfigure(i, weight=1)
                    self.state("zoomed")
                    self.c_topbar.grid(row = 0, column = 0, columnspan = 3, sticky="nsew", padx = 5, pady = 5)
                    self.c_searchbar.grid(row = 1, columnspan = 3, sticky = "nsew", padx = 5, pady = 5)
                    self.c_frame1.grid(row = 2, column = 0, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.c_frame2.grid(row = 2, column = 1, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.c_frame3.grid(row = 2, column = 2, rowspan = 19, sticky="nsew", padx = 5, pady = 5)

                if(self.ws0.cell(self.temp, 5).value == "T"):
                    self.total_items = 0
                    common_data = self.sh.worksheet("CommonDataSet")
                    tname = common_data.col_values(8)
                    tname.pop(0)
                    column_values = common_data.col_values(1)
                    column_values.pop(0)
                    t = 1
                    for i in column_values:
                        t = t + 1
                        if(common_data.cell(t, 11).value == "NS"):
                            self.tadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, common_data.cell(t, 4).value, common_data.cell(t, 5).value, common_data.cell(t, 9).value, common_data.cell(t, 10).value, self.t_frame1)
                            self.total_items += 1
                        elif(common_data.cell(t, 11).value == "S" and common_data.cell(t, 12).value == username):
                            self.tadd_frame(common_data.cell(t, 2).value, common_data.cell(t, 1).value, common_data.cell(t, 4).value, common_data.cell(t, 5).value, common_data.cell(t, 9).value, common_data.cell(t, 10).value, self.t_frame2)
                            self.total_items += 1
                    self.ttopbar_label.configure(text=username)
                    self.ttopbar_all_items_label.configure(text = "Total Items: " + str(self.total_items))
                    self.login_frame.grid_forget()
                    self.bg_image_label.grid_forget()
                    self.title("Food Organizer")
                    self.resizable(True, True)
                    self.geometry(f"{1100}x{580}")
                    for i in range(20):
                        self.grid_rowconfigure(i, weight=1)
                    for i in range(4):
                        self.grid_columnconfigure(i, weight=1)
                    self.state("zoomed")
                    self.t_topbar.grid(row = 0, column = 0, columnspan = 4, sticky="nsew", padx = 5, pady = 5)
                    self.t_searchbar.grid(row = 1, columnspan = 4, sticky = "nsew", padx = 5, pady = 5)
                    self.t_frame1.grid(row = 2, column = 0, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.t_frame2.grid(row = 2, column = 1, rowspan = 19, sticky="nsew", padx = 5, pady = 5)
                    self.t_frame3.grid(row = 2, column = 2, columnspan = 2, rowspan = 19, sticky="nsew", padx = 5, pady = 5)

            else:
                self.invalid_label.configure(text="Invalid Password")
        else:
            self.invalid_label.configure(text="Invalid Username or Password")

    def signup(self):
        flag = 0
        try:
            X_Coordinates = float(self.x_entry.get())
            Y_Coordinates = float(self.y_entry.get())
            flag = 1
        except ValueError:
            self.signup_invalid_label.configure(text = "Enter valid X and Y Coordinates!!")
        if(' ' in self.signup_username_entry.get() or len(self.signup_username_entry.get()) < 3):
            self.signup_invalid_label.configure(text = "Username cannot contain spaces and must contains atleast 3 characters!!")
        elif(self.signup_password_entry.get() != self.confirm_password_entry.get()):
            self.signup_invalid_label.configure(text = "Password and Confirm Password doesn't match!!")
        elif(len(self.signup_password_entry.get()) < 8):
            self.signup_invalid_label.configure(text = "Password must be atleast 8 characters!!")
        elif(' ' in self.signup_password_entry.get()):
            self.signup_invalid_label.configure(text = "Password cannot contain spaces!!")
        else:
            if(self.ws0.find(f"{self.signup_username_entry.get()}",in_column=1)):
                self.signup_invalid_label.configure(text = "Username already exists!!")
            elif(flag == 0):
                pass
            else:
                self.signup_invalid_label.configure(text = "Signing Up!!")
                data = [f"{self.signup_username_entry.get()}", f"{self.signup_password_entry.get()}", self.x_entry.get(), self.y_entry.get(),f"{self.temp}"]
                self.ws0.append_row(data)
                self.sh.add_worksheet(title=self.signup_username_entry.get(), rows="1000", cols="25")
                ws1 = self.sh.worksheet(self.signup_username_entry.get())
                template = ["Item_Number", "Item_Name", "Quantity", "Expiry", "Storing_Type"]
                ws1.append_row(template)
                self.x_entry.delete(0, 'end')
                self.y_entry.delete(0, 'end')
                self.signup_username_entry.delete(0, 'end')
                self.signup_password_entry.delete(0, 'end')
                self.confirm_password_entry.delete(0, 'end')
                self.signup_invalid_label.configure(text = "")
                self.signup_frame.grid_forget()
                self.login_frame.grid(row=0, column=0, sticky="ns")

    def change_user(self, user_preference: str):
        if(user_preference == "Shopkeaper"):
            self.temp = "S"
        elif(user_preference == "Transporter"):
            self.temp = "T"
        elif(user_preference == "Consumer"):
            self.temp = "C"

    def signup_event(self):
        self.login_frame.grid_forget()
        self.signup_frame.grid(row=0, column=0, sticky="ns")

    def back_event(self):
        self.signup_frame.grid_forget()  # remove main frame
        self.login_frame.grid(row=0, column=0, sticky="ns")  # show login frame

    def add_item(self):
        popup = customtkinter.CTk()
        popup.geometry("926x417")
        popup.title("Add Item")
        popup.resizable(False, False)

        self.add_item_frame = customtkinter.CTkFrame(popup, corner_radius = 0)
        self.add_item_frame.grid(row=0, column=0, sticky="ns")

        self.signup_label = customtkinter.CTkLabel(self.add_item_frame, text="Add Item", font=customtkinter.CTkFont(family = 'cascadia code', size=20))
        self.signup_label.grid(row=0, column=0, padx=30, pady=(7, 7))
        self.add_item_invalid_label = customtkinter.CTkLabel(self.add_item_frame, text="", text_color = "#FF0000", font=customtkinter.CTkFont(family = 'cascadia code', size=10))
        self.add_item_invalid_label.grid(row=1, column=0, padx=30, sticky="w")
        self.user_optionemenu = customtkinter.CTkOptionMenu(self.add_item_frame, width = 866, values=["RoomTemp", "Refrigerator"], command=self.change_mode)
        self.user_optionemenu.grid(row=2, column=0, padx=20, pady=(5, 5))
        self.signup_username_label = customtkinter.CTkLabel(self.add_item_frame, text="Item Name", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.signup_username_label.grid(row=3, column=0, padx=30, sticky="w")
        self.item_name_entry = customtkinter.CTkEntry(self.add_item_frame, width=866, placeholder_text="Item Name")
        self.item_name_entry.grid(row=4, column=0, padx=30, pady=(0, 7))
        self.quantity_label = customtkinter.CTkLabel(self.add_item_frame, text="Quantity (KG)", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.quantity_label.grid(row=5, column=0, padx=30, pady=(7, 0), sticky="w")
        self.quantity_entry = customtkinter.CTkEntry(self.add_item_frame, width=866, placeholder_text="Quantity (KG)")
        self.quantity_entry.grid(row=6, column=0, padx=30, pady=(0, 7))
        self.expiry_label = customtkinter.CTkLabel(self.add_item_frame, text="Expiry", font=customtkinter.CTkFont(family = 'cascadia code', size=17))
        self.expiry_label.grid(row=7, column=0, padx=30, pady=(7, 0), sticky="w")
        self.date_entry = DateEntry(self.add_item_frame, date_pattern='dd-mm-y')
        self.date_entry.grid(row=8, column=0, padx=30, pady=(7, 0), sticky="w")
        self.add_item_button = customtkinter.CTkButton(self.add_item_frame, width = 500, text="AddItem", command=self.add_item_event)
        self.add_item_button.grid(row=9, column=0, padx=30, pady=(7, 0))
        self.cancel_button = customtkinter.CTkButton(self.add_item_frame, width = 500, text="Cancel", command=self.cancel_event)
        self.cancel_button.grid(row=10, column=0, padx=30, pady=(7, 0))
        self.additem_label = customtkinter.CTkLabel(self.add_item_frame, text="", text_color = "#FF0000", font=customtkinter.CTkFont(family = 'cascadia code', size=10))
        self.additem_label.grid(row=11, column=0, padx=30, pady=(7, 0))

        popup.mainloop()

    def add_item_event(self):
        item_expiry = self.date_entry.get()
        today_date = self.today.strftime("%d-%m-%Y")
        date1 = datetime.strptime(item_expiry, self.date_format)
        date2 = datetime.strptime(today_date, self.date_format)
        if(len(self.item_name_entry.get()) < 1):
            self.additem_label.configure(text = "Enter a valid Item Name", text_color = "#FF0000")
        elif(int(self.quantity_entry.get()) <= 0 or int(self.quantity_entry.get()) == None or int(self.quantity_entry.get()) == ''):
            self.additem_label.configure(text = "Enter a valid quantity", text_color = "#FF0000")
        # elif(date1 >= date2):
        #     self.additem_label.configure(text = "The Item is already expired", text_color = "#FF0000")
        else:
            data = [self.total_items + 1, f"{self.item_name_entry.get()}", self.quantity_entry.get(), f"{self.date_entry.get()}", f"{self.tempmode}"]
            data_set = self.sh.worksheet(username)
            data_set.append_row(data)
            self.additem_label.configure(text = "Item Added", text_color = "#00FF00")
            self.item_name_entry.delete(0, 'end')
            self.quantity_entry.delete(0, 'end')
            self.date_entry.delete(0, 'end')
            self.srefreashing()

    def cancel_event(self):
        pass

    def change_mode(self, mode: str):
        if(mode == "RoomTemp"):
            self.tempmode = "RT"
        elif(mode == "Refrigerator"):
            self.tempmode = "RF"


    def start_thread(self, target):
        # Making Threads
        thread = threading.Thread(target=target)
        thread.start()

    def logging_in(self):
        self.start_thread(self.login)

    def signing_up(self):
        self.start_thread(self.signup)
    
    def slogging_out(self):
        self.start_thread(self.s_logout)

    def clogging_out(self):
        self.start_thread(self.c_logout)

    def tlogging_out(self):
        self.start_thread(self.t_logout)

    def srefreashing(self):
        try:
            self.start_thread(self.srefreash)
        except:
            time.sleep(60)
            self.srefreashing()

    def crefreashing(self):
        try:
            self.start_thread(self.crefreash)
        except:
            time.sleep(60)
            self.crefreashing()

    def trefreashing(self):
        try:
            self.start_thread(self.trefreash)
        except:
            time.sleep(60)
            self.trefreashing()

    event = threading.Event()


if __name__ == "__main__":
    app = App()
    app.mainloop()