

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
    EOF = auto()
    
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
  
    def __init__(self,type, line, lexeme=None,literal=None):
       """
       Generates the tokens for each lexeme in the code. 
       """
       self.lexeme = lexeme
       self.type = type
       self.literal = literal
       self.line = line
       self.token = (self.type,self.line,self.lexeme,self.literal)

    def __str__(self): 
       return f"{self.type}  {self.line}  {self.lexeme}  {self.literal} "

    def getToken(self):
       #print("inside getToken")
       return self.token

#########################################################################################################################
 
###############################################     ERROR HANDLING     ##########################################################
class Error:
    def __init__(self,line,type = None):
        self.line = line
        self.type = type
        self.error = (self.line,self.type)


    def getError(self):
        print("Inside error function")
        return self.error


    def report(self,message):
        print(f"line [{self.line}] Error: {message}")
        #print("Inside report funciton")
        #self.hadError = True
    
    def __repr__(self):
        return f"Error  line: {self.line}, type:{self.type}"

    def __str__(self):
        return f"Error  line: {self.line}, type: {self.type}"

###########################################################################################################################

#####################################################   Scanner    #########################################################
class Scanner:

    def __init__(self,source): 
        self.source = source #a string object
        self.tokens = [] #the list of tokens
        self.current = 0
        self.start = 0 
        self.line = 1
        self.errors = []
        self.Error= False

    def getStart(self):
        return self.start

    def getCurrent(self):
        return self.current

    def string(self):
        #i=0
        while (self.peek() != '"') and (not self.isAtEnd()):
            #print(f"i {i}")
            #i+=1
            self.advance()
        
        if self.isAtEnd():
            stmnt = "Unterminated String"
            err = Error(self.line,stmnt)
            err.report(stmnt)
            self.addError(err)
            self.Error = True
            return
        #print("within string method")

        self.advance()
        s,c = self.getStart()+1,self.getCurrent()
        val =  self.source[s: c]
        #print(f"start {s}, current {c}")
        #print(val)
        self.addToken("STRING",literal=val)
        self.advance()
        return
        


    def currentChar(self):
        val = self.current
        #m = self.source
        return self.source[val]
    
    def advance(self):
        self.current += 1

    def setStart(self):
        val = self.current
        self.start  = val

    def addError(self,error):
        self.errors.append(error)
        self.Error = True

    def getErrors(self):
        if self.Error:
            print("You have the followimg errors in your code: ")
            for error in self.errors:
                print(error)
        else:
            print("No errors to report")
        return
    
    def addToken(self,type,lexeme=None,literal=None):
        """
        Generate the Token object and appends the tokens list
            lex-lexeme *smallest chunk of code that has meaning in language
            literal-literal
            line-line
        """
        #print(self.line)
        token =Token(type,self.line,lexeme,literal)
        #print(token)
        self.tokens.append(token.getToken())
        return
    def getTokens(self):
        return self.tokens

        

    def scanToken(self):
        """
        self.current file loop, 
        loop through source to list tokens
        """
        while not (self.isAtEnd()): 
                        
            while True:
                self.setStart()
                c = self.currentChar()
                #print(c)  
                if c == '\n':
                    if self.peek() == '\0':
                        self.advance()
                        break
                    else:
                        self.line+=1
                        self.advance()
                        break

        ######### matching current position c with tokens #####################
                match c:
                #### Single character tokens ########################
                    case '(': 
                        type = TokenType.LEFT_PAREN
                        self.addToken(type.value)
                        self.advance()
                        
                    case ')':
                        type = TokenType.RIGHT_PAREN
                        self.addToken(type.value)
                        self.advance()
                        
                    case '{': 
                        type = TokenType.LEFT_BRACE
                        self.addToken(type.value)
                        self.advance()
                        
                    case '}':
                        type = TokenType.RIGHT_BRACE
                        self.addToken(type.value)
                        self.advance()
                    
                    case ',': 
                        type = TokenType.COMMA
                        self.addToken(type.value)
                        self.advance() 
                        
                    case '.':
                        type = TokenType.DOT 
                        self.addToken(type.value)
                        self.advance()
                        
                    case '-':
                        type = TokenType.MINUS 
                        self.addToken(type.value)
                        self.advance()
                        
                    case '+':
                        type = TokenType.PLUS
                        self.addToken(type.value)
                        self.advance()
                        
                    case ';': 
                        type = TokenType.SEMICOLON
                        self.addToken(type.value)
                        self.advance()
                        
                    case '*':
                        type = TokenType.STAR
                        self.addToken(type.value)
                        self.advance()
        #two character tokens
                    case '=':
                        if self.match("="):
                            type = TokenType.EQUAL_EQUAL
                            self.addToken(type.value)
                        else:
                            type = TokenType.EQUAL
                            self.addToken(type.value)
                        self.advance()

                    case "!":
                        if self.match("="):
                            type = TokenType.BANG_EQUAL
                        else:
                            type = TokenType.BANG
                        self.addToken("!",type.value)

                        self.advance()

                    case ">":
                        if self.match("="):
                            type = TokenType.GREATER_EQUAL
                            self.addToken(type.value)
                        else:
                            type = TokenType.GREATER
                            self.addToken(type.value)
                        self.advance()

                    case "<":
                        if self.match("="):
                            type = TokenType.LESS_EQUAL
                            self.addToken(type.value)
                        else:
                            type = TokenType.LESS
                            self.addToken(type.value)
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
                            self.addToken(type.value)
                            self.advance()
                    case ' '| '\t'| '\r':
                        self.advance()

                    case '\n':
                        self.line+=1

                    case '"':
                        if self.peek() == '\0':
                            break
                        else:
                            self.string()
                            break
                
                    case "A" | "a":
                        if self.peek() == 'N' or self.peek() == 'n':
                            self.advance()
                            if self.peek() == 'D' or self.peek() == 'd':
                                self.advance()
                                if self.peek() == ' ':
                                    type = TokenType("AND")
                                    self.addToken(type.value)
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not self.isAtEnd():
                                self.advance()
                    case 'C' | 'c':
                        if self.peek() == 'L' or self.peek() == 'l':
                            self.advance()
                            if self.peek() == 'A' or self.peek() == 'a':
                                self.advance()
                                if self.peek() == 'S' or self.peek() == 's':
                                    self.advance()
                                    if self.peek() == 'S' or self.peek() == 's':
                                        self.advance()
                                        if self.peek() == ' ':
                                            type = TokenType.CLASS
                                            self.addToken(type.value)
                                            self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != ' ' and not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()

                    case 'E' | 'e':
                        if self.peek() == 'L' or self.peek() == 'l':
                            self.advance()
                            if self.peek() == 'S' or self.peek() == 's':
                                self.advance()
                                if self.peek() == 'E' or self.peek() == 'e':
                                    self.advance()
                                    if self.peek() == ' ':
                                        type = TokenType.ELSE
                                        self.addToken('ELSE',type.value)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()

                    case 'F' | 'f': 
                        if self.peek() == 'A' or self.peek() == 'a': #FALSE
                            self.advance()
                            if self.peek() == 'L' or self.peek()== 'l':
                                self.advance()
                                if self.peek() == 'S' or self.peek() == 's':
                                    self.advance()
                                    if self.peek() == 'E' or self.peek() == 'e':
                                        self.advance()
                                        if self.peek() == ' ':
                                            type = TokenType.FALSE
                                            self.addToken('FALSE',type.value)
                                            self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != ' ' and not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        elif self.peek() == 'U' or self.peek() == 'u': #FUN
                            self.advance()
                            if self.peek() == 'N' or self.peek() == 'n':
                                self.advance()
                                if self.peek() ==' ':
                                    type= TokenType.FUN
                                    self.addToken('FUN',type.value)
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()

                        elif self.peek() == 'O' or self.peek() == 'o': #FOR
                            self.advance()
                            if self.peek() == 'R' or self.peek() == 'r':
                                self.advance()
                                if self.peek() == ' ':
                                    type = TokenType.FOR
                                    self.addToken('FOR',type.value)
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()

                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()

                    case 'I' | 'i': #IF
                        if self.peek() == 'F' or self.peek() =='f':
                            self.advance()
                            if self.peek() == ' ':
                                type = TokenType.IF
                                self.addToken('IF',type.value)
                                self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()

                    case 'N'| 'n': #NIL
                        if self.peek() == 'I' or self.peek() == 'i':
                            self.advnace()
                            if self.peek() == 'L' or self.peek() == 'l':
                                self.advance()
                                if self.peek() ==' ':
                                    type = TokenType.NIL
                                    self.addToken('NIL',type.value)
                                    self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()
                    case 'O' | 'o': #OR
                        self.advance()
                        if self.peek() == 'R' or self.peek() == 'r':
                            self.advance()
                            if self.peek() == ' ':
                                type = TokenType.OR
                                self.addToken(type)
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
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
                                        if self.peek() == ' ':
                                            type = TokenType.PRINT
                                            self.addToken(type)
                                            self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != ' ' and not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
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
                                            if self.peek() == ' ':
                                                type = TokenType.RETURN
                                                self.addToken('RETURN',type.value)
                                                self.advance()
                                            else:
                                                stmnt = "Unknown Command"
                                                err = Error(self.line,stmnt)
                                                err.report(stmnt)
                                                self.Error = True
                                                while self.peek() != ' ' and not (self.isAtEnd()):
                                                    self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != ' ' and not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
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
                                        if self.peek() == " ":
                                            type = TokenType.SUPER
                                            self.addToken(type)
                                            self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != ' ' and not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()

                    case 'T'|'t': #THIS, TRUE
                        self.advnace()
                        if self.peek() == 'H' or self.peek() == 'h': #THIS
                            self.advance()
                            if self.peek() == 'I' or self.peek() == 'i':
                                self.advnace()
                                if self.peek() == 'S' or self.peek() == 's':
                                    self.advance()
                                    if self.peek() == ' ':
                                        type = TokenType.THIS
                                        self.addToken(type)
                                        self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        elif self.peek() == 'R' or self.peek() == 'r':
                            self.advance()
                            if self.peek() == 'U' or self.peek() == 'u':
                                self.advance()
                                if self.peek() == 'E' or self.peek() == 'e':
                                    self.advance()
                                    if self.peek() == ' ':
                                        type = TokenType.TRUE
                                        self.addToken('TRUE',type.value)
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance() 
                    case 'V' | 'v': #VAR
                        self.advance()
                        if self.peek() == 'A' or self.peek() == 'a':
                            self.advance()
                            if self.peek() == 'R' or self.peek() == 'r':
                                self.advance()
                                if self.peek() == ' ':
                                    type = TokenType.VAR
                                    self.addToken('VAR',type.value)
                                    self.advamce()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()
                    case 'W' | 'w':
                        #print( "Give me a W")
                        #self.advance()
                        #print(self.peek())
                        if self.peek() == 'H' or self.peek() == 'h':
                            self.advance()
                            #print(self.peek()) 
                            if self.peek() == 'I' or self.peek() == 'i':
                                self.advance()
                                
                                if self.peek() == 'L' or self.peek() == 'l':
                                    #print(self.peek())
                                    self.advance()
                                    if self.peek() == 'E' or self.peek() == 'e':
                                        #print(self.peek())
                                        self.advance()
                                        if self.peek() == ' ':
                                            type = TokenType.WHILE
                                            #print(type.value)
                                            self.addToken("WHILE",type.value)
                                            self.advance()
                                        else:
                                            stmnt = "Unknown Command"
                                            err = Error(self.line,stmnt)
                                            err.report(stmnt)
                                            self.Error = True
                                            while self.peek() != ' ' and not (self.isAtEnd()):
                                                self.advance()
                                    else:
                                        stmnt = "Unknown Command"
                                        err = Error(self.line,stmnt)
                                        err.report(stmnt)
                                        self.Error = True
                                        while self.peek() != ' ' and not (self.isAtEnd()):
                                            self.advance()
                                else:
                                    stmnt = "Unknown Command"
                                    err = Error(self.line,stmnt)
                                    err.report(stmnt)
                                    self.Error = True
                                    while self.peek() != ' ' and not (self.isAtEnd()):
                                        self.advance()
                            else:
                                stmnt = "Unknown Command"
                                err = Error(self.line,stmnt)
                                err.report(stmnt)
                                self.Error = True
                                while self.peek() != ' ' and not (self.isAtEnd()):
                                    self.advance()
                        else:
                            stmnt = "Unknown Command"
                            err = Error(self.line,stmnt)
                            err.report(stmnt)
                            self.Error = True
                            while self.peek() != ' ' and not (self.isAtEnd()):
                                self.advance()
                    

                    case _:
                        stmnt = "unknown character"
                        err = Error(self.line,stmnt)
                        err.report(stmnt)
                        #print(err.getError())
                        self.addError(err.getError())
                        self.Error = True
                        self.advance()
        type= TokenType.EOF
        #print(type.value)
        self.addToken('EOF',type.value)
        return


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
            return '\0' #Unclear why this is needed or what it is supposed to do.
        return self.source[self.current +1]
    def isAtEnd(self):
        #print("Inside AtEnd!") 
        #Check for end of file. Kick out of while loop.
        val = self.current
        length = len(self.source)-1
        #print(val,length)
        #if (val >= length):
        #    print("completed")
        #    sys.exit()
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
    with open(f, "r",encoding="utf-8") as file:          #,encoding='utf-8' class run with modules runFile and runPrompt?
            file = file.read()
            #if not file.endswith('\n'):
            #    file +='\n'
            print(file)
            #ba = bytearray(file,"utf-8")#why do I want a bytearray here?
            #print("Okay I am here")
            #str = ba.decode("utf-8")
            tkns = []
            print("Hello there!")
            scan  = Scanner(file)#creates Scanner object on the string str and the empty list tkns
            scan.scanToken()#activates the scanToken method on the scan object. Fills the list tkns containing all the tokens in the file.
            print("line 936")
            tkns = scan.getTokens()
            #print(len(tkns))
            for token in tkns:
                print("tokens")
                print(token) #prints each token
            if scan.Error:
                scan.getErrors()
                #    print(e)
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