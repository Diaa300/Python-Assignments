# -----------------------------------
# ---Errors And Exceptions Raising---
# -----------------------------------

x = "Diaa"
if type(x) != int:

    raise ValueError("Only Numbers Allowed")

print("Print Messege After If Condition")


# def validate_product(name, price, stock):
#     if not name.strip():
#         raise ValueError("Product name cannot be empty!")
#     if price <= 0:
#         raise ValueError("Price must be greater than zero!")
#     if stock < 0:
#         raise ValueError("Stock cannot be negative!")
#     print(f"Product '{name}' is valid and ready to be added.")

# validate_product("Laptop", 15000, 5)
# # validate_product("Mouse", -100, 10)