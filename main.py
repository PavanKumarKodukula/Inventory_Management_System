from inventory import *

while True:

    print("\n" + "=" * 45)
    print("       INVENTORY MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Purchase Product")
    print("7. Exit")
    print("=" * 45)

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        product_id = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        category = input("Enter Category: ")
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Quantity: "))

        result = add_product(product_id,name,category,price,quantity)
        print(result)

    elif choice == 2:

        if not view_products():
            print("No Products Available")

    elif choice == 3:

        search_id = int(input("Enter Product ID: "))

        product = search_product(search_id)

        if product:
            product.display()
        else:
            print("Product Not Found")

    elif choice == 4:

        update_id = int(input("Enter Product ID: "))

        while True:

            print("\n===== UPDATE MENU =====")
            print("1. Update Name")
            print("2. Update Category")
            print("3. Update Price")
            print("4. Update Quantity")
            print("5. Exit Update")

            update_choice = int(input("Enter Your Choice: "))

            if update_choice == 5:
                print("Update Completed")
                break

            elif update_choice == 1:
                value = input("Enter New Name: ")

            elif update_choice == 2:
                value = input("Enter New Category: ")

            elif update_choice == 3:
                value = float(input("Enter New Price: "))

            elif update_choice == 4:
                value = int(input("Enter New Quantity: "))

            else:
                print("Invalid Choice! Please Try Again.")
                continue

            result = update_product(update_id, update_choice, value)

            if result is True:
                print("Updated Successfully")

            elif result == "Invalid Price":
                print("Invalid Price")

            elif result == "Invalid Quantity":
                print("Invalid Quantity")

            elif result is None:
                print("Product Not Found")
                break

    elif choice == 5:

        delete_id = int(input("Enter Product ID: "))

        if delete_product(delete_id):
            print("Product Deleted Successfully")
        else:
            print("Product Not Found")

    elif choice == 6:

        product_id = int(input("Enter Product ID: "))
        purchase_qty = int(input("Enter Quantity: "))

        result = purchase_product(product_id, purchase_qty)

        if result is None:
            print("Product Not Found")

        elif result == "Invalid Quantity":
            print("Invalid Quantity")

        elif result == "Insufficient Quantity":
            print("Insufficient Quantity")

        else:
            product = result["product"]
            quantity = result["quantity"]
            total = result["total"]

            print("\n" + "=" * 45)
            print("             PURCHASE BILL")
            print("=" * 45)
            print(f"Product ID   : {product.get_product_id()}")
            print(f"Product Name : {product.get_name()}")
            print(f"Category     : {product.get_category()}")
            print(f"Price        : ₹{product.get_price():.2f}")
            print(f"Quantity     : {quantity}")
            print("-" * 45)
            print(f"Total Amount : ₹{total:.2f}")
            print("=" * 45)
            print("       Purchase Successful")
            print("=" * 45)
            
    elif choice == 7:

        print("Thank You!")
        break

    else:

        print("Invalid Choice! Please Try Again.")