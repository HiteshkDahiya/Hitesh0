# contact_book = {}
    
# class AddPerson:
#     def __init__(self,i,name,contact_no,email):
#         # self.name = name
#         # self.contact_no = contact_no
#         # self.email = email
#         self.person_name = {}
#         self.person_name.update({"Name" : name, "contact" : contact_no, "Email" : email})
#         contact_book.update({f"person{i}" : self.person_name})
      
 
# p1 = AddPerson(1,"Hitesh",8948748484,"agag@gmail.com")
# p2 = AddPerson(2,"Karan",8474484848,"kde@gmail.com")
# p3 = AddPerson(3,"Ankit",4848494949,"ghdk@gmail.com")
# print(p1.person_name)
# print(contact_book)
# p1.person_name["Name"] = "Sweta"
# print(contact_book)

#--------------------------


class ContactBook:
    def __init__(self):
        self.contact_list = {}

    def add(self,name,contact,email):
        if name in self.contact_list.keys():
            print("contact is already available")
        else:
            self.contact_list.update({name:{"contact" : contact,"Email" : email}})
            print("Contact is added")

    def show_list(self):
        if not self.contact_list:
            print("List is Empty")
        else:
            for x in self.contact_list:
                print(f"---user \n Name-{x} \n Contact-{self.contact_list[x]["contact"]} \n Email-{self.contact_list[x]["Email"]} ")




    def update(self,name,contact=None,email=None):
        if name in self.contact_list.keys():
            if contact:
                self.contact_list[name]["contact"] = contact
                print("Contact is updated")
            if email:
                self.contact_list[name]["Email"] = email
                print("Email is updated")
        else:
            print("Contact is not available")

    def delete_contact(self,name):
        if name not in self.contact_list.keys():
            print("Contact is not available")
        else:
            del self.contact_list[name]
            print("Item is deleted")


cd = ContactBook()
while True:
    print('Choose an option: ')
    print('press 1 for add: ')
    print('press 2 for show: ')
    print('press 3 for update: ')
    print('press 4 for delete: ')
    print('press 5 to exit: ')
    request = int(input("Enter your query: "))
    if request == 1:
        print('You choose to add:')
        name = input('Enter name: ')
        contact = input('Enter contact no.: ')
        email = input('Enter Email: ')
        cd.add(name,contact, email)
    if request == 2:
        print('You choose to show list:')
        cd.show_list()
    if request == 3:
        print('You choose to Update: ')
        name = input("Enter the name of candidate you want to update: ")
        print('Enter details you want to update(write "None" if you dont want to change info):')
        contact = input('Enter contact no.: ')
        email = input('Enter Email: ')
        if email == '':
            email = None
        if contact == '':
            contact = None
        cd.update(name, email=email, contact=contact)
    if request == 4:
        print('you choose to delete: ')
        name = input("Enter the name of candidate you want to delete: ")
        cd.delete_contact(name)
    if request == 5:
        break
# cd.add("hitesh",9484848484,"hitesh@gmail.com")
# cd.add("suresh",9484848484,"hitesh@gmail.com")
# cd.show_list()
# cd.update("hitesh",email="hit@gmail.com")
# cd.show_list()
# cd.delete_contact("hitesh")
# cd.show_list()
# cd.delete_contact("hitesh")
