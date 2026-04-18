4/17/2026 3:07 PM:
Getting started with the initial setup of the project now.  I've set up the git and looked through the example.  Right now I want to focus up on defining requirements and more-so physically writing down steps/processes to blueprint how I want my code to work.

I'll jot down those details here.

Right now I'd like to start with one file.  As of now I'm hopeful I can keep all the logic organized better with a single python script rather than trying to move around multiple files and keep track of everything.

Initial Plan:
Start Program (duh)
Initialize the semaphores
Then split into two routes:

Route A (Spawn 3 teller threads):
Signal that teller is ready to serve
Wait for customer
Ask for transaction
If withdrawal:
    Request a manager semaphore
    Sleep
    Release manager
Request Safe semaphore
Sleep
Release safe
Customer done
Wait for customer to leave

Route B (Spawn 50 Customer threads):
Decide transaction: Deposit/Withdraw
Sleep
Enter Door
Wait for teller
Match with teller
Introduce ID to teller
Give transaction type to teller
Wait for teller to finish
Leave bank/release door


These routes technically aren't routes but at least conceptually it helps for me when I make my design notes.  Route A models the teller POV of the day while Route B is the customer POV.
Hopefully we can follow this plan for implementation and it'll be a done deal but I doubt it's that easy.

3:40 PM
Just created Bank_Sim.py, ran a quick Hello World to test terminal output, success.
Going to try and start implementing the plan.

Alright, update on the start of code:
We've define global limits so we can say we only have certain amounts of green lights going at once.
I'm thinking about the problem as a red light green light concept.

We define the availability of tellers and customers then finally provide arrays to hold responses of all tellers and customers
    These are initialized as Semaphore 0, logic being to keep everyone at red-light and then providing explicit instructions to go to green.

Finally we provide a 'mailbox' for customers to drop off their instructions to tellers and the tellers can each read one.


4:02 PM
Alright now the harder part begins.  Looking through my design notes I have a bit of a map of the functions for how a customer's day goes and a teller's day goes.  While I defined the teller first I think, I'd rather start with customer due to some of the manager logic with the teller.  It feels simpler but maybe wrong on that.

I think I want to ignore the thread initialization right now, spawning customers right now would be headless chickens.  If I can write a class for the customers I wonder if I can encapsulate the logic they'll need.

Ok I've got an outline for the class UML for customer.  Honestly might submit some of these diagrams I make in with the project but whoever's reading this don't hold me to that.  I don't want to promise something and have those diagrams go out the window later.

Anyway, general plan:
Customer Class
Class Vars:
    customer_id
    transaction_type
    personal_response semaphore
Methods:
    init(id)
    run_journey
    decide_transaction
    enter_bank
    wait_for_teller
    perform_handshake
    exit

This should ideally walk through the customer's day with these different pieces feeding into the run_journey method.
If this structure works (fingers crossed) then I can copy this design for the teller

4:37 PM

Worked on implementation, tried to dive into code and immediately confused myself.  Scrapped the code and worked from top down in just defining the classes and keeping everything organized with comments.

Defined the pieces of the class and how they should fit together so I can focus attention on the smaller methods rather than the over-arching process right now.

Looks like now, obviously I can't test it yet so this may be horrid, but the design feels cleaner splitting up the smaller methods.  After dividing up the tasks I was able to write in the logic for the steps of the customer's day.  The class structure looks mostly complete and so far I like the design so I'm going to work on building up a teller class as well to see if I can't streamline this thing.


5:01 PM
Alright looking more into translating teller tasks into a UML here's the general writeup:
    Also I just realized I define class variables as inputs earlier in my older log version, I doubt that means anything to whoever's reading the final version but fun fact

Teller Class:
    Class Vars: tellerId, semaphore response
    Methods:
    init
    run_work (same as journey with customer, we cover teller's POV of day)
    signal_ready
    process_withdrawal
    process_deposit
    complete_transaction

Now, unlike before, I'm actually going to follow the UML structure to the t and work on walking through conceptually in the code before wasting my time trying to spit code onto the screen.
    Side-note, I'm so happy I'm making two of these classes.  Building teller gave me a structural fix I would've needed for customer class (I forgot self in the input of init for customer)

Small addition, adding a method to teller class, access_safe
    This way since when I'm planning this out if we're going to be accessing the safe in multiple methods it makes more sense to call this rather than re-write logic.  Might just be over-engineering on my part but fingers crossed this works well

Overall update, wrote in the logic for the loop class (well general conceptual flow) and wrote the method names to begin filling in the structure next.

5:35 PM
So far coded the logic for accessing the safe as well as signal ready.
Withdrawal and deposit logic just effectively calls safe or sleeps for manager before calling safe class.

Working through logically on the final class and actual loop I think I need to revisit the global variables.  Likely need to formally draw out a diagram for the global side as well as I need to write down what I have available to reference or what I need to create.  Thankfully the UML structure has been working for me so far for customer and teller so I hope this will be fruitful.

Ok I went back to the drawing board and added a few more initialization attributes.  I've got a customer count and then the actual list structures for holding our customers and tellers.  Hopefully this'll streamline the rest of the conceptual thinking for the class building.

Ok completion logic looks straightforward with all those pieces defined in my plan now.
Working to put it all together for the final loop, very happy I worked on those small pieces first I'm hopeful I can get this to work properly first try.

Got the logic in place for the loop class, happy I got the global vars are set up.  In retrospect probably should've paid more attention to that foundation before diving into classes.  If there are issues putting this together my first check will be if I screwed up global integration with the customer class.

6:11 PM
Looked back through code, found a bug in the withdrawal logic where I released safe_limit instead of manager_limit.  Added the actual safe method call.

Going to work on the driver logic now.  I think this will be it in terms of design.  We have:
An initialization section detailing global vars and lists both will need
Customer Class that walks through customer's day
Teller Class that walks through teller's day

Now from the assignment prompt it seem that their interactions are going to be a pain.  I'm hoping the design plans are concrete enough to work but considering I'm typing this out after a bug fix I have my doubts.

Almost made a structure mistake.  Tried putting main at the top of the file for cleanliness only to be confused why it didn't know any of the classes or vars I was trying to write in.  It's at the bottom now.

I'm glad I researched the .join method before testing, wrote those in for main and hopefully this thing is idiot proof.
Will begin testing next.
First test is buggy, need to actually put the customer transaction decision into the init
Also adjusted the teller_id call in customer class from
    teller_id to self.assigned_teller_id
Adjusted a syntax bug to ready_teller_ids (not id)

6:47 PM
First new bug, looks like i created a race condition with my original customer_ready, adjusting to be a list of 3 rather than single var
    Went and updated calling of customer_ready from classes to utilize new design
    Caught one more I missed

OOO Hot damn, I think it worked.
Gotta verify but no outright errors.

Looks like compared to the sample output this is good logically but I need to clean up some of the actual outputs and be more descriptive on the step-by-step process.
    Hopefully as easy to do as I typed it here.

6:56 PM
Went in and adjusted outputs to have the print statements mirror the sample provided by the assignment

So the outputs look good but I'm seeing an issue where it seems the program hangs even when outputting correctly, this and the All customers served msg doesn't come.

Actually come to look at it the main driver closing msg doesn't print.  Seems to be a problem.

7:15 PM
Problem is fixed, looks like I needed to 
    A address when I switched customer_ready to a list I didn't update it in the main driver, seems updating to close out the whole list helped
    B needed to adjust the teller loop logic to check for customer list <= 0 before and after we .acquire the customer.
        I don't know if switching break to return helped in this case but I made that switch too in case it does.



