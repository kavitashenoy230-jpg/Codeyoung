from tkinter import *
from tkinter import Toplevel
menu={'Fries Meal': 100,
     'Lunch Meal': 200,
     'Burger Meal': 120,
     'Pizza Meal': 200,
     'Cheese Burger': 150,
     'Drink': 70
}
import datetime
screen = Tk()
screen.geometry('500x600')
screen.title("Restraunt Management System")
t=datetime.datetime.now().strftime('%c')
Label(screen,text="Restraunt Management System",font=('Gabriola',25,'bold'),fg='dodgerblue',width=100).pack(ipadx=5,ipady=5)
Label(screen,text=t,font=('Gabriola',15,'bold'),fg='dodgerblue',width=100).pack(ipadx=5,ipady=0)
formbox=Frame(screen)
formbox.pack(fill=X)
def newField(label,row,col):
    Label(formbox,text=label,font=('Gabriola',12,'bold'),fg='dodgerblue').grid(row=row,column=col)
    e=Entry(formbox,font=('Gabriola',12,'bold'),bg='lightblue')
    e.grid(row=row,column=col+1)
    return e
orderInput=newField('Order No',0,0)
friesInput=newField('Fries Meal',1,0)
lunchInput=newField('Lunch Meal',2,0)
burgerInput=newField('Burger Meal',3,0)
pizaaInput=newField('Pizza Meal',4,0)
cheeseInput=newField('Cheese Burger',5,0)
drinkInput=newField,('Drink',0,3)

ButtonBox = Frame(screen)
ButtonBox.pack(fill=X,pady=10)
def makeButton(label,fun=None):
    Button(ButtonBox,text=label,font=('sans-serif',12,'bold'),bg='dodgerblue',border=10,relief=RAISED,command=fun).pack(ipadx=30,ipady=2,padx=10,side=LEFT)

def showMenu():
    menuBox=Toplevel(screen)
    menuBox.title('Menu')
    menuBox.geometry('300x400')
    menuBox.columnconfigure(0,weight=1)
    menuBox.columnconfigure(1,weight=1)
    Label(menuBox,text='Item',font=('Gabriola',15,'bold'),bg='darkblue',fg='dodgerblue',width=50).grid(row=0,column=0)
    Label(menuBox,text='Price',font=('Gabriola',15,'bold'),bg='darkblue',fg='dodgerblue',width=50).grid(row=0,column=1)
    for index,item in enumerate(menu.keys()):
        Label(menuBox,text=item,font=('Gabriola',15,'bold'),fg='dodgerblue').grid(row=index+1,column=0)
        Label(menuBox,text=menu[item],font=('Gabriola',15,'bold'),fg='dodgerblue').grid(row=index+1,column=1)


makeButton('Price',showMenu)
makeButton('Total')
makeButton('Reset')
makeButton('Exit',lambda:screen.destroy())

screen.mainloop()