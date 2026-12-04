grammar lenguaje;

programa
    : main* EOF
    ;

main
    : ID '|:' instruccion* ':|'
    ;

instruccion
    : INSTRUMENTO (TEXTO | INT)
    | TEMPO INT
    | CANAL INT
    | CLAVE TEXTO
    | SILENCIO
    | ID INT
    | '(:' NOTA
    ;

INSTRUMENTO : 'instrumento' ;
TEMPO       : 'tempo' ;
CANAL       : 'canal' ;
CLAVE       : 'clave' ;
SILENCIO    : 'silencio' ;

NOTA        : [A-Ga-g] [b#]? [0-8]? ;
ID          : [a-zA-Z_][a-zA-Z0-9_]* ;
INT         : [0-9]+ ;
TEXTO       : '"' (~["\r\n])* '"' ;

WS          : [ \t\r\n]+ -> skip ;
COMMENT     : '//' ~[\r\n]* -> skip ;