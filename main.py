from tkinter import *
from tkinter import messagebox as mb
import random
from sym_let import *
import json
# ---------------------------- SEARCH JSON FILE ------------------------------- #

def search_file():
    website_name = website_entry.get()
    try:
        with open("password.json", mode="r") as file:
            website_data = json.load(file)
            password_info = website_data[website_name]
    except FileNotFoundError:
        mb.showinfo(title="Error", message="No Data File Found")
    except KeyError:
        mb.showinfo(title="Error", message=f"No details for {website_name} exists")
    else:
        email = website_data[website_name]["email"]
        password = website_data[website_name]["password"]
        mb.showinfo(title=f"{website_name}", message=f"Email: {email}\nPassword:{password}")



# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_pass():
    password = ""
    for items in range(0, 4):
        rand_letters = random.choice(letters)
        rand_symbols = random.choice(symbols)
        rand_numbers = str(random.choice(numbers))
        password += rand_letters
        password += rand_symbols
        password += rand_numbers

    password_entry.insert(0, password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
#Save entries function to password.txt file
def add_to_data_file():

    website = website_entry.get()
    email = email_username_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": email,
            "password": password,

        }
    }


    if len(website) == 0 or len(password) == 0:
        mb.showinfo(title="Oops", message="Please make sure you haven't left any fields empty")
    try:
        with open("password.json", mode="r") as pass_details:
            data = json.load(pass_details)
    except FileNotFoundError:
        data = {}
    except json.JSONDecodeError:
        data = {}

    data.update(new_data)


    with open("password.json", "w") as new_password:
        json.dump(data, new_password, indent=4)

    mb.showinfo(title="Success", message="Details saved successfully!")
    website_entry.delete(0, END)
    password_entry.delete(0, END)

    add_to_text_file(website, email, password)

def add_to_text_file(website, email, password):
    with open("password.txt", "a") as file:
        file.write(f"Website: {website},Email: {email},Password: {password}\n")



# ---------------------------- UI SETUP ------------------------------- #
#Application Window Creation
window = Tk()
window.minsize(width=270, height=400)
window.title("Password Manager")
window.configure(padx=45, pady=50)


# Logo image creation
canvas = Canvas(width=200, height=189)
lock_image = PhotoImage(file="logo.png")
canvas.create_image(100, 94.5, image=lock_image)
canvas.grid(column=1, row=0, sticky="w")


#Website Label Creation (Website:)
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)

#Email/Username Label Creation
email_username_label = Label(text="Email/Username:", padx=20)
email_username_label.grid(column=0, row=2)

#Password Label Creation
password_label = Label(text="Password:", padx=20)
password_label.grid(column=0, row=3)

#Website entry widget Creation
website_entry = Entry(width=29)
website_entry.grid(column=1, row=1,padx=(18, 0), sticky="w")


#Email/Username entry widget Creation
email_username_entry = Entry(width=49)
email_username_entry.insert(0, "kerylcooper@outlook.com")
email_username_entry.grid(column=1, row=2, columnspan=2)

#Password entry widget Creation
password_entry = Entry(width=29)
password_entry.grid(column=1, row=3, padx=(18, 0), pady=0, columnspan=2, sticky="w")

#Generate password Button
generate_password_button = Button(text="Generate Password",width=15, command=generate_pass)
generate_password_button.grid(column=2, row=3, padx=(0, 15), pady=0,  sticky="e")

#Add button Creation
add_button = Button(text="Add", width=42, command=add_to_data_file)
add_button.grid(column=1, row=4, padx=10, pady=5, columnspan=2)

#Searh Button Creation
search_button = Button(text="Search", width=15, command=search_file)
search_button.grid(column=2, row=1, padx=(0, 15))


















window.mainloop()
