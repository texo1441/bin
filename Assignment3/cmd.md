installation :
sudo apt update
sudo apt install flex bison gcc
nano pos.l


Using lex :
lex pos.l
gcc lex.yy.c -o pos -lfl
./pos


Using flex :
flex pos.l
gcc lex.yy.c -o pos -lfl
./pos



give input : he run quickly dog

output :
Pronoun
Verb
Adverb
Noun



Explanation of your LEX Program (Simple Bullets)
🔹 Header section
%{
#include <stdio.h>
%}
Includes standard input-output library
Needed for using printf()
🔹 Rules section (%% ... %%)

👉 This is the main part of LEX

✔ Pattern matching lines
"he"|"she"|"they"     → Pronoun
"run"|"eat"|"play"    → Verb
"big"|"small"         → Adjective
"quickly"|"slowly"    → Adverb
"and"|"or"            → Conjunction
"in"|"on"             → Preposition
"dog"|"cat"|"book"    → Noun
Each line:
Matches specific words
Prints their part of speech

👉 Example:

Input: he → Output: Pronoun
🔹 Unknown words
[a-zA-Z]+   { printf("Unknown\n"); }
Matches any word with letters
If not in predefined list → prints Unknown
🔹 Ignore spaces
[ \t\n]+   ;
Ignores:
space
tab
newline
So no unnecessary output
🔹 Second %%
Marks end of rules section
🔹 Main function
int main() {
    yylex();
    return 0;
}
yylex() starts scanning input
Calls all pattern rules automatically
🔹 yywrap function
int yywrap() {
    return 1;
}
Tells program:
No more input left
Required for LEX to stop properly
🎯 Overall Working (1–2 lines for viva)
Program takes input word by word
Matches it with patterns
Prints corresponding part of speech
🧠 Super short version (for last-minute)
LEX matches patterns
Prints POS using printf
Unknown words handled
Spaces ignored
yylex() does scanning
