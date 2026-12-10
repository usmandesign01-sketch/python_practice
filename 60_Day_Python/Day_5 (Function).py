# Function:
'''      Function code ka ek chhota sa block hota hai jisko hum ek naam de dete hain. 
        Jab bhi humein woh kaam karwana ho, humein poora code dobara likhne ki zaroorat 
        nahi parti — hum bas us function ka naam le kar usay call kar lete hain.'''

def check_server():
        print("Checking server status...")
        print("Server is online and running!")

# check_server()

# — Concept 2: Parameters & Arguments (Function ko Data Dena)
'''
def greet_student(name):          # 'name' ek Parameter hai
    print(f"Assalam-o-Alaikum {name}!")

greet_student("Usman")            # "Usman" ek Argument hai
greet_student("Ali")              # "Ali" doosra Argument hai
'''
'''
def check_server_status(server_name, status):
        print(f"Server: {server_name}")
        print(f"Current Status: {status}")

check_server_status("Auth-Server", "Online")
check_server_status("Payment-Server", "Maintenance")
check_server_status("Database-Server", "Offline")
'''

# def my_tax(bill):
#         tax = bill * 0.12
#         return tax
# calculate_tax = my_tax(1000)
# total = 1000 + calculate_tax
# print(f"Total bill including tax: {total}")


def calculate_discount(price, discount_percent):
        discount = price * (discount_percent/100)
        final_price = price - discount
        return final_price

payable_amount = calculate_discount(1780, 20)
print(f"Final Payable Amount: Rs. {payable_amount}")

