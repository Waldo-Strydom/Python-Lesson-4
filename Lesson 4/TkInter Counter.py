import tkinter as tk
count = 0
def add_num():
    global count
    count+=1
    num_display.config(text=f"{count}")

def min_num():
    global count
    count-=1
    num_display.config(text=f"{count}")

root = tk.Tk()
root.title("Counter")

#setting up window

root.configure(bg="#149621")
screen_width = 500
screen_height = 500

root.geometry(f"{screen_width}x{screen_height}")

#Add widgets

heading_label = tk.Label(root, text="Counter",font=("Arial", 16, "bold"))
# heading_label.place(x=100, y=50)
heading_label.place(relx=0.5, rely=0.05, anchor='center')

# anchor options: 'n', 'ne', 'e', 'se', 's', 'sw', 'w', 'nw', or 'center'. 

instructions = tk.Text(root, height=5,width=20, font=("Arial", 16, "bold"), bg="#149621", borderwidth=0 )
instructions.place(relx=0.5, rely=0.25, anchor='center')
instructions_text = "This is a counter App"
instructions.insert(tk.END, instructions_text)

num_display = tk.Label(root, text="0",font=("Arial", 26, "bold" ),fg="white")
num_display.place(relx=0.5, rely=0.3, anchor='center')
num_display.config(bg="#149621", borderwidth=10, relief="raised", padx=10, pady=10,)

#Buttons
min_btn = tk.Button(root, text="-", font=("Arial", 26, "bold"), command=min_num)
min_btn.place(relx=0.2, rely=0.6, anchor='center')

add_btn = tk.Button(root, text="+", font=("Arial", 26, "bold"), command=add_num)
add_btn.place(relx=0.8, rely=0.6, anchor='center')

root.mainloop()