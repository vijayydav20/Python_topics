# program for abstraction
from abc import ABC, abstractmethod
class abs(ABC):
	@abstractmethod
	def add(self):
		pass
class add(abs):
	def add(self,a,b):
		print(a+b)
obj=add()
obj.add(5,7)
		
