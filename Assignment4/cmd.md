installation :
sudo apt update
sudo apt install flex bison gcc

Run using yacc :
yacc -d calc.y
lex calc.l
gcc lex.yy.c y.tab.c -lm -o calc
./calc



Run using bison :
bison -d calc.y
flex calc.l
gcc lex.yy.c calc.tab.c -lm -o calc
./calc

VERY IMPORTANT Note :
When using Bison, update your calc.l file:
#include "calc.tab.h"

❌ Not:
#include "y.tab.h"



Examples
3 + 2 * 5
2 + 5
a = 9
sqrt(a)

output :
Result = 13.000000
Result = 7.000000
Result = 3.000000



Explanation :
Big Picture First

Your program has 2 parts:

1. LEX → breaks input into tokens
2. YACC → understands grammar + evaluates expression

👉 Flow:

Input → LEX → tokens → YACC → result
✅ PART 1: LEX (calc.l) — Token Generator
🔹 Header Section
%{
#include "y.tab.h"
#include <stdlib.h>
#include <math.h>
%}

👉 Why?

y.tab.h → contains token definitions from YACC
stdlib.h → for atof()
math.h → for functions like sin, sqrt
🔹 Rules Section
✅ Numbers
[0-9]+(\.[0-9]+)?   { yylval.dval = atof(yytext); return NUMBER; }

👉 Meaning:

Matches integers + decimals (10, 3.14)
Converts string → double using atof
Stores value in yylval
Returns token NUMBER
✅ Functions
sin   { return SIN; }
cos   { return COS; }
sqrt  { return SQRT; }
log   { return LOG; }

👉 If input is sin, return token SIN

✅ Variables
[a-z]   { yylval.ival = yytext[0]; return VARIABLE; }

👉 Matches single letters like a, b, c
Stores ASCII value of character

✅ Operators
"+" { return '+'; }
"-" { return '-'; }

👉 Directly return operator symbols

✅ Ignore spaces
[ \t\n] ;
✅ Invalid input
. { printf("Invalid input\n"); }
✅ PART 2: YACC (calc.y) — Parser + Evaluator
🔹 Header Section
%{
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int yylex();
void yyerror(char *s);

double vars[26];
%}

👉 vars[26]:

Stores values of variables a–z
Example: a → index 0, b → 1
🔹 %union (VERY IMPORTANT)
%union {
    double dval;
    int ival;
}

👉 Allows multiple data types:

dval → numbers
ival → variables
🔹 Token Declaration
%token <dval> NUMBER
%token <ival> VARIABLE
%token SIN COS SQRT LOG

👉 Connects LEX tokens with YACC

🔹 Type of Expression
%type <dval> expr

👉 All expressions return a double value

🔹 Grammar Rules (Core Logic)
✅ Statement Rule
stmt:
      VARIABLE '=' expr   { vars[$1 - 'a'] = $3; }
    | expr                { printf("Result = %lf\n", $1); }
Case 1:
a = 5

👉 $1 = variable (a)
👉 $3 = value (5)

Stored as:

vars['a' - 'a'] = 5
Case 2:
3 + 4

👉 Directly prints result

✅ Expression Rules
➤ Arithmetic
expr '+' expr { $$ = $1 + $3; }

👉 $1 = left operand
👉 $3 = right operand
👉 $$ = result

➤ Brackets
'(' expr ')' { $$ = $2; }
➤ Numbers
NUMBER { $$ = $1; }
➤ Variables
VARIABLE { $$ = vars[$1 - 'a']; }

👉 Fetch stored value

✅ Built-in Functions (IMPORTANT)
SIN '(' expr ')' { $$ = sin($3); }

👉 Example:

sin(0)
$3 = argument (0)
Calls C function sin()

Same for:

COS → cos()
SQRT → sqrt()
LOG → log()
🔹 Main Function
int main() {
    yyparse();
    return 0;
}

👉 Starts parsing process

🔹 Error Handling
void yyerror(char *s) {
    printf("Error: %s\n", s);
}
⚙️ Execution Flow
Input:
a = 9
sqrt(a)
Step-by-step:
LEX → tokens:
VARIABLE '=' NUMBER
SQRT '(' VARIABLE ')'
YACC:
Stores a = 9
Evaluates sqrt(a)
Calls sqrt(9)
Output:
Result = 3.000000
💬 Most Important Viva Points
➤ Role of LEX

Converts input into tokens

➤ Role of YACC

Parses grammar and evaluates expressions

➤ What is $$?

Result of a rule

➤ What is $1, $3?

Values of symbols in grammar

➤ Why %union?

To support multiple data types

🎯 Final Understanding

This program is basically:

A mini calculator
With:
variables
functions
expressions
