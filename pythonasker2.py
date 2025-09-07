from tkinter import messagebox, simpledialog, Tk
#def get_task():
#    task = simpledialog.askstring("what is your date of birth?")
#    return task
def get_message():
    message = simpledialog.askstring('what is your date of birth?')
    return message
root = Tk()
while True:
    msg = get_message()
    print(msg)
    msg.showinfo("your date of birth is...", msg)
