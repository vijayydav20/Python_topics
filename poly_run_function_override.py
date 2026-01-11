# run time polymorphism
# function overriding
# using super() function
class c1:
	def fun(self):
		print("this is c1 class")
class c2(c1):
	def fun(self):
		print("this is c2 class")
		super().fun()
obj=c2()
obj.fun()