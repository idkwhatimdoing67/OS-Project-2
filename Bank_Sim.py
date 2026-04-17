import threading
import random
import time
# Need for the plan of using semaphores and then sleep times

# Define global constraints with these limits
door_limit = threading.Semaphore(2) # Allow 2 customers in
safe_limit = threading.Semaphore(2) # Allow 2 tellers in
manager_limit = threading.Semaphore(1) # Allow 1 manager

# Availability semaphores
teller_available = threading.Semaphore(0) # Signals if teller is free
customer_ready = threading.Semaphore(0) # Signals customer is ready at teller's desk

# Define arrays of signals for the 3 tellers and 50 customers
teller_response = [threading.Semaphore(0) for _ in range(3)]
customer_response = [threading.Semaphore(0) for _ in range(50)]

# Shared list
teller_desk = [None] * 3 # Allows customers to "drop off" instructions to tellers; tellers read.  1 for each teller

