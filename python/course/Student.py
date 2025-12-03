import random

# class FlaskCards:
#     def __init__(self):
#         self.fruits_with_color = {"apple":"red","banana":"yellow","watermelon":"green","strwaberry":"red","grasp":"green","blackGrasp":"black","orange":"orange"}
#     def add_items(self):
#         fruit,color=input("Enter fruit name....."), input("Enter color of fruit...")
#         self.fruits_with_color.update({fruit:color})
#     def quiz(self):
#         while True:
#             fruit, color = random.choice(list(self.fruits_with_color.items()))
#             print("Here is your Quiz-----")
#             ans = input(f"Enter color of {fruit}----")
#             if ans.lower() == color:
#                 print("You are right.")
#             else:
#                 print(f"Wrong answer! color of {fruit} is {color}")
            
#             try:
#                 choice = int(input("Enter 0 to play again......"))
#                 if (choice):
#                     break
#             except:
#                 break
# fc = FlaskCards()
# # fc.add_items()
# print(fc.fruits_with_color)
# fc.quiz()


# class Player:
#     def __init__(self):
#         self.person_cards = []
#         self.color_list = ['H','S','K','D']
#     def cards(self):
#         i = 0
#         while i < 13:
#             while True:
#                 color = random.choice(self.color_list)
#                 number = random.randint(2,14)
#                 if(color,number) in self.person_cards:
#                     continue
#                 else:    
#                     self.person_cards.append((color,number))
#                     i += 1

#                 break
#         return self.person_cards
    
# class Game(Player):
#     def __init__(self,c1,c2):
#         Player.__init__(self)
#         self.c1 = c1
#         self.c2 = c2
#     def start(self):
#             for a in self.c1:
#                 for b in self.c2:
#                     if a == b:
#                         i = self.c2.index(b)
#                         while True:
#                             color = random.choice(self.color_list)
#                             number = random.randint(2,14)
#                             if(color,number) in self.c2 or (color,number) in self.c1:
#                                     continue    
#                             else:
#                                 self.c2[i] = (color,number) 
#                                 break   
#             return self.c1 , self.c2
   
# p1 = Player()
# p2 = Player()
# x = p1.cards()
# y = p2.cards()
# game1 = Game(x,y)
# x,y = game1.start()
# x.sort()
# y.sort()
# a_win = 0
# b_win = 0
# print(x)
# print(y)

# def card_name(a,b):
#     if b == 11:
#         namey = "Joker of "
#     elif b == 12:
#         namey = "Queen of "
#     elif b == 13:
#         namey = "King of "
#     elif b == 14:
#         namey = "Ace of "
#     elif b in range(2,11):
#         namey = f"{b} of "
#     else:
#         print("Cards is from out of Box.")
#     if a == 'H':
#         namex = 'Hearts'
#     elif a == 'K':
#         namex = "Kings"
#     elif a == "S":
#         namex = "Sparrows"
#     elif a == "D":
#         namex = "Diamonds"
#     else:
#         print("Card is from out of Box.")
    
#     return namey+namex

# def play_a():
#     global a_win
#     global b_win
#     while True:
#         print("p1 Choossing card--")
#         print(x)
#         u = input("Card---")
#         if u == 'q':
#             print("player p1 exit the game...")
#             exit()

#         clr = u[0].capitalize()
#         try:
#             nm = int(u[1:])
#         except:
#             print("Input Error")
#             continue
#         if (clr,nm) not in x:
#             print("input does not match with cards..") 
#         else:
#             break


#     p_card = []
#     poss = []
#     kill = []
#     # p_card.sort(key=lambda x : x[1]) 
#     # poss.sort(key=lambda x : x[1]) 
#     # kill.sort(key=lambda x : x[1]) 
#     for c in y:
#         if c[0] == clr:
#             p_card.append(c)
#         if c[0] == clr and c[1] > nm:
#             poss.append(c)
#         elif c[0] == 'K':
#             kill.append(c)
#     # print(poss)
#     # print(p_card)
#     # print(kill)    

#     if poss != []:
#         print(f"player p2 won with card #{card_name (poss[0][0],poss[0][1])} over #{card_name(clr,nm)}")
#         y.remove(poss[0])
#         x.remove((clr,nm))
#         b_win += 1
#         return 0
#     elif p_card != []:
#         print(f"player p1 won with #{card_name(clr,nm)} over #{card_name(p_card[0][0],p_card[0][1])}")
#         y.remove(p_card[0])
#         x.remove((clr,nm))
#         a_win += 1
#         return 1
#     elif kill !=[]:
#         print(f"player p2 won with card #{card_name(kill[0][0],kill[0][1])} over #{card_name(clr,nm)} ")
#         y.remove(kill[0])
#         x.remove((clr,nm))
#         b_win += 1
#         return 0
    
#     else:
#         print(f"player p1 won with card #{card_name(clr,nm)} over #{card_name(y[0][0],y[0][1])}")
#         y.remove(y[0])
#         x.remove((clr,nm))
#         a_win += 1
#         return 1

# def play_b():
#     global a_win
#     global b_win
#     print("p2 is choosing...")
#     a,b = random.choice(y)
#     print(f"#{card_name(a,b)}")

#     while True:
#         print("p1 Choossing card...")
#         print(x)
#         u = input("Card----")
#         if u == 'q':
#             print("Player p1 exit the game...")
#             exit()

#         clr = u[0].capitalize()
#         try:
#             nm = int(u[1:])
#         except:
#             print("Input Error")
#             continue
#         if (clr,nm) not in x:
#             print("Input does not match with cards")
#         else:
#             break

   
#     # p_card.sort(key=lambda x : x[1]) 
#     # poss.sort(key=lambda x : x[1]) 
#     # kill.sort(key=lambda x : x[1]) 
    
#     if a == clr and b < nm:
#         print(f"player p1 won with card #{card_name(clr,nm)} over #{card_name(a,b)}")
#         x.remove((clr,nm))
#         y.remove((a,b))
#         a_win += 1
#         return 0
#     if a == clr and b > nm:
#         print(f"player p2 won with #{card_name(a,b)} over #{card_name(clr,nm)}")
#         x.remove((clr,nm))
#         y.remove((a,b))
#         b_win += 1
#         return 1
    
#     elif clr == 'K':
#         print(f"player p1 won with card #{card_name(clr,nm)} over #{card_name(a,b)}")
#         x.remove((clr,nm))
#         y.remove((a,b))
#         a_win += 1
#         return 0
#     else:
#         print(f"player p2 won with card #{card_name(a,b)} over #{card_name(clr,nm)}")
#         x.remove((clr,nm))
#         y.remove((a,b))
#         b_win += 1
#         return 1

# def play(x, y):
#     print("Playing cards....\nHere card reference--\n       K--King or Spades\n     H--Hearts\n     S--Sparrow or Clubs\n       D--Dimonds\n        11--Joker\n     12--Queen\n     13--King\n      14--Ace")
#     print("Anytime in the game print 'q' to exit the game.")
#     print(y)
#     while x and y:
#         if play_a():
#             continue
#         while  play_b():
#            continue
            
            
#     print("Game is over.")
#     if a_win > b_win:
#         print(f"Player A won with {a_win} win over {b_win}.")
#     if b_win > a_win:
#         print(f"Player B won with {b_win} win over {a_win}.")
#     if a_win == b_win:
#         print(f"Match is Tie with {b_win} win at both side.")               

# play(x,y)




# from random import shuffle



# class Cards:
# 	global suites, values
# 	suites = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
# 	values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']

# 	def __init__(self):
# 		pass


# class Deck(Cards):
# 	def __init__(self):
# 		Cards.__init__(self)
# 		self.mycardset = []
# 		for n in suites:
# 			for c in values:
# 				self.mycardset.append((c)+" "+"of"+" "+n)

	
# 	def popCard(self):
# 		if len(self.mycardset) == 0:
# 			return "NO CARDS CAN BE POPPED FURTHER"
# 		else:
# 			cardpopped = self.mycardset.pop()
# 			print("Card removed is", cardpopped)



# class ShuffleCards(Deck):

# 	def __init__(self):
# 		Deck.__init__(self)

# 	def shuffle(self):
# 		if len(self.mycardset) < 52:
# 			print("cannot shuffle the cards")
# 		else:
# 			shuffle(self.mycardset)
# 			return self.mycardset

	
# 	def popCard(self):
# 		if len(self.mycardset) == 0:
# 			return "NO CARDS CAN BE POPPED FURTHER"
# 		else:
# 			cardpopped = self.mycardset.pop()
# 			return (cardpopped)
# class DisterbuteCards(ShuffleCards):
#     def __init__(self,players):
#         ShuffleCards.__init__(self)
#         self.players = players

#     def disterbute_cards(self):
#         card_index = 0
#         shuffle(self.mycardset)
#         for i in range (13):
#             for player in self.players:
#                 player.append(self.mycardset[card_index])
#                 card_index += 1

#         return self.players


# objCards = Cards()
# objDeck = Deck()


# deck_card = objDeck.mycardset
# print('\n Deck Cards: \n', deck_card)
# print("\n \n ")



# objShuffleCards = ShuffleCards()


# shuffle_cards = objShuffleCards.shuffle()
# print('\n Shuffle Cards: \n', shuffle_cards)
# print("\n\n")
# player1=[]
# player2=[]
# player3=[]
# player4=[]
# players=[]
# p = int(input("How many player are you there(Max players = 4):"))
# for i in range(p):
#     if i<0 or i > 3:
#         print("Player must be from 1-4")
#         break
#     else:
#         if i == 0:
#             players.append(player1)
#         elif i == 1:
#             players.append(player2)
#         elif i == 2:
#             players.append(player3)
#         else:
#             players.append(player4)
    
# print(players)

# game = DisterbuteCards(players)
# player_cards = game.disterbute_cards()
# for i in range(len(players)):
#     print(f"Card of player {i+1} are:\n {player_cards[i]}\n")

# for a in player_cards[0]:
#     for b in player_cards[1]:
#         if a == b:
#             print("yes")
# print("No")

# Remove some cards
# print('\n Removing a card from the deck:', objShuffleCards.popCard())
# print('\n Removing another card from the deck:', objShuffleCards.popCard())



# -----Studen Detail

class Student:
    def __init__(self):
        print("\b\b\b\bWelcome to Student Details....")
        print("Enter operation Number:")
        print("1.For Enter Student's Details")
        print("2.For Show Student's Details")
        print("3.For Delete Student's Details")
        print("4.For Update the Student's Details")
        print("5.For Exit the Student Details")
        
        self.students = []
    def load_details(self):
        with open("student_details.txt",'r') as file:
            self.students = [line.split(",") for line in file.readlines() if line.strip()]
        
        return self.students
        
    

    def enter_student_details(self):
        self.student = []
        id = input("Enter Student's id:")
        if id == "back":
            return
        name = input("Enter Student's Name:")
        if name == "back":
            return
        email = input("Enter Student's email:")
        if email == "back":
            return
        mobile = input("Enter Student's mobile:")
        if mobile == "back":
            return
        self.student.append(id)
        self.student.append(name)
        self.student.append(email)
        self.student.append(mobile)
        self.student.append("\n")
        self.students.append(self.student)
        print("Student details added to section")

    def save_details(self):
        with open("student_details.txt", 'w') as sd:
            for a in self.students:
                for b in a:
                    if b == "\n":
                        sd.write(f"{b}")
                    else:
                        sd.write(f"{b},")

        
    def show_student_details(self):
        print("-----------------------Total Student here are")

        print(f"{'Id':<5}{'Name':<10}{'Email':<20}{'Mobile':<20}")
        print("-"*50)
        if not self.students:
            print("NO student detail available.")
        else:
            for aspirant in self.students:
                print(f"{aspirant[0]:<5} {aspirant[1]:<10} {aspirant[2]:<20} {aspirant[3]:20}")
                
    def delete_student_details(self):
        while True:
            x  = input("Enter student's id or student's name:")
            if x == "back":
                return
            i = 0
            for a in self.students:
                for b in a:
                    if x == b or x == b:
                        self.students.remove(a)
                        print(f"Student with Name or Id {x} removed from Student's Details")
                        i = 1
            if i == 0:
                print("No Student exist with this information")
            else:
                break
    
    def update_student_details(self):
        x = input("Enter student's id or student's name:")
        if x == "back":
            return
        v1 = 0
        for a in self.students:
            for b in a:
                if x == b or x == b:
                    v1 = 1
                    name = input("Enter name to update:")
                    if name:
                        a[1] = name
                    email = input("Enter Email to update:")
                    if email:
                        a[2] = email
                    mobile = input("Enter mobile to update")
                    if mobile:
                        a[3] = mobile
        if v1 == 0:
            print("No Student exist with this information")

    def run(self):
        self.load_details()
        while True: 
            o = int(input("Enter your choice: "))
            if o == 1:
                self.enter_student_details()
                self.save_details()
            elif o == 2:
                self.show_student_details()
            elif o == 3:
                self.delete_student_details()
                self.save_details()
            elif o == 4:
                self.update_student_details()
                self.save_details()
            elif o == 5:
                print("Exit the Student Details")
                break
            else:
                print("Invalid Input")
      
school_student = Student()
school_student.run()