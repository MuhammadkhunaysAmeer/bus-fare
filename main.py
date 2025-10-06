class busfare:
    def __init__(self,fare,repaircost,totalfare):
         self.fare = fare
         self.repaircost = repaircost
         self.totalfare = totalfare
    def display(self):
         print("bus fare is:",self.fare)
         print("repair cost ",self.repaircost)
         print("total fare is :",self.totalfare)
obj = busfare(50,20,70)
obj.display()
