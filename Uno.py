import math
import random
from tkinter.messagebox import showinfo
from tkinter import*
numofpl=2
rev=0
Move=random.randint(0, numofpl-1)
number=52
Numofcards=[]
Numofcards2=[]
count=0
colour=5
count2=0
Decklength=108
PENALTY=4
def start():
    global numofpl, rt4
    def scale_get(text):
        global rt4, numofpl
        numofpl=text
        rt4.destroy()
        start2()

    rt4=Tk()
    rt4.geometry("{0}x{1}+0+0".format(rt4.winfo_screenwidth(), rt4.winfo_screenheight()))
    rt4.resizable(False, False)
    Label(rt4, text='choose the number of players', height=5, width=55, font=('Arial', 30, 'bold')).grid(row=0, column=0, stick='we')
    scale=Scale(rt4, orient=HORIZONTAL, from_=2, to=12, length=600, width=45, bg='yellow', font=('Arial', 30, 'bold'))
    scale.grid(row=1, column=0, stick='nswe')
    Button(rt4, text='choose', height=5, font=('Arial', 30, 'bold'), bg='green', fg='white', command=lambda: scale_get(scale.get())).grid(row=2, column=0, stick='nswe')
    rt4.mainloop()
def setstr():
    global rt, Numofcards, Buttonlist
    print(Numofcards2)
    for i in range(numofpl):
       Buttonlist[i].config(text=str(Numofcards2[i]))
def botchoose():
    global Move, number, deck, lastcard
    ablelist=[]
    for i in Cardsinfo[Move]:
        if stat(lastcard, transfer(i))==0:
            ablelist.append(i)
    if ablelist==[]:
        Cardsinfo[Move].append(deck.pop())
        Numofcards2[Move]+=1
        if stat(lastcard, transfer(Cardsinfo[Move][-1]))==0:
            choice=Cardsinfo[Move][-1]
        else:
            choice=0
    else:
      choice=random.choice(ablelist)
    choose(choice)
def move(Movelocal):
    global number, count2, Move, PENALTY
    if number in range(77, 93) and count2==0:
        if number in range(77, 85):
            Numofcards2[Move]+=2
            for i in range(2):
              Cardsinfo[Move].append(deck.pop())
        else:
            pass
        Move=(Move+(-1)**rev)%numofpl
        print(Move, 6)
        count2+=1
        setstr()
        return
    elif number in range(105, 109) and count2==0:
        Numofcards2[Move]+=PENALTY
        for i in range(PENALTY):
              Cardsinfo[Move].append(deck.pop())        
        Move=(Move+(-1)**rev)%numofpl
        count2+=1
        setstr()
    else:
        pass
    if Move==0:
        root2()
    else:
        botchoose()
def choose(chosennumber):
  global lastcard, rt2, numofpl, rev, Move, number, rt, Lastcard, colour, count2, deck, Decklength
  #setstr()
  print(colour+900)
  Bool2=False
  if colour==5 and len(lastcard)==3:
      lastcard.remove(lastcard[-1])
  if chosennumber==0:
      if Move==0:
        print(colour)
        if colour==5 or True:
          rt2.destroy()
        Bool2=True
      Move=(Move+(-1)**rev)%numofpl
      if Bool2:
          root1()
      setstr()
  else:
    count2=0
    number=chosennumber
    lastcard=transfer(number)
    Numofcards2[Move]-=1
    colour=5
    if chosennumber>100:
        colour=root3()%4
    print(colour)
    if Numofcards2[Move]==0:
        if Move==0:
            showinfo('', 'You won!')
            rt2.destroy()
        else:
            showinfo('', f'bot {Move} won!')
            rt.destroy()
        input()
    Cardsinfo[Move].remove(chosennumber)
    if lastcard[1]==12:
        print('rev')
        rev+=1
    if Move==0:
        if colour==5:
          rt2.destroy()
        Bool2=True
    Move=(Move+(-1)**rev)%numofpl
    if len(deck)<10:
            lst3=[number]
            for j in Cardsinfo:
                for k in j:
                    lst3.append(k)
            deck=shuffle(list({i for i in range(109) if i not in lst3}))
    if Bool2:
        root1()
    Lastcard=paint_a_card(number, master=rt, state=1)
    Lastcard.place(relx=9/20, rely=2/5)
    setstr()   
def stat(lastcard, list1):
    global Move, colour
    if colour!=5 and len(lastcard)==2:
        print(0)
        lastcard.append(colour)
    elif colour!=5 and len(lastcard)==3:
        lastcard[2]=colour
    Bool1=True
    print(lastcard)
    Colour=lastcard[0]-1
    if list1==[0, 14]:
      if lastcard[0]==0:
            Colour=lastcard[2]
            colour=5
      for i in Cardsinfo[Move]:
            if i<101 and (i-1)%4==Colour:
               Bool1=False
               break
      if Bool1:
        print('a')
        return 0
      else:
        return 1
    if lastcard[0]==0:
        if lastcard[2]==list1[0]-1 or list1[0]==0:
            print('b')
            return 0
        return 1
    if list1[0]*(list1[0]-lastcard[0])*(list1[1]-lastcard[1])==0:
        print('c')
        return 0
    return 1
def paint_a_card(number, state=0, master='rt2'):
    global lastcard, count, rt, rt2
    if master=='rt2':
        master=rt2
    list1=transfer(number)
    if state==0:
        count+=1
        return Button(master, bg=color(list1), text=mean(list1), width=20, height=10, fg='white', font='25', command=lambda:choose(number))
    return Label(master, bg=color(list1), text=mean(list1), width=20, height=10, fg='white', font='25')
def start2():
    global deck, number, Decklength
    global Cardsinfo
    Cardsinfo=[]
    deck=shuffle(list(range(1, Decklength+1)))
    for i in range(numofpl):
        Cardsinfo.append([])
        for j in range(7):
            Cardsinfo[-1].append(deck.pop())
        Numofcards2.append(7)
    while deck[-1]>76:
      deck.insert(random.randint(0, len(deck)-2), deck.pop())
    number=deck.pop()
    print(Cardsinfo)
    root1()
def shuffle(list1):
    return random.sample(list1, k=len(list1))
def transfer(number):
    if number<101:
        return [(number-1)%4+1, round((number-1/24)/8)]
    else:
        return [0, round(number/5-7.4)]
def color(lastcard):
    colorlist=['black','red', 'blue', 'orange', 'green']
    return colorlist[lastcard[0]]
def mean(lastcard):
    meanlist=[0,1,2,3,4,5,6,7,8,9, '+2', 'stop', 'rev', 'ord', '+4']
    return str(meanlist[lastcard[1]])
def root1(Par=1):
    global lastcard, number, Move, Lastcard, Buttonlist
    lastcard=transfer(number)
    global rt
    rt=Tk()    
    rt.geometry("{0}x{1}+0+0".format(rt.winfo_screenwidth(), rt.winfo_screenheight()))
    rt.resizable(False, False)
    Buttonlist=list()
    btn=Button(rt, bg='red', text=Numofcards2[0],width=10, height=5, fg='white', command=lambda:move(Move), font='25')
    Buttonlist.append(btn)
    btn.place(relx=((3/5)*4/5), rely=((1/2+4/7))*4/5)
    for i in range(1, numofpl):
      lbl=Label(rt, bg='red', text=Numofcards2[i], width=10, height=5, fg='white', font='25')
      Buttonlist.append(lbl)
      lbl.place(relx=(((math.sin(2*math.pi*i/numofpl))/2+3/5)*4/5), rely=(((math.cos(2*math.pi*i/numofpl))/2+4/7))*4/5)
    setstr()
    Lastcard=paint_a_card(number, state=1, master=rt)
    Lastcard.place(relx=9/20, rely=2/5)
    rt.mainloop() 
def root2():
    global rt, rt2, lastcard, count
    rt.destroy()
    rt2=Tk()
    rt2.resizable(False, False)
    rt2.geometry("{0}x{1}+0+0".format(rt2.winfo_screenwidth(), rt2.winfo_screenheight()))
    print(Numofcards2)
    for i in Cardsinfo[0]:
        paint_a_card(i, state=stat(lastcard, transfer(i))).grid(row=int((Cardsinfo[0].index(i))/7), column=(Cardsinfo[0].index(i))%7)
    if count!=0:
        count=0
        rt2.mainloop()
    else:
      Cardsinfo[Move].append(deck.pop())
      Numofcards2[Move]+=1
      if stat(lastcard, transfer(Cardsinfo[0][-1]))==0:
         choose(Cardsinfo[0][-1])
      else:
         choose(0)
def root3():
    def Set_Colour(col):
        global rt3, Colou
        rt3.destroy()
        Colou=col
    global Move, rt3, rt, rt2, Colou
    if Move==0:
      Colou=0
      rt2.destroy()
      rt3=Tk()
      rt3.resizable(False, False)
      rt3.geometry("{0}x{1}+0+0".format(rt3.winfo_screenwidth(), rt3.winfo_screenheight()))
      Button(rt3, bg='red', height=25, width=100, command=lambda:Set_Colour(0)).grid(row=0, column=0, stick='nswe')
      Button(rt3, bg='blue', height=25, width=100, command=lambda:Set_Colour(1)).grid(row=0, column=1, stick='nswe')
      Button(rt3, bg='green', height=25, width=100, command=lambda:Set_Colour(3)).grid(row=1, column=0, stick='nswe')
      Button(rt3, bg='yellow', height=25, width=100, command=lambda:Set_Colour(2)).grid(row=1, column=1, stick='nswe')
      rt3.mainloop()
      return Colou
    else:
        lst=[0,0,0,0]
        for i in Cardsinfo[Move]:
            if i<101:
                lst[i%4]+=1
        return lst.index(max(lst))
start()                                           
