grammar tlang;
start : top_instruction_list EOF
      ;
top_instruction_list : struct_list class_list function_list instruction_list
                     ;
// Struct
struct_list : (structDefinition)* ;
structDefinition : 'struct' NAME '[' fieldList? ']' ;
fieldList : NAME (',' NAME)* ;

// Class
class_list : (classDefinition)* ;
classDefinition : 'class' NAME ('extends' NAME)? '[' (fieldDeclaration | methodDefinition)* ']' ;
fieldDeclaration : accessModifier? NAME ;
accessModifier : 'public' | 'private' ;
methodDefinition : accessModifier? 'method' NAME '(' paramList? ')' '[' strict_ilist ']' ;

// Function
function_list : (functionDefinition)* ;
functionDefinition : 'function' NAME '(' paramList? ')' '[' strict_ilist ']' ;
paramList : VAR (',' VAR)* ;

// Main
instruction_list : (instruction)*
		 ;
// Function or Method body
strict_ilist : (instruction)+
             ;
// statement
instruction : assignment
	    | conditional
	    | loop
	    | moveCommand
	    | penCommand
	    | gotoCommand
	    | pauseCommand
	    | functionCall
	    | methodCall
	    | returnStatement
	    ;
functionCall : NAME '(' argList? ')' ;
methodCall : objAccess '.' NAME '(' argList? ')' ;
argList : expression (',' expression)* ;
returnStatement : 'return' expression? ;
conditional : ifConditional | ifElseConditional ;
ifConditional : 'if' condition '[' strict_ilist ']' ;
ifElseConditional : 'if' condition '[' strict_ilist ']' 'else' '[' strict_ilist ']' ;
loop : 'repeat' value '[' strict_ilist ']' ;
gotoCommand : 'goto' '(' expression ',' expression ')';
assignment : VAR '=' expression
           | objAccess '.' NAME '=' expression
	   ;
moveCommand : moveOp expression ;
moveOp : 'forward' | 'backward' | 'left' | 'right' ;
penCommand : 'penup' | 'pendown' ;
pauseCommand : 'pause' ;
// expression
expression : methodCall                           #methodCallExpr
           | objAccess                            #atomExpr
           | unaryArithOp expression              #unaryExpr
           | expression multiplicative expression #mulExpr
           | expression additive expression       #addExpr
           | '(' expression ')'                   #parenExpr
           | NUM                                  #number
           ;
// Object access and method call handling
objAccess : objTerm ('.' NAME ('(' argList? ')')?)* ;
objTerm     : VAR                                   #varTerm
            | functionCall                          #funcCallTerm
            | 'this'                                #thisTerm
            | 'super'                               #superTerm
            | 'new' NAME '(' argList? ')'           #instantiationTerm
            ;
multiplicative : MUL | DIV;
additive : PLUS | MINUS;
unaryArithOp : MINUS ;
PLUS     : '+' ;
MINUS    : '-' ;
MUL  	 : '*' ;
DIV      : '/' ;
condition : NOT condition
          | expression binCondOp expression
	  | condition logicOp condition
	  | PENCOND
	  | '(' condition ')'
	  ;
binCondOp :  EQ | NEQ | LT | GT | LTE | GTE
	 ;
logicOp : AND | OR ;
PENCOND : 'pendown?';
LT : '<' ;
GT : '>' ;
EQ : '==';
NEQ: '!=';
LTE: '<=';
GTE: '>=';
AND: '&&';
OR : '||';
NOT: '!' ;
value : NUM
      | VAR
      ;
NUM  : [0-9]+ ;
VAR  : ':'[a-zA-Z_][a-zA-Z0-9]* ;
NAME : [a-zA-Z_][a-zA-Z0-9]* ;
Whitespace: [ \t\n\r]+ -> skip;