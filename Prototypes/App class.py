import customtkinter as ctk, customtkinter
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json

#def button_callback():
#    print("button pressed")

#pp = ctk.CTk()
#app.title("my app")
#app.geometry("400x150")
#app.grid_columnconfigure((0), weight=1)

#button = ctk.CTkButton(app, text="my button", command=button_callback)
#utton.grid(row=0, column=0, padx=20, pady=20, sticky="ew", columnspan=2)
#heckbox_1 = ctk.CTkCheckBox(app, text="checkbox 1")
#checkbox_1.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")
#checkbox_2 = ctk.CTkCheckBox(app, text="checkbox 2")
#checkbox_2.grid(row=1, column=1, padx=20, pady=(0, 20), sticky="w")

# app.mainloop()

# let's try putting this all in class:

#ctk.set_default_color_theme('dark-blue')
#ctk.set_appearance_mode("light")
#customtkinter.set_default_color_theme("custom_theme.json")

customtkinter.set_appearance_mode("Light")  # Modes: "System" (standard), "Dark", "Light"
customtkinter.set_default_color_theme("themes/breeze.json")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("my app")
        self.geometry("400x150")
        self.grid_columnconfigure((0), weight=1)

        self.button1 = ctk.CTkButton(self, text="my button", command=self.button_callback)
        self.button1.grid(row=0, column=0, padx=20, pady=20, sticky="ew", columnspan=2)
        self.checkbox_1 = ctk.CTkCheckBox(self, text="checkbox 1")
        self.checkbox_1.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")
        self.checkbox_2 = ctk.CTkCheckBox(self, text="checkbox 2")
        self.checkbox_2.grid(row=1, column=1, padx=20, pady=(0, 20), sticky="w")

    def button_callback(self):
        print("button pressed")

class FrameTest(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Personalized Workflow')
        self.geometry("400x250")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.checkbox_frame = ctk.CTkFrame(self)
        self.checkbox_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsw")

        # checkboxes
        self.checkbox1 = ctk.CTkCheckBox(self.checkbox_frame, text="checkbox 1")
        self.checkbox1.grid(row=0, column = 0, padx=10, pady=10, sticky="w")
        self.checkbox2 = ctk.CTkCheckBox(self.checkbox_frame, text="checkbox 2")
        self.checkbox2.grid(row=1, column = 0, padx=10, pady=10, sticky="ew")

        # button
        self.button = ctk.CTkButton(self, text="my button", command=self.button_callback)
        self.button.grid(row = 2, column = 0, padx=20, pady=5, sticky="ew")

        self.quit = ctk.CTkButton(self, text="quit", command=self.quit, fg_color='red', hover_color = "dark red")
        self.quit.grid(row = 3, column = 0, padx=20, pady=20, sticky="s")

    def button_callback(self):
        print("button pressed")

#test = FrameTest()
#test.mainloop()

class OLDMyCheckboxFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.checkbox_1 = ctk.CTkCheckBox(self, text="checkbox 1")
        self.checkbox_1.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")
        self.checkbox_2 = ctk.CTkCheckBox(self, text="checkbox 2")
        self.checkbox_2.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="w")
        self.checkbox_3 = ctk.CTkCheckBox(self, text="checkbox 3")
        self.checkbox_3.grid(row=2, column=0, padx=10, pady=(10, 0), sticky="w")

    # read values from checkboxes!
    def get(self):
        checked_checkboxes = []
        if self.checkbox_1.get() == 1:
            checked_checkboxes.append(self.checkbox_1.cget('text'))
        if self.checkbox_2.get() == 1:
            checked_checkboxes.append(self.checkbox_2.cget('text'))
        if self.checkbox_3.get() == 1:
            checked_checkboxes.append(self.checkbox_3.cget('text'))
        return checked_checkboxes

class MyCheckboxFrame(ctk.CTkFrame):
    def __init__(self, master, values, title):
        super().__init__(master)
        self.values = values
        self.title = title
        self.checkboxes = []
        self.grid_columnconfigure(0, weight=1)

        self.title = ctk.CTkLabel(self, text=self.title, corner_radius=6)
        self.title.grid(row=0,column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            checkbox = ctk.CTkCheckBox(self, text=value)
            checkbox.grid(row=1+i, column=0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    # returns a list of which ones are checked! Idk what the function cget() means though
    def get(self):
        checked_checkboxes = []
        for checkbox in self.checkboxes:
            if checkbox.get() == 1:
                checked_checkboxes.append(checkbox.cget('text'))
        return checked_checkboxes

####################################
# as an exercise, we will implement the same for radial (circular buttons)
class RadioButtons(ctk.CTkFrame):
    def __init__(self, master, values, title):
        # remember to always call this to inheret stuff.
        super().__init__(master)
        # basic initialization
        self.values = values
        self.title = title
        self.radiobuttons = []
        self.grid_columnconfigure(0, weight=1) # formatting

        self.variable = ctk.StringVar(value="")

        self.title = ctk.CTkLabel(self, text=self.title, corner_radius=6)
        self.title.grid(row = 0, column=0, padx=10, pady=(10, 0), sticky="ew")

        for i, value in enumerate(self.values):
            radiobutton = ctk.CTkRadioButton(self, text=value, value=value, variable=self.variable)
            radiobutton.grid(row = i+1, column = 0, padx=10, pady=(10, 0), sticky="w")
            self.radiobuttons.append(radiobutton)

    def get(self):
        return self.variable.get()

    def set(self, value):
        self.variable.set(value)

class ScrollableFrames(ctk.CTkScrollableFrame):
    def __init__(self, master, values, title):
        super().__init__(master, label_text=title)
        self.values = values
        self.checkboxes = []

        for i, value in enumerate(self.values):
            checkbox = ctk.CTkCheckBox(self, text=value)
            checkbox.grid(row = i, column =0, padx=10, pady=(10, 0), sticky="w")
            self.checkboxes.append(checkbox)

    def get(self):
        checked_checkboxes = []
        for checkbox in self.checkboxes:
            if checkbox.get() == 1:
                checked_checkboxes.append(checkbox.cget("text"))
        return checked_checkboxes

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("my app")
        self.geometry("1200x800")
        self.grid_columnconfigure((0,1,2), weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.checkbox_frame1 = MyCheckboxFrame(self, values=("t1", "t2", "t3", "t4"), title = "t values")
        self.checkbox_frame1.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")
        self.radiobuttons_frame = RadioButtons(self, values=("o1", "o2", "o3"), title = "o values")
        self.radiobuttons_frame.grid(row=0, column=1, padx=10, pady=(10, 0), sticky="nsew")
        self.scrollFrame = ScrollableFrames(self, values=("v1", "v2", "v3", "v4", "v5", "v6", "v7", "v8", "v9", "v10"), title = "v values")
        self.scrollFrame.grid(row = 0, column = 2, padx=10, pady=(10, 0), sticky="nsew")

        self.button = ctk.CTkButton(self, text="my button", command=self.button_callback)
        self.button.grid(row=3, column=0, padx=10, pady=10, sticky="ew", columnspan = 3)

        self.quit = ctk.CTkButton(self, text="quit", command=self.quit, fg_color="red", hover_color="dark red")
        self.quit.grid(row = 4, column = 0, pady=(0,10), columnspan = 3)

    def button_callback(self):
        print("Checked checkboxes_1:", self.checkbox_frame1.get())
        print("radiobuttons_frame:", self.radiobuttons_frame.get())
        print("scroll_frame:", self.scrollFrame.get())


app = App()
app.mainloop()

# pyinstaller --noconfirm --onedir --windowed --add-data "C:\Users\patri\OneDrive\Desktop\Coding Projects\AI Workflow\.venv\Lib\site-packages\customtkinter" "App class.py"