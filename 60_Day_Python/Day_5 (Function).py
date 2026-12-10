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

def check_server_status(server_name, status):
        print(f"Server: {server_name}")
        print(f"Current Status: {status}")

check_server_status("Auth-Server", "Online")
check_server_status("Payment-Server", "Maintenance")
check_server_status("Database-Server", "Offline")
