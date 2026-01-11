# program for hierarchical inheritance
class parent:
	def parent_show(self):
		print("this is parent class")
class child1(parent):
					def child1_show(self):
						print("this is child 1 class")
class child2(parent):
			def child2_show(self):
				print("this is child 2 class")
obj=child1()
obj2=child2()
obj.parent_show()
obj.child1_show()
obj2.parent_show()
obj2.child2_show()