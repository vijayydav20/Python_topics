# compile time polymorphism
# program for function overloading
class cl:
	def fun(self,*args):
		sum=0
		for i in args:
			sum=sum+i
		return sum
obj=cl()
print(obj.fun(3,4))
print(obj.fun(7,8,9))
