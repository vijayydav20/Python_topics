# program for multiple inheritance
class parent:
	def parent_show(self):
		print("this is parent class")
class parent2:
				def parent2_show(self):
					print("this is parent2 class")
class child(parent,parent2):
		def child_show(self):
			print("this is child class")
obj=child()
obj.parent_show()
obj.parent2_show()
obj.child_show()