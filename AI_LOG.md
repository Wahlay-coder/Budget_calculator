 i am learning backend development, i use git bash on vs code, help me write Python program with what i have and also with these Requirements

Ask for monthly income and any number of expense lines (name and amount) until the user types done.\
Reject non-numeric or negative amounts with a friendly message and ask again.\
Print total expenses, balance and savings rate as a percentage, formatted as NGN.\
Warn when expenses exceed income.\
Use at least three functions with clear names.\
Add AI_LOG.md: show where you asked AI to explain a concept or an error, what you then wrote yourself, and one suggestion you rejected and why


def get_budget():
    print ("Please list and name your montly income then type done")
    budget = []
    if budget < 0:
        print("Budget can't be negative. pleaase try again")

def add_expenses():
    print ("Please list and name your montly expenses then type done")
    expenses = []
    if expenses < 0:
        print("Expenses can't be negative. pleaase try again")
    if name == "":
        print("The name can't be empty. Please try again.")
   
def calculate_remaining():
    pass
def display_summary():
    pass
def main():
    pass


main()
```

add an input validation section. and create a basic python structure, use bash commands that work in git bash and keep the script begineer friendly and explain every line, provide the complete script and a line by line explanation.

------SUGGESTION I REJECTED------
Claude ai intially made my code with no input validation section. i rejected it because it makes the code clearer and flow better with an input validation section.