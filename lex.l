%{
#include<stdio.h>
%}

DIGIT      [0-9]+
ID         [a-zA-Z_][a-zA-Z0-9_]*

%%

int|float|char|if|else|while|for|switch|return { printf("%s -> Keyword\n", yytext); }

{DIGIT} { printf("%s -> Number\n", yytext); }

{ID} { printf("%s -> Identifier\n", yytext); }

"=="|"!="|">="|"<="|">"|"<"|"="|"+"|"-"|"*"|"/" { printf("%s -> Operator\n", yytext); }

"("|")"|"{"|"}"|";"|"," { printf("%s -> Special Symbol\n", yytext); }

[ \t\n] ; . { printf("%s -> Invalid Token\n", yytext); }

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter code:\n");
    yylex();
}