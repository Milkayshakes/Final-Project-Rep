import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import os
import shutil
import uuid
import random




ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTINSIONS = {".png", ".jpg", ".jpeg", ".gif"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

class SocialMediaApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("HMASocial")
        self.geometry("480x750")
        self.random_number = random.randrange(0,4)
        self.images= ["C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\awsmaine_peachesDOG_0325-scaled-e1742240776863-1024x1024.jpg",
                                                                  "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\Cat_November_2010-1a.jpg",
                                                                    "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\homemade-cola-recipe-750x500.jpg",
                                                                     "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\images (4).jpg",
                                                                       "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\SC-The_Environmental_Benefits_of_your_Lawn-Article-465x310.jpg"]

        self.selected_image = self.images[self.random_number]
        self.image_references = []

        self.header = ctk.CTkFrame(self)
        self.header.pack(fill="x")

        self.logo = ctk.CTkLabel(
            self.header, 
            text="HMASocial", 
            font=("Roboto", 20, "bold")
        )
        self.logo.pack(side="left", padx=20, pady=10)

        self.post_box = ctk.CTkFrame(self)
        self.post_box.pack(fill="x", padx=15, pady=15)

        self.post_input = ctk.CTkTextbox(
            self.post_box,
            height=90
            )
        self.post_input.pack(fill="x", padx=10, pady=10)

        self.image_btn = ctk.CTkButton(
        self.post_box,
        text="Choose Image",
        command=self.select_image
        )

        
        self.image_btn.pack(anchor="w", padx=10, pady= 5)
        

        self.image_label = ctk.CTkLabel(
            self.post_box, 
            text="No image selected", 
        )
        self.image_label.pack(anchor="w", padx=10)
        self.post_btn = ctk.CTkButton(
            self.post_box,
            text="Post",
            width=80,
            command=self.publish_post
        
        )
        

        self.post_btn.pack(anchor="e", padx=10, pady=10)
        self.feed = ctk.CTkScrollableFrame(
            self,
            label_text="Home Feed"
        )
        self.feed.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0,15)
        )

        self.add_post_card(
            "@MilkayShakes",
             "Looking for a artist for my illustration book idea.", 
             12
             )
        self.add_post_card(
            "@Sproket",
              "Looking for a writer to help create a script for a illistration book I'm making.", 
              34
              )
    
    def select_image(self):

        filepath = filedialog.askopenfilename(
            title="Select an image",
            filenames=[
                ("Image files", "*.png *.jpg *.jpeg *.gif")
            ]
        )
        if filepath:
            extension = os.path.splittext(filepath)[1].lower()

            if extension not in ALLOWED_EXTINSIONS:
                self.image_label.configure(
                    text="Unsupported image format"
                )
                return

            #self.selected_image = "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\Post.jpg"
            self.selected_image = random.randrange(["C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\awsmaine_peachesDOG_0325-scaled-e1742240776863-1024x1024.jpg",
                                                   "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\Cat_November_2010-1a.jpg",
                                                     "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\homemade-cola-recipe-750x500.jpg",
                                                      "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\images (4).jpg",
                                                        "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\SC-The_Environmental_Benefits_of_your_Lawn-Article-465x310.jpg"])

            self.image_label.configure(
                text=os.path.basename(filepath)
            )

    def publish_post(self):
        content = self.post_input.get("1.0", "end").strip()
        #if not content and not self.selected_image:
            #return

        image_path = None

        if self.selected_image:
            extension = os.path.splitext(
                self.selected_image
            )[1].lower()

            filename = uuid.uuid4().hex+extension

            image_path = os.path.join(
                UPLOAD_FOLDER,
                filename
            )

           
            try:
                shutil.copy2(
                    self.selected_image,
                    image_path
                )
            except OSError as error:
                print("Upload error:", error)
                return
            
            self.add_post_card(
                "@you",
                content,
                0,
                image_path=image_path,
                top=True
            )

            self.post_input.delete("1.0", "end")

            self.selected_image = "C:\\Users\\kayle\\Desktop\\PFDA\\Final-Project-Rep\\Post.jpg"

            self.image_label.configure(
                text="No image selected"
            )

    def add_post_card(self, username, content, initial_likes, image_path =None, top=False):
        card = ctk.CTkFrame(self.feed)
        if top and self.feed.winfo_children():
         card.pack(fill="x", pady=6, padx=5,
                   before=self.feed.winfo_children()[0]
                   
                   )
        else:
            card.pack(fill="x", pady=6, padx=5)

        user_lbl = ctk.CTkLabel(
            card, text=username, font=("Roboto", 13, "bold"), text_color="#00A6D6"
        
        )
        user_lbl.pack(anchor="w", padx=12, pady=8)
        if content:
            content_lbl = ctk.CTkLabel(
                card,
                text=content,
                wraplength=400,
                justify="left"
            )
            content_lbl.pack(
                anchor="w",
                padx=12,
                pady=8
            )
        if image_path and os.path.exists(image_path):

            try:
                with Image.open(image_path) as original:
                    original.thumbnail((400, 300))
                    display_image = original.copy()

                photo = ctk.CTkImage(
                    light_image=display_image,
                    dark_image=display_image,
                    size=display_image.size
                )
                self.image_references.append(photo)

                image_display = ctk.CTkLabel(
                    card,
                    text="",
                    image=photo 
                )
                image_display.pack(
                    padx=12,
                    pady=8
                )
            except Exception as error:
                print("Image display error:", error)
                 
                

        likes = [initial_likes]
        def toggle_like():
            likes[0] += 1
            like_btn.configure(text=f"♥ {likes[0]} ")

        like_btn = ctk.CTkButton(
            card,
            text=f"♥ {likes[0]}",
            width=75,
            height=28,
            fg_color="transparent",
            border_width=1,
            command=toggle_like,
        )
        like_btn.pack(anchor="w", padx=12, pady=(5,10))

if __name__ == "__main__":
    app = SocialMediaApp()
    app.mainloop()
    
    