class Scanner:
    def __init__(self, lst):
        self.lst = lst
    def getItms(self):
        for i in self.lst:
            print(i)
    def addItms(self, itm):
        self.lst.append(itm)
    
    def myFunct(self):
        lst.append("Have a nice day")

itm1 = "my item"
itm2 = "my other item"
lst = []
for itm in (itm1, itm2):
    lst.append(itm)
print(f"first list {lst}")
last = [] 
scn = Scanner(last)

scn.myFunct()
scn.getItms()
print(lst)



