# Generated from lenguaje.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,14,40,2,0,7,0,2,1,7,1,2,2,7,2,1,0,5,0,8,8,0,10,0,12,0,11,9,0,
        1,0,1,0,1,1,1,1,1,1,5,1,18,8,1,10,1,12,1,21,9,1,1,1,1,1,1,2,1,2,
        1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,3,2,38,8,2,1,2,0,0,3,
        0,2,4,0,1,1,0,11,12,44,0,9,1,0,0,0,2,14,1,0,0,0,4,37,1,0,0,0,6,8,
        3,2,1,0,7,6,1,0,0,0,8,11,1,0,0,0,9,7,1,0,0,0,9,10,1,0,0,0,10,12,
        1,0,0,0,11,9,1,0,0,0,12,13,5,0,0,1,13,1,1,0,0,0,14,15,5,10,0,0,15,
        19,5,1,0,0,16,18,3,4,2,0,17,16,1,0,0,0,18,21,1,0,0,0,19,17,1,0,0,
        0,19,20,1,0,0,0,20,22,1,0,0,0,21,19,1,0,0,0,22,23,5,2,0,0,23,3,1,
        0,0,0,24,25,5,4,0,0,25,38,7,0,0,0,26,27,5,5,0,0,27,38,5,11,0,0,28,
        29,5,6,0,0,29,38,5,11,0,0,30,31,5,7,0,0,31,38,5,12,0,0,32,38,5,8,
        0,0,33,34,5,10,0,0,34,38,5,11,0,0,35,36,5,3,0,0,36,38,5,9,0,0,37,
        24,1,0,0,0,37,26,1,0,0,0,37,28,1,0,0,0,37,30,1,0,0,0,37,32,1,0,0,
        0,37,33,1,0,0,0,37,35,1,0,0,0,38,5,1,0,0,0,3,9,19,37
    ]

class lenguajeParser ( Parser ):

    grammarFileName = "lenguaje.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'|:'", "':|'", "'(:'", "'instrumento'", 
                     "'tempo'", "'canal'", "'clave'", "'silencio'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "INSTRUMENTO", "TEMPO", "CANAL", "CLAVE", "SILENCIO", 
                      "NOTA", "ID", "INT", "TEXTO", "WS", "COMMENT" ]

    RULE_programa = 0
    RULE_main = 1
    RULE_instruccion = 2

    ruleNames =  [ "programa", "main", "instruccion" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    INSTRUMENTO=4
    TEMPO=5
    CANAL=6
    CLAVE=7
    SILENCIO=8
    NOTA=9
    ID=10
    INT=11
    TEXTO=12
    WS=13
    COMMENT=14

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(lenguajeParser.EOF, 0)

        def main(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lenguajeParser.MainContext)
            else:
                return self.getTypedRuleContext(lenguajeParser.MainContext,i)


        def getRuleIndex(self):
            return lenguajeParser.RULE_programa

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrograma" ):
                listener.enterPrograma(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrograma" ):
                listener.exitPrograma(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = lenguajeParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 9
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==10:
                self.state = 6
                self.main()
                self.state = 11
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 12
            self.match(lenguajeParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MainContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(lenguajeParser.ID, 0)

        def instruccion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(lenguajeParser.InstruccionContext)
            else:
                return self.getTypedRuleContext(lenguajeParser.InstruccionContext,i)


        def getRuleIndex(self):
            return lenguajeParser.RULE_main

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMain" ):
                listener.enterMain(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMain" ):
                listener.exitMain(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMain" ):
                return visitor.visitMain(self)
            else:
                return visitor.visitChildren(self)




    def main(self):

        localctx = lenguajeParser.MainContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_main)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 14
            self.match(lenguajeParser.ID)
            self.state = 15
            self.match(lenguajeParser.T__0)
            self.state = 19
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 1528) != 0):
                self.state = 16
                self.instruccion()
                self.state = 21
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 22
            self.match(lenguajeParser.T__1)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstruccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INSTRUMENTO(self):
            return self.getToken(lenguajeParser.INSTRUMENTO, 0)

        def TEXTO(self):
            return self.getToken(lenguajeParser.TEXTO, 0)

        def INT(self):
            return self.getToken(lenguajeParser.INT, 0)

        def TEMPO(self):
            return self.getToken(lenguajeParser.TEMPO, 0)

        def CANAL(self):
            return self.getToken(lenguajeParser.CANAL, 0)

        def CLAVE(self):
            return self.getToken(lenguajeParser.CLAVE, 0)

        def SILENCIO(self):
            return self.getToken(lenguajeParser.SILENCIO, 0)

        def ID(self):
            return self.getToken(lenguajeParser.ID, 0)

        def NOTA(self):
            return self.getToken(lenguajeParser.NOTA, 0)

        def getRuleIndex(self):
            return lenguajeParser.RULE_instruccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstruccion" ):
                listener.enterInstruccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstruccion" ):
                listener.exitInstruccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstruccion" ):
                return visitor.visitInstruccion(self)
            else:
                return visitor.visitChildren(self)




    def instruccion(self):

        localctx = lenguajeParser.InstruccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_instruccion)
        self._la = 0 # Token type
        try:
            self.state = 37
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 24
                self.match(lenguajeParser.INSTRUMENTO)
                self.state = 25
                _la = self._input.LA(1)
                if not(_la==11 or _la==12):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 2)
                self.state = 26
                self.match(lenguajeParser.TEMPO)
                self.state = 27
                self.match(lenguajeParser.INT)
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 3)
                self.state = 28
                self.match(lenguajeParser.CANAL)
                self.state = 29
                self.match(lenguajeParser.INT)
                pass
            elif token in [7]:
                self.enterOuterAlt(localctx, 4)
                self.state = 30
                self.match(lenguajeParser.CLAVE)
                self.state = 31
                self.match(lenguajeParser.TEXTO)
                pass
            elif token in [8]:
                self.enterOuterAlt(localctx, 5)
                self.state = 32
                self.match(lenguajeParser.SILENCIO)
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 6)
                self.state = 33
                self.match(lenguajeParser.ID)
                self.state = 34
                self.match(lenguajeParser.INT)
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 7)
                self.state = 35
                self.match(lenguajeParser.T__2)
                self.state = 36
                self.match(lenguajeParser.NOTA)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





