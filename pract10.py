#version of lox scanner without inner while loop

import sys
from enum import Enum, auto

#######################################  Tokens  ####################################################################
class AutoName(Enum):
    @staticmethod
    def _generate_next_value_(name,start,count, last_values):
        return name

class TokenType(AutoName):
    # Single-character tokens.
    LEFT_PAREN = auto() 
    RIGHT_PAREN= auto() 
    LEFT_BRACE= auto()
    RIGHT_BRACE= auto()
    COMMA= auto()
    DOT= auto() 
    MINUS= auto()
    PLUS= auto()
    SEMICOLON= auto() 
    SLASH= auto()
    STAR= auto()

    # One or two character tokens.
    BANG= auto() 
    BANG_EQUAL= auto()
    EQUAL= auto() 
    EQUAL_EQUAL= auto()
    GREATER= auto() 
    GREATER_EQUAL= auto()
    LESS= auto()
    LESS_EQUAL= auto()

    # Literals.
    IDENTIFIER= auto()
    STRING= auto() 
    NUMBER= auto()

    # Keywords.
    AND= auto()         #check
    CLASS= auto()       #check
    ELSE= auto()
    FALSE= auto() 
    FUN= auto()
    FOR= auto()
    IF= auto()      #check
    NIL= auto()
    OR= auto()
    PRINT= auto()
    RETURN= auto()
    SUPER= auto()
    THIS= auto()
    TRUE= auto()
    VAR= auto()
    WHILE= auto()
    
    keywords = {
        "and":    "AND",
        "class":  "CLASS",
        "else":   "ELSE",
        "false":  "FALSE",
        "for":    "FOR",
        "fun":    "FUN",
        "if":     "IF",
        "nil":    "NIL",
        "or":     "OR",
        "print":  "PRINT",
        "return": "RETURN",
        "super":  "SUPER",
        "this":   "THIS",
        "true":   "TRUE",
        "var":    "VAR",
        "while":  "WHILE",
    }   
    
class Token:
  
    def __init__(self, lexeme, type, line, literal=None):
       """
       Generates the tokens for each lexeme in the code. 
       """
       self.lexeme = lexeme
       self.type = type
       self.literal = literal
       self.line = line
       self.token = (self.lexeme,self.type,self.literal.self.line)

    def __str__(self): 
       return f"{self.type} + " " + {self.lexeme} + " " + {self.literal}+" "+{self.line}"

    def getToken(self):
       return self.token

#########################################################################################################################
 
###############################################     ERROR HANDLING     ##########################################################
class Error:
    def __init__(self,line,type = None):
        self.line = line
        self.type = type
        self.error = (self.line,self.type)


    def error(self):
        return self.error


    def report(self,message):
        print(f"line [ + {self.line} +] Error:  + {message}")
        #self.hadError = True

###########################################################################################################################

#####################################################   Scanner    #########################################################
class Scanner:

    def __init__(self,source,tokens_list): 
        self.source = source #a string object
        self.tokens = tokens_list #the list of tokens
        self.current = 0 
        self.line = 1
        self.errors = []
        self.Error= False

    def currentChar(self):
        val = self.current
        print(val)
        s = "My string"
        print(s[val])
        m = self.source
        print(m[val])
        return self.source[val]
    def advance(self):
        self.current += 1
    def addError(self,error):
        self.errors.append(error)
        self.Error = True
    def getErrors(self):
        return self.errors

        

    def scanToken(self):
        
        def addToken(type,literal=None):
            """
            Generate the Token object and appends the tokens list
                lex-lexeme *smallest chunk of code that has meaning in language
                literal-literal
                line-line
            """
            token =Token(type,self.line,literal)
            self.tokens.append(token.getToken())
            return 
    ######## Counters that are supposed to handle location ############# 
        start = 0 #position in line where a token starts
    ######## Need to fix these counters #################################
        
        while (self.isAtEnd()): #self.current file loop, loop through source to list tokens
            #Need a second loop for line
            #lne = self.source.readline() # **
            #strt = self.source[start]  #**
            
            #while True:
            #print("Inside while statement")

            c = self.currentChar()
            print(c)  
            if c == '\n':
                self.line+=1
                break

    ######### matching current position c with tokens #####################
            match c:
            #### Single character tokens ########################
                case '(': 
                    type = TokenType.LEFT_PAREN
                    addToken(type)
                    self.advance()
                    
                case ')':
                    type = TokenType.RIGHT_PAREN
                    addToken(type)
                    self.advance()
                    
                case '{': 
                    type = TokenType.LEFT_BRACE
                    addToken(type)
                    self.advance()
                    
                case '}':
                    type = TokenType.RIGHT_BRACE
                    addToken(type)
                    self.advance()
                
                case ',': 
                    type = TokenType.COMMA
                    addToken(type)
                    self.advance() 
                    
                case '.':
                    type = TokenType.DOT 
                    addToken(type)
                    self.advance()
                    
                case '-':
                    type = TokenType.MINUS 
                    addToken(type)
                    self.advance()
                    
                case '+':
                    type = TokenType.PLUS
                    addToken(type)
                    self.advance()
                    
                case ';': 
                    type = TokenType.SEMICOLON
                    addToken(type)
                    self.advance()
                    
                case '*':
                    type = TokenType.STAR
                    addToken(type)
                    self.advance()
    #two character tokens
                case '=':
                    if self.match("="):
                        type = TokenType.EQUAL_EQUAL
                        addToken(type)
                    else:
                        type = TokenType.EQUAL
                        addToken(type)
                    self.advance()

                case "!":
                    if self.match("="):
                        type = TokenType.BANG_EQUAL
                    else:
                        type = TokenType.BANG
                    addToken(type)

                    self.advance()

                case ">":
                    if self.match("="):
                        type = TokenType.GREATER_EQUAL
                    else:
                        type = TokenType.GREATER
                    addToken(type)
                    self.advance()

                case "<":
                    if self.match("="):
                        type = TokenType.LESS_EQUAL
                    else:
                        type = TokenType.LESS
                    addToken(type)
                    self.advance()
#Single line comment in lox
                case "/":
                    if self.match('/'):
                        while (self.peek()!='\n' and not (self.isAtEnd())):
                            self.advance()
                        if self.peek() == '\n':
                            self.advance()
                        else:
                            break 
                    else:
                        type = TokenType.SLASH
                        addToken(type)
                        self.advance()
                case ' '| '\t'| '\r':
                    self.advance()

                case '\n':
                    self.line+=1
            
                case "A" | "a":
                    start = self.current
                    if self.peek() == 'N' or self.peek() == 'n':
                        self.advance()
                        if self.peek() == 'D' or self.peek() == 'd':
                            self.advance()
                            if self.peek() == ' ':
                                type = TokenType("AND")
                                addToken(type)
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        self.Error = True
                        while self.peek() != ' ' or not self.isAtEnd():
                            self.advance()
                case 'C' | 'c':
                    start = self.current
                    if self.peek() == 'L' or self.peek() == 'l':
                        self.advance()
                        if self.peek() == 'A' or self.peek() == 'a':
                            self.advance()
                            if self.peek() == 'S' or self.peek() == 's':
                                self.advance()
                                if self.peek() == 'S' or self.peek() == 's':
                                    self.advance()
                                    if self.peek() == '':
                                        type = TokenType.CLASS
                                        addToken(type)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != '' or not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'E' | 'e':
                    start = self.current
                    if self.peek() == 'L' or self.peek() == 'l':
                        self.advance()
                        if self.peek() == 'S' or self.peek() == 's':
                            self.advance()
                            if self.peek() == 'E' or self.peek() == 'e':
                                self.advance()
                                if self.peek() == '':
                                    type = TokenType.ELSE
                                    addToken(type)
                                    self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'F' | 'f': 
                    start = self.current
                    if self.peek() == 'A' or self.peek() == 'a': #FALSE
                        self.advance()
                        if self.peek() == 'L' or self.peek()== 'l':
                            self.advance()
                            if self.peek() == 'S' or self.peek() == 's':
                                self.advance()
                                if self.peek() == 'E' or self.peek() == 'e':
                                    self.advance()
                                    if self.peek() == '':
                                        type = TokenType.FALSE
                                        addToken(type)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != '' or not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    elif self.peek() == 'U' or self.peek() == 'u': #FUN
                        self.advance()
                        if self.peek() == 'N' or self.peek() == 'n':
                            self.advance()
                            if self.peek() =='':
                                type= TokenType.FUN
                                addToken(type)
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()

                    elif self.peek() == 'O' or self.peek() == 'o': #FOR
                        self.advance()
                        if self.peek() == 'R' or self.peek() == 'r':
                            self.advance()
                            if self.peek() == '':
                                type = TokenType.FOR
                                addToken(type)
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()

                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'I' | 'i': #IF
                    start = self.current
                    if self.peek() == 'F' or self.peek() =='f':
                        self.advance()
                        if self.peek() == ' ':
                            type = TokenType.IF
                            addToken(type)
                            self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'N'| 'n': #NIL
                    start = self.current
                    if self.peek() == 'I' or self.peek() == 'i':
                        self.advnace()
                        if self.peek() == 'L' or self.peek() == 'l':
                            self.advance()
                            if self.peek() =='':
                                type = TokenType.NIL
                                addToken(type)
                                self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()
                case 'O' | 'o': #OR
                    self.advance()
                    if self.peek() == 'R' or self.peek() == 'r':
                        self.advance()
                        if self.peek() == '':
                            type = TokenType.OR
                            addToken(type)
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'P' | 'p': #PRINT
                    self.advance()
                    if self.peek() == 'R' or self.peek() == 'r':
                        self.advance()
                        if self.peek() == 'I' or self.peek() == 'i':
                            self.advnace()
                            if self.peek() == 'N' or self.peek() == 'n':
                                self.advance()
                                if self.peek() == 'T' or self.peek() == 't':
                                    self.advnace()
                                    if self.peek() == '':
                                        type = TokenType.PRINT
                                        addToken(type)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != '' or not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'R' |'r': #RETURN
                    self.advance()
                    if self.peek() == 'E' or self.peek() == 'e':
                        self.advnace()
                        if self.peek() == 'T' or self.peek() == 't':
                            self.advance()
                            if self.peek() == 'U' or self.peek() == 'u':
                                self.advance()
                                if self.peek() == 'R' or self.peek() == 'r':
                                    self.advance()
                                    if self.peek() == 'N' or self.peek() == 'n':
                                        self.advance()
                                        if self.peek() == '':
                                            type = TokenType.RETURN
                                            addToken(type)
                                            self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != '' or not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != '' or not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'S' | 's': #SUPER
                    self.advance()
                    if self.peek() == 'U' or self.peek()== 'u':
                        self.advnace()
                        if self.peek() == 'P' or self.peek() == 'p':
                            self.advnace()
                            if self.peek() == 'U' or self.peek() == 'u':
                                self.advnace()
                                if self.peek() == 'R' or self.peek() == 'r':
                                    self.advance()
                                    if self.peek() == "":
                                        type = TokenType.SUPER
                                        addToken(type)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != '' or not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()

                case 'T'|'t': #THIS, TRUE
                    self.advnace()
                    if self.peek() == 'H' or self.peek() == 'h': #THIS
                        self.advance()
                        if self.peek() == 'I' or self.peek() == 'i':
                            self.advnace()
                            if self.peek() == 'S' or self.peek() == 's':
                                self.advance()
                                if self.peek() == '':
                                    type = TokenType.THIS
                                    addToken(type)
                                    self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    elif self.peek() == 'R' or self.peek() == 'r':
                        self.advance()
                        if self.peek() == 'U' or self.peek() == 'u':
                            self.advance()
                            if self.peek() == 'E' or self.peek() == 'e':
                                self.advance()
                                if self.peek() == '':
                                    type = TokenType.TRUE
                                    addToken(type)
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance() 
                case 'V' | 'v': #VAR
                    self.advance()
                    if self.peek() == 'A' or self.peek() == 'a':
                        self.advance()
                        if self.peek() == 'R' or self.peek() == 'r':
                            self.advance()
                            if self.peek() == '':
                                type = TokenType.VAR
                                addToken(type)
                                self.advamce()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()
                case 'W' | 'w':
                    print( "Give me a W")
                    #self.advance()
                    print(self.peek())
                    if self.peek() == 'H' or self.peek() == 'h':
                        self.advance()
                        print(self.peek()) 
                        if self.peek() == 'I' or self.peek() == 'i':
                            self.advance()
                            
                            if self.peek() == 'L' or self.peek() == 'l':
                                self.advance()
                                if self.peek() == 'E' or self.peek() == 'e':
                                    self.advance()
                                    if self.peek() == '':
                                        type = TokenType.WHILE
                                        addToken(type)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != '' or not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != '' or not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != '' or not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != '' or not (self.isAtEnd()):
                                self.advance()
                    else:
                        stmnt = "Unknown Command"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        self.Error = True
                        while self.peek() != '' or not (self.isAtEnd()):
                            self.advance()
                

                case _:
                    stmnt = "unknown character"
                    err = Error(self.line,stmnt)
                    err.report(stmnt)
                    self.addError(err.error())
                    self.Error = True
                    self.advance()

            self.tokens.append(Token('EOF',"",None,self.line))


    def match(self, express):
        if self.isAtEnd() == True:
            return False
        elif self.peek() != express:
            return False
        else:
            self.advance()
            return True

    def peek(self):
        if self.isAtEnd():
            return '\0'
        return self.source[self.current +1]
    def isAtEnd(self):
        print("Inside AtEnd!") 
        #Check for end of file. Kick out of while loop.
        val = self.current
        length = len(self.source)-1
        print(val,length)
        return (val >= length)



"""
def run(f):
        self.hadError = False #does the program have an error?
        scan  = Scanner(bytes)
        tokens = scan.scanToken()
        for token in tokens:
            print(token)
"""
                                                        #would this make more sense as a class?
def runFile(f):
                                              #what should the class be?
    with open(f, "r") as file:          #,encoding='utf-8' class run with modules runFile and runPrompt?
            file = file.read()
            print(file)
            ba = bytearray(file,"utf-8")#why do I want a bytearray here?
            print("Okay I am here")
            str = ba.decode("utf-8")
            tkns = []
            print("Hello there!")
            scan  = Scanner(str,tkns)#creates Scanner object on the string str and the empty list tkns
            scan.scanToken()#activates the scanToken method on the scan object. Fills the list tkns containing all the tokens in the file.
            for token in tkns:
                print(token) #prints each token
            if scan.Error:
                for e in scan.getErrors():
                    print(e)
            else:
                print("No errors to report")    

def runPrompt():
    openStmnt="""
    Welcome to plox interpreter 
    for the lox language
    """
    print(openStmnt)
    while True:
        lne = input(">> ")
        if not lne:
            sys.exit(1)
        else:
            runFile(lne)

def intrptr():
    if len(sys.argv)> 2:
        print("Unable to process")
        sys.exit(1)
    
    elif len(sys.argv)==2:
        #print("hello!")
        try:
            runFile(sys.argv[1])
        except Exception as e:
            print(f"An error has occurred {e}")
            sys.exit(1)
    else:
        runPrompt()

if __name__ == "__main__":
    intrptr()