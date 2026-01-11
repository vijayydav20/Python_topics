# program for single inheritance
class parent:
	def parent_show(self):
		print("this is parent class")
class child(parent):
	def child_show(self):
		print("this is child class")
obj=child()
obj.parent_show()
obj.child_show()