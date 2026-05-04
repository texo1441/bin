%{
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int yylex();
void yyerror(char *s);

double vars[26];   // variables a–z
%}

/* Support multiple data types */
%union {
    double dval;
    int ival;
}

/* Token declarations */
%token <dval> NUMBER
%token <ival> VARIABLE
%token SIN COS SQRT LOG

/* Expression type */
%type <dval> expr

%%

/* Start rule for multiple inputs */
input:
      /* empty */
    | input line
    ;

/* Each line */
line:
      VARIABLE '=' expr '\n'   { vars[$1 - 'a'] = $3; }
    | expr '\n'                { printf("Result = %lf\n", $1); }
    | '\n'                     ;   // allow empty line

/* Expression rules */
expr:
      expr '+' expr   { $$ = $1 + $3; }
    | expr '-' expr   { $$ = $1 - $3; }
    | expr '*' expr   { $$ = $1 * $3; }
    | expr '/' expr   { $$ = $1 / $3; }
    | '(' expr ')'    { $$ = $2; }
    | NUMBER          { $$ = $1; }
    | VARIABLE        { $$ = vars[$1 - 'a']; }

    /* Built-in functions */
    | SIN '(' expr ')'   { $$ = sin($3); }
    | COS '(' expr ')'   { $$ = cos($3); }
    | SQRT '(' expr ')'  { $$ = sqrt($3); }
    | LOG '(' expr ')'   { $$ = log($3); }
    ;

%%

int main() {
    printf("Enter expressions:\n");
    yyparse();
    return 0;
}

void yyerror(char *s) {
    printf("Error: %s\n", s);
}
