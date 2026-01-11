# program for multilevel inheritance
class grandparent:
	def grandparent_show(self):
		print("this is grand parent class")
class parent(grandparent):
			def parent_show(self):
				print("this is parent class")
class child(parent):
		def child_show(self):
			print("this is child class")
obj=child()
obj.grandparent_show()
obj.parent_show()
obj.child_show()