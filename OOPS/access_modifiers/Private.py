#Example for private access modifier

class Myclass:
    def __init__(self,name,age,place,mobile):
        self.__name=name
        self.__age=age
        self.__place=place
        self.__mobile=mobile
    def __display_data(self):
        print("Name       :",self.__name)
        print("age         :",self.__age)
        print("place       :",self.__place)
        print("Mobile no.  :",self.__mobile)
    def access_private_function(self):
        # here another function created because cant directly access to object becuse it is private
        self.__display_data()
obj=Myclass("akhil",23,"kochi",858484499)
obj.access_private_function()