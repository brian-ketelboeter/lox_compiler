class Sqr_lst:
    def __init__(self,n,lst):
        self.lst =lst
        self.n = n
        try:
            i = 1
            while i<=n:
                self.lst.append(i**2)
                i+=1
        except Exception as e:
            print(f"error {e} occurred!")
            self.lst.append(e)


if __name__ == "__main__":
    while True:
        try:
            n = int(input("Please enter a positive integer "))
        except ValueError or TypeError:
            print("You can at least give me an integer!!!")
        if n> 0:
            lst = []
            sqrLst = Sqr_lst(n,lst)
            print(lst)
            break
        else:
            print("I say POSITIVE!!!")




    
