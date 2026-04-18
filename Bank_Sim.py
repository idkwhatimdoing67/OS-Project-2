import threading
import random
import time
# Need for the plan of using semaphores and then sleep times

'''
Overall Code Structure:
    Initialization
    Customer Class
    Teller Class
    Main

'''


# Intialization Portion

# Define global constraints with these limits
door_limit = threading.Semaphore(2) # Allow 2 customers in
safe_limit = threading.Semaphore(2) # Allow 2 tellers in
manager_limit = threading.Semaphore(1) # Allow 1 manager

#List lock initialization
list_lock = threading.Lock()

# Availability
teller_available = threading.Semaphore(0) # Signals if teller is free
customer_ready = [threading.Semaphore(0) for _ in range(3)] # Signals customer is ready at teller's desk
customers_left = 50

# Define arrays of signals for the 3 tellers and 50 customers
teller_response = [threading.Semaphore(0) for _ in range(3)]
customer_response = [threading.Semaphore(0) for _ in range(50)]

# Shared list
teller_desk = [None] * 3 # Allows customers to "drop off" instructions to tellers; tellers read.  1 for each teller

# Actual Customers/Tellers
customer_objects = [] # List of customers
ready_teller_ids = [] # List to hold available tellers


# Customer class
class Customer:
    def __init__(self, cust_id):
        self.cust_id = cust_id
        self.personal_response = threading.Semaphore(0) # Semaphore for teller interaction
        self.assigned_teller_id = None
        self.transaction_type = self._decide_transaction()
    
    # Method will call private methods to walk through customer day
    def run_journey(self):
        self._enter_bank()
        self.assigned_teller_id = self._wait_for_teller()
        self._perform_handshake()
        self._exit_bank()
        
        
    # Method will randomize and return customer transaction choice
    def _decide_transaction(self):
        self.transaction_type = random.choice(["Deposit", "Withdrawal"])
        print(f"Customer {self.cust_id} []: wants to perform a {self.transaction_type} transaction") # Added output print
        return self.transaction_type
    
    # Handles entrance portion of plan
    def _enter_bank(self):
        print(f"Customer {self.cust_id} []: going to bank.")
        time.sleep(random.randint(0,100)/1000.0) # Handle sleep
        door_limit.acquire() # Can customer fit in limit?
        print(f"Customer {self.cust_id} []: entering bank.")
        print(f"Customer {self.cust_id} []: getting in line.")
    
    
    def _wait_for_teller(self):
        # Customer waits to match with teller
        print(f"Customer {self.cust_id} []: selecting a teller.")
        teller_available.acquire() #Is there an available teller?
        with list_lock:
            t_id = ready_teller_ids.pop(0)
        print(f"Customer {self.cust_id} [Teller {t_id}]: selects teller")
        return t_id
    
    def _perform_handshake(self):
        # ID and Transaction exchange
        # Give ID
        print(f"Customer {self.cust_id} [Teller {self.assigned_teller_id}] introduces itself")
        teller_desk[self.assigned_teller_id] = self.cust_id
        customer_ready[self.assigned_teller_id].release() # Adjusted for new customer_ready list
        
        # Give transaction type
        teller_response[self.assigned_teller_id].acquire()
        print(f"Customer {self.cust_id} [Teller {self.assigned_teller_id}]: asks for {self.transaction_type} transaction")
        teller_desk[self.assigned_teller_id] = self.transaction_type
        customer_ready[self.assigned_teller_id].release()
        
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
        # Main loop will need to work until all 50 customers are served
        global customers_left # Call the global var for counting.
        while True:
            # Check if customers done
            with list_lock:
                if customers_left <= 0:
                    print(f"Teller {self.teller_id} []: leaving for the day")
                    return # Exit thread instead of a break
                
            print(f"Teller {self.teller_id} []: ready to serve")
            print(f"Teller {self.teller_id} []: waiting for a customer")
            self._signal_ready() # Signals
            
            
        #Wait for customer to approach/provide ID
            customer_ready[self.teller_id].acquire()
            
            # New Check after customers wake up, ideally fix weird hanging issue
            with list_lock:
                if customers_left <= 0:
                    print(f"Teller {self.teller_id} []: leaving for the day")
                    return
                
            # Proceed with cutomer approach/provide ID
            self.current_cust_id = teller_desk[self.teller_id]
            print(f"Teller {self.teller_id} [Customer {self.current_cust_id}]: serving a customer")
            
        #Ask for transaction, wait for mailbox drop on shared list 
            print(f"Teller {self.teller_id} [Customer {self.current_cust_id}]: asks for transaction")
            self.personal_response.release() #Teller is ready for the transaction type 
            customer_ready[self.teller_id].acquire()
            transaction = teller_desk[self.teller_id]
            
            print(f"Teller {self.teller_id} [Customer {self.current_cust_id}]: handling {transaction} transaction")
            
        #Need to determine if a withdrawal or deposit
            if transaction == "Withdrawal":
                self._process_withdrawal()
            else:
                self._process_deposit()
            
            self._complete_transaction()
    
    def _signal_ready(self):
        # Just let everyone know that teller is ready
        with list_lock:
            ready_teller_ids.append(self.teller_id)
        teller_available.release()
    
    def _process_withdrawal(self):
        # For withdrawals we need extra logic before safe call
        # Interaction with manager
        print(f"Teller {self.teller_id}: is going to the manager")
        manager_limit.acquire() #Check if available
        print(f"Teller {self.teller_id}: is getting permission from the manager")
        
        # Manager interaction lasts 5-30ms
        time.sleep(random.randint(5,30)/ 1000.0)
        manager_limit.release()
        self._access_safe()
        
    def _process_deposit(self):
        # For deposits we don't need manager approval, go to safe
        self._access_safe()
        
    def _access_safe(self):
        # Safe access logic
        print(f"Teller {self.teller_id}: is going to the safe")
        safe_limit.acquire() # Check what our limit is
        print(f"Teller {self.teller_id}: is in the safe")
        
        # Safe transaction should last 10-50ms according to assignment
        time.sleep(random.randint(10, 50)/1000.0)
        safe_limit.release()
        print(f"Teller {self.teller_id}: is leaving the safe")
        
    def _complete_transaction(self):
        global customers_left # Grabs the global var
        print(f"Teller {self.teller_id}: finishes transaction for Customer {self.current_cust_id}")
        customer_objects[self.current_cust_id].personal_response.release() # Wake up customer so they can exit.
        
        # Decrements customer amount from global counter.  If empty we close bank.
        with list_lock:
            customers_left -= 1
            if customers_left == 0:
                print("Teller: All customers served. Bank closing.")
        
        
        
# Main Driver
if __name__ == "__main__":
    
    # Create teller threads
    tellers = []
    for i in range(3):
        t_obj = Teller(i) # Instantiate teller class objects
        t_thread = threading.Thread(target=t_obj.run_work_loop) # Points the thread to the teller loop method
        tellers.append(t_thread) # Puts teller thread into list
        t_thread.start() # Starts the work
        
    # Create customer objects/threads
    customer_threads = []
    for i in range(50):
        c_obj = Customer(i) # Instantiate customer class objects
        
        # Store customer object in the global list for teller class
        customer_objects.append(c_obj)
        c_thread = threading.Thread(target=c_obj.run_journey) # Start the threat toward class driver method (like teller loop)
        customer_threads.append(c_thread) # Append thread to list
        
        c_thread.start() # Start thread
    
    # Need to make sure the threads can actually execute, implement .joins below
    # This should make sure every customer completes their "day" before moving on
    for ct in customer_threads:
        ct.join()
    
    for i in range(3):
        customer_ready[i].release()
        
    # This should ensure every teller completes their customer list for the "day"
    for tt in tellers:
        tt.join()
    
    print("The bank closes for the day.") # Final completion output
    