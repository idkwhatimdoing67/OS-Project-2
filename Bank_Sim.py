import threading
import random
import time
# Need for the plan of using semaphores and then sleep times


# Intialization Portion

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



# Customer class
class Customer:
    def __init__(self, cust_id):
        self.cust_id = cust_id
        self.personal_response = threading.Semaphore(0) # Semaphore for teller interaction
        self.assigned_teller_id = None
    
    # Method will call private methods to walk through customer day
    def run_journey(self):
        self._enter_bank()
        teller_id = self._wait_for_teller()
        self._perform_handshake()
        self._exit_bank()
        
        
    # Method will randomize and return customer transaction choice
    def _decide_transaction(self):
        return random.choice(["Deposit", "Withdrawal"])
    
    # Handles entrance portion of plan
    def _enter_bank(self):
        time.sleep(random.randint(0,100)/1000.0) # Handle sleep
        door_limit.acquire() # Can customer fit in limit?
        print(f"Customer {self.cust_id}: enters bank")
    
    
    def _wait_for_teller(self):
        # Customer waits to match with teller
        teller_available.acquire() #Is there an available teller?
        with list_lock:
            t_id = ready_teller_ids.pop(0)
        print(f"Customer {self.cust_id} [Teller {t_id}]: selects teller")
        return t_id
    
    def _perform_handshake(self):
        # ID and Transaction exchange
        # Give ID
        teller_desk[teller_id] = self.cust_id
        customer_ready.release()
        
        # Give transaction type
        teller_response[teller_id].acquire()
        teller_desk[teller_id] = self.transaction_type
        customer_ready.release()
        
    def _exit_bank(self):
        # Wait for completion and leave
        self.personal_response.acquire()
        print(f"Customer {self.cust_id} [Teller {self.assigned_teller_id}]: leaves teller")
        door_limit.release()
        print(f"Customer {self.cust_id}: leaves bank")

        
# Teller Class
class Teller:
    def __init__(self, teller_id):
        # Initialize self attributes
        self.teller_id = teller_id
        self.personal_response = teller_response[teller_id]
        self.current_cust_id = None
    
    def run_work_loop(self):
        #Signal everyone that teller is ready
        #Wait for customer to approach/provide ID
        #Ask for transaction, wait for mailbox drop on shared list       
        #Need to determine if a withdrawal or deposit
            # Individual methods can handle this logic
    
    def _signal_ready(self):
    
    def _process_withdrawal(self):
    
    def _process_deposit(self):
    
    def _access_safe(self):
    
    def _complete_transaction(self):
    
        
        