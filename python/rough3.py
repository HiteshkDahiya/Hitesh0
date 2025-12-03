#Question 1 -- use lambda function 
# def func(n):
#     y = lambda x: x * n
#     return y
#
# a = func(10)
# print(a(10))

# Question 2 ----create Iterator with stopIteration 

# class Func():
#     def __iter__(self):
#         self.iter = 1
#         return self
#     def __next__(self):
#         if self.iter <= 20:
#             x = self.iter
#             self.iter += 1
#             return x
#         else:
#             raise StopIteration
    

# f1 = Func()
# myiter = iter(f1)
# for x in myiter:
#     print(x)

#Question 3----Use Class Polymorphism

# class Dog:
#     def speak(self):
#         print("Bhow Bhow")

# class Cat:
#     def speak(self):
#         print("meow meow")  

# class Horse:
#     def speak(self):
#         print("heeee hiiiiii")  

        

# p1 = Dog()
# p2 = Cat()
# p3 = Horse()
        
# for x in (p1,p2,p3):
#     x.speak()




