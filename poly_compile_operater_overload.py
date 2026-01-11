# complile time polymorphism
# operator overloading
# sum __add__
# subttact __ sub__ similarly
class cl:
	def __init__(self,a):
		self.a=a
	def __add__(self, other):
		return self.a+other.a
obj=cl(6)
obj2=cl(8)
print(obj+obj2)