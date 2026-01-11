# program for hybrid inheritance
# multiple + multilevel
class c1:
	def c1_show(self):
		print("this ia c1 class")
class c2(c1):
	def c2_show(self):
		print("this is c2 class")
class c3:
	def c3_show(self):
		print("this is c3 classs")
class c4(c2,c3):
	def c4_show(self):
		print("this is c4 class")
obj=c4()
obj2=c2()
obj.c2_show()
obj.c3_show()
obj.c4_show()
obj.c1_show()

	