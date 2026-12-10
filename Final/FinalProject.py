""" code to insert into terminal

export APIFY_TOKEN="API TOKEN"
 """



import requests
import os 
import customtkinter as tk
root = tk.CTk()
root.geometry("600x800")
root.columnconfigure((0,1,2), weight = 1)

url= "https://api.apify.com/v2/actors/seemuapps~safeway-albertsons-scraper/run-sync-get-dataset-items?"

token = os.environ["APIFY_TOKEN"]

headers = {
    "Authorization": f"Bearer {token}"
}

def get_price(item):
    return item.get ("price")

def button_clicked():
    search = entry.get()
    label.configure(text=search)
    results_box.delete("1.0","end")

    if deals_checkbox.get() == 1:
        deals_only = True
    else:
        deals_only = False

    if stock_checkbox.get() == 1:
        stock_only = True
    else:
        stock_only = False

    max_results= int(results_menu.get())

    grocery_data = {
     "banner": "starmarket",
     "dealsOnly": deals_only,
     "inStockOnly": stock_only,
     "keywords": [search],
     "maxItems": max_results,
     "proxyConfiguration": {
         "useApifyProxy": True
     },
     "storeId": "602",
     "zipCode": "02199"
}

    response = requests.post(
        url,
        json=grocery_data,
        headers=headers,
        timeout=180
)

    print (response.status_code)

    data = response.json()

    sort_selection = sort_menu.get()

    if sort_selection == "Low to High":
        data.sort(key=get_price)

    elif sort.selection == "High to Low":
        data.sort(key=get_price,reverse=True)


    count = 0

    for item in data:
        item_name = item.get("name")
        item_price = item.get("price")
        item_regular_price = item.get ("regularPrice")
        item_aisle = item.get ("aisleLocation")
        item_stock = item.get("inStock")
        item_promotion = item.get ("promoText")

        if stock_only == True:
            if item_stock != True:
                continue

        if deals_only == True:
            if item_price is None or item_regular_price is None:
                continue
            if item_price >= item_regular_price:
                continue

        count += 1

        results_box.insert("end", f"{item_name}\n")
        results_box.insert("end", f"Price:${item_price}\n")
        results_box.insert("end", f"Location: {item_aisle}\n")
        results_box.insert("end", f"In stock: {item_stock}\n")

        if item_price is not None and item_regular_price is not None:
             if item_price < item_regular_price:
                savings = item_regular_price - item_price
                results_box.insert("end", f"On Sale. Savings = ${round(savings, 2)}\n")

        if item_promotion is not None:
           results_box.insert("end", f"{item_promotion}\n")

        results_box.insert("end", "--------\n\n")

    
    if count == 0:
        label.configure(text= "no products available")
    else:
         label.configure(text=f"{count} matching products found.")


title= tk.CTkLabel(root, text= "Star Market Groceries")
title.grid(column=0, row=0, columnspan=3, pady=10)

entry = tk.CTkEntry(root, placeholder_text= "Enter grocery item")
entry.grid(column=0, row=1, columnspan=2, sticky= "ew", padx=10)

button = tk.CTkButton(root, text= "Search", command= button_clicked)
button.grid(column=2,row=1, sticky="ew", padx=10)

deals_checkbox = tk.CTkCheckBox(root, text= "Only show deals")
deals_checkbox.grid(column=0, row=2, pady=10)

stock_checkbox= tk.CTkCheckBox(root, text= "Only Items in Stock")
stock_checkbox.grid(column=1, row=2, pady=10)

label= tk.CTkLabel(root, text= "Search Results")
label.grid(column= 0, row=3, columnspan=3, pady=10)

results_box = tk.CTkTextbox(root, height = 500)
results_box.grid(column=0, row=4, columnspan=3, sticky= "nsew", padx=10, pady=10)

results_menu = tk.CTkOptionMenu (root, values=["10", "20", "30", "50"])
results_menu.grid(column= 2, row=3, padx=10,pady=10)
results_menu.set("10")

sort_menu= tk.CTkOptionMenu(root, values=["Default", "Low to High", "High to Low"])
sort_menu.grid(column=2, row=2, padx=10, pady=10)
sort_menu.set("Default")
                         
                                            

root.mainloop()