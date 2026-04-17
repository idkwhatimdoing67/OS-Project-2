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



# Customer class below
class Customer:
    def __init__(cust_id):
        self.cust_id = cust_id
        self.personal_response = threading.Semaphore(0) # Semaphore for teller interaction
        self.assigned_teller_id = None
    
    # Method will call private methods to walk through customer day
    def run_journey(self):
        # First enter bank
        # This encompasses sleep, checks if customer can fit into limit and print statement
        
        # Wait and match with teller
        
        # Perform "handshake" which will encompass: Give ID to teller, give transaction type to teller, let teller finish
        
        #Exit bank
        
    # Method will randomize and return customer transaction choice
    def _decide_transaction(self):
        return random.choice(["Deposit", "Withdrawal"])
    
    def _enter_bank(self):
    
    def _wait_for_teller(self):
    
    def _perform_handshake(self):
    
    def _exit_bank(self):