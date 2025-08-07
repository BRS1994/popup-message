import tkinter as tk
import os

root = tk.Tk()
root.title("הודעה")
root.geometry("350x350")
root.resizable(False, False)

image_path = os.path.join(os.path.dirname(__file__), "AutoScope.png")

try:
    from PIL import Image, ImageTk
    if os.path.exists(image_path):
        pil_img = Image.open(image_path)
        print(f"Image size: {pil_img.width}x{pil_img.height}")  # debug
        # הגדרות מקסימום
        max_width = 150
        max_height = 150
        ratio = min(max_width / pil_img.width, max_height / pil_img.height, 1.0)
        if ratio < 1.0:
            new_size = (int(pil_img.width * ratio), int(pil_img.height * ratio))
            pil_img = pil_img.resize(new_size, Image.LANCZOS)
            print(f"Resized to: {new_size}")  # debug
        img = ImageTk.PhotoImage(pil_img)
        root.img = img  # שמירה למניעת מחיקה מהזיכרון
        img_label = tk.Label(root, image=img)
        img_label.pack(pady=20)
    else:
        img_label = tk.Label(root, text="[תמונה לא נמצאה]")
        img_label.pack(pady=20)
except Exception as e:
    print(f"שגיאה בטעינת תמונה: {e}")
    img_label = tk.Label(root, text=f"שגיאה בטעינת תמונה: {e}")
    img_label.pack(pady=20)

msg_label = tk.Label(root, text="Everything is possible 2040", font=("Arial", 16))
msg_label.pack(pady=10)

ok_button = tk.Button(root, text="Lets Go!", command=root.destroy, font=("Arial", 14), width=15)
ok_button.pack(pady=20)

root.mainloop()
