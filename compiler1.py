import sys

toke_type = [
    #symbol type
    "LEFT_PAREN", "RIGHT_PAREN", "ASTERIK", "PLUS","MINUS",
    "FORWARD_SLASH", "BACK_SLASH", "CARROT", "AMPRERSAND",
    "SEMI_COLON",

    #one or two character type
    "EQUAL", "NOT_EQUAL", 
    "LESS_THAN", "LESS_THAN_OR_EQUAL",
    "GREATER_THAN","GREATER_THAN_OR_EQUAL",


    #literals
    "STRING","NUMBER","ASSIGNMENT",

    #keywords
    "REM", "IF","THEN", "ELSE", "END_IF",
    #comparison keywords
    "AND","OR","NOT",
    "GO_TO",
    "FOR","TO","STEP","NEXT",
]

class Token:
    def __init__(self,token,)


def openFile():
    if len(sys.argv)< 2:
        print("No file!")
        sys.exit(1)
        
    else:
        f = sys.argv[1]
        rnFile(f)

def rnFile(f):
    try:
       with open(f, "r",encoding='utf-8') as file:
            for line in file:
                print(line)
    except Exception as e:
        print(f"An error has occurred {e}")
    return 

if __name__ == "__main__":
    openFile()