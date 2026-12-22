def main():
    def peek():
        k= i+1
        print(k)
        if k == len(wrd):
            return ''
        else:
            return wrd[k]
    def prnt():
        print(wrd[i])

    wrd = input("Give me a word beginning with 'in': ")
    i = 0
    c = wrd[0]
    if c == 'i':
        if peek() == 'n':
            prnt()
            i+=1
            c = wrd[i]
            if peek() == '':
                prnt()
                print("Congratulations! you guessed  'in' ")
            else:
                while i< len(wrd):
                    prnt()
                    i+=1
                print("You failed to give me the right word, but you did follow the instructions!")
        else:
            print(f"What did you give me? {wrd} You fool! i said starting with 'in'")
    else:
        print(f"You gave me {wrd} . Does this start with an 'in'?")





if __name__ == '__main__':
    main()
    
