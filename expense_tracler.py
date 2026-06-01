my_expense={}
def add_expense():
    a= (input('enter your transportation :'))
    b=int(input('enter your pris :'))
    my_expense[a]=b
def show_expense():
   for key, value in my_expense.items():
       print(f'expenses:{key}|cost:{value}')
       total=sum(my_expense.values())
       print('your total is:',total)
while True:
    choice=input('if you want to add prise enter 1 , if you want to check the prises enter 2 ,if you want to leave enter 3 :')
    if choice == "1":
       add_expense()
    elif choice == "2":
       show_expense()
    else:
        break 
