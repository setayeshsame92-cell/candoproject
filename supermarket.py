import json
import tkinter as tk
from tkinter import messagebox

nam = "products.json"

def load_products():
    try:
        with open(nam, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_products(products):
    with open(nam, "w") as f:
        json.dump(products, f, indent=4)

def add_products(name, price, quantity):
    products = load_products()
    products.append({"name": name, "price": price, "quantity": quantity})
    save_products(products)

def admin_panel():
    pro1 = tk.Toplevel()
    pro1.title("Supermarket Admin Panel")
    pro1.geometry("400x400")

    tk.Label(pro1, text="Product Name:").pack()
    name_entry = tk.Entry(pro1)
    name_entry.pack()

    tk.Label(pro1, text="Price:").pack()
    price_entry = tk.Entry(pro1)
    price_entry.pack()

    tk.Label(pro1, text="Quantity:").pack()
    quantity_entry = tk.Entry(pro1)
    quantity_entry.pack()

    listbox = tk.Listbox(pro1, width=50)
    listbox.pack(pady=10)

    def show_products():
        listbox.delete(0, tk.END)
        for i in load_products():
            listbox.insert(tk.END, f"{i['name']} - {i['price']} USD - Stock: {i['quantity']}")

    def save_item():
        name = name_entry.get().strip()
        price = price_entry.get().strip()
        quantity = quantity_entry.get().strip()
        if not name or not price or not quantity:
            return messagebox.showwarning("Error", "Please fill all fields.")
        try:
            price = float(price)
            quantity = int(quantity)
        except ValueError:
            return messagebox.showwarning("Error", "Price and quantity must be numbers.")
        add_products(name, price, quantity)
        messagebox.showinfo("Success", "Product added successfully.")
        name_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
        quantity_entry.delete(0, tk.END)
        show_products()

    tk.Button(pro1, text="Add Product", command=save_item).pack(pady=5)
    tk.Button(pro1, text="Reload Products", command=show_products).pack(pady=5)

    show_products()

def sale_panel():
    win = tk.Toplevel()
    win.title("Supermarket Sales Panel")
    win.geometry("400x400")

    products = load_products()
    cart = []

    listbox = tk.Listbox(win, width=50)
    listbox.pack(pady=10)
    for p in products:
        listbox.insert(tk.END, f"{p['name']} - {p['price']} USD (Stock: {p['quantity']})")

    tk.Label(win, text="Quantity to buy:").pack()
    quantity_entry = tk.Entry(win)
    quantity_entry.pack()

    def add_to_cart():
        a = listbox.curselection()
        if not a:
            return messagebox.showwarning("Error", "Select a product first.")
        item = products[a[0]]
        try:
            q = int(quantity_entry.get())
        except ValueError:
            return messagebox.showwarning("Error", "Quantity must be a number.")
        if q <= 0:
            return messagebox.showwarning("Error", "Quantity must be greater than zero.")
        if q > item["quantity"]:
            return messagebox.showwarning("Error", "Not enough stock.")
        cart.append({"name": item["name"], "price": item["price"], "count": q})
        messagebox.showinfo("Added", f"{item['name']} × {q} added to cart.")

    def make_invoice():
        if not cart:
            return messagebox.showwarning("Error", "Cart is empty.")
        total = sum(c["price"] * c["count"] for c in cart)
        with open("invoice.txt", "w") as f:
            f.write("Supermarket Invoice\n")
            f.write("------------------\n")
            for c in cart:
                f.write(f"{c['name']} × {c['count']} = {c['price']*c['count']}\n")
            f.write("------------------\n")
            f.write(f"Total: {total}\n")
        for c in cart:
            for p in products:
                if p["name"] == c["name"]:
                    p["quantity"] -= c["count"]
        save_products(products)
        messagebox.showinfo("Success", "Invoice saved successfully.")
        win.destroy()

    tk.Button(win, text="Add to Cart", command=add_to_cart).pack(pady=5)
    tk.Button(win, text="Create Invoice", command=make_invoice).pack(pady=10)

def main_menu():
    root = tk.Tk()
    root.title("Supermarket System")
    root.geometry("300x200")
    tk.Label(root, text="Welcome to the Supermarket System", font=("Arial", 12)).pack(pady=20)
    tk.Button(root, text="Admin Panel", width=20, command=admin_panel).pack(pady=10)
    tk.Button(root, text="Sales Panel", width=20, command=sale_panel).pack(pady=10)
    root.mainloop()

main_menu()
