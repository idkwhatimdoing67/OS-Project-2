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

