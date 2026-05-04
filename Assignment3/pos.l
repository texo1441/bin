%{
#include <stdio.h>
%}

%%

"he"|"she"|"they"     { printf("Pronoun\n"); }
"run"|"eat"|"play"    { printf("Verb\n"); }
"big"|"small"         { printf("Adjective\n"); }
"quickly"|"slowly"    { printf("Adverb\n"); }
"and"|"or"            { printf("Conjunction\n"); }
"in"|"on"             { printf("Preposition\n"); }
"dog"|"cat"|"book"    { printf("Noun\n"); }

[a-zA-Z]+             { printf("Unknown\n"); }

[ \t\n]+              ;   // ignore spaces

%%

int main() {
    yylex();
    return 0;
}

int yywrap() {
    return 1;
}
