# Sticky Notes Clone using Tkinter
import tkinter

#create a class for the sticky notes app window and its functionalities
class StickyNotesWindow(tkinter.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sticky Notes Clone")
        self.geometry("300x600")
        self.resizable(True, True)
        self.configure(bg="#1e1e1e")
        self.create_widgets()

    def create_widgets(self):
        #text area
        self.text_area = tkinter.Text(self, bg="#1e1e1e", fg="white", font=("Arial", 12))
        self.text_area.pack(expand=True, fill='both', padx=10, pady=20)
        self.text_area.config(bd=0)
        #change cursor color to white
        self.text_area.config(insertbackground='white')

        #button frame 
        #how can I make the button frame larger and more visible? maybe add a border or change the background color?

        button_frame = tkinter.Frame(self, bg="#616161") 
        button_frame.pack(side='bottom', fill='both', expand=True, padx=5, pady=5)

        #new note button
        new_note_button = tkinter.Button(button_frame, text="+", bg="#1e1e1e", fg="white", font=("Arial", 18), command=self.new_note)
        new_note_button.pack(side='left', padx=15, pady=15, expand=True, fill='both')

        #add image button to add an image to the note and make 
        add_image_button = tkinter.Button(button_frame, text="Add Image", bg="#1e1e1e", fg="white", font=("Arial", 16), command=self.add_image)
        add_image_button.pack(side='left', padx=15, pady=15, expand=True, fill='both')
    

    def new_note(self):
        new_window = StickyNotesWindow()
        new_window.mainloop()

    def add_image(self):
        while True:
            try:
                from PIL import Image, ImageTk
                break
            except ImportError:
                import pip
                pip.main(['install', 'Pillow'])
        from tkinter import filedialog
        file_path = filedialog.askopenfilename()
        if file_path:
            image = Image.open(file_path)
            image.thumbnail((200, 200))
            photo = ImageTk.PhotoImage(image)
            self.text_area.image_create('end', image=photo)
            self.text_area.insert('end', '\n')
            self.text_area.image = photo  # keep a reference to the image

if __name__ == "__main__":
    app = StickyNotesWindow()
    app.mainloop()




#window color themes
#default theme






#dark theme






#light theme








#pastel theme









#vampire theme









