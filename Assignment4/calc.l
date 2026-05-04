%{
#include "y.tab.h"
#include <stdlib.h>
%}

%%

[0-9]+(\.[0-9]+)?   { yylval.dval = atof(yytext); return NUMBER; }

sin     { return SIN; }
cos     { return COS; }
sqrt    { return SQRT; }
log     { return LOG; }

[a-z]   { yylval.ival = yytext[0]; return VARIABLE; }

"+"     { return '+'; }
"-"     { return '-'; }
"*"     { return '*'; }
"/"     { return '/'; }
"("     { return '('; }
")"     { return ')'; }
"="     { return '='; }

[ \t]+  ;                 // ignore spaces
\n      { return '\n'; }  // IMPORTANT: end of statement

.       { printf("Invalid input\n"); }

%%

int yywrap() {
    return 1;
}
