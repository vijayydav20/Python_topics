# program for constructor
# constructor name fix in python
class math:
	def __init__(self,a,b):
		self.a=a
		self.b=b
	def add(self):
		c=self.a+self.b
		print("sum:",c)
	def mul(self):
		d=self.a*self.b
		print("multiply:",d)
obj=math(6,2)
obj.add()
obj.mul()
	