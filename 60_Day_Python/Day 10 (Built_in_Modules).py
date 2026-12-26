# Date: 26-Dec-2026
# Python Built-in Modules (import)
import datetime

time = datetime.datetime.now()
print("\nCurrent time: ",time)
print()
import random
print("Random Generated Number: ",random.randint(1, 100))

servers = ["Server-1", "Server-2", "Server-3", "Server-4"]
print(random.choice(servers))