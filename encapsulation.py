# program for encapsulation
# getter( read data) and setter(set data)
# class ke andar variable method private tareeke se store karna jo direct access na ho sake
## double underscore --> private 
class cl:
	def setdata(self,name,age):
		self.__name=name
		self.__age=age
	def getdata(self):
		print(self.__name)
		print(self.__age)
obj=cl()
obj.setdata("Yadav",20)
obj.getdata()		