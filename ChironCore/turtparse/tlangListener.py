# Generated from tlang.g4 by ANTLR 4.7.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .tlangParser import tlangParser
else:
    from tlangParser import tlangParser

# This class defines a complete listener for a parse tree produced by tlangParser.
class tlangListener(ParseTreeListener):

    # Enter a parse tree produced by tlangParser#start.
    def enterStart(self, ctx:tlangParser.StartContext):
        pass

    # Exit a parse tree produced by tlangParser#start.
    def exitStart(self, ctx:tlangParser.StartContext):
        pass


    # Enter a parse tree produced by tlangParser#top_instruction_list.
    def enterTop_instruction_list(self, ctx:tlangParser.Top_instruction_listContext):
        pass

    # Exit a parse tree produced by tlangParser#top_instruction_list.
    def exitTop_instruction_list(self, ctx:tlangParser.Top_instruction_listContext):
        pass


    # Enter a parse tree produced by tlangParser#struct_list.
    def enterStruct_list(self, ctx:tlangParser.Struct_listContext):
        pass

    # Exit a parse tree produced by tlangParser#struct_list.
    def exitStruct_list(self, ctx:tlangParser.Struct_listContext):
        pass


    # Enter a parse tree produced by tlangParser#structDefinition.
    def enterStructDefinition(self, ctx:tlangParser.StructDefinitionContext):
        pass

    # Exit a parse tree produced by tlangParser#structDefinition.
    def exitStructDefinition(self, ctx:tlangParser.StructDefinitionContext):
        pass


    # Enter a parse tree produced by tlangParser#fieldList.
    def enterFieldList(self, ctx:tlangParser.FieldListContext):
        pass

    # Exit a parse tree produced by tlangParser#fieldList.
    def exitFieldList(self, ctx:tlangParser.FieldListContext):
        pass


    # Enter a parse tree produced by tlangParser#class_list.
    def enterClass_list(self, ctx:tlangParser.Class_listContext):
        pass

    # Exit a parse tree produced by tlangParser#class_list.
    def exitClass_list(self, ctx:tlangParser.Class_listContext):
        pass


    # Enter a parse tree produced by tlangParser#classDefinition.
    def enterClassDefinition(self, ctx:tlangParser.ClassDefinitionContext):
        pass

    # Exit a parse tree produced by tlangParser#classDefinition.
    def exitClassDefinition(self, ctx:tlangParser.ClassDefinitionContext):
        pass


    # Enter a parse tree produced by tlangParser#fieldDeclaration.
    def enterFieldDeclaration(self, ctx:tlangParser.FieldDeclarationContext):
        pass

    # Exit a parse tree produced by tlangParser#fieldDeclaration.
    def exitFieldDeclaration(self, ctx:tlangParser.FieldDeclarationContext):
        pass


    # Enter a parse tree produced by tlangParser#accessModifier.
    def enterAccessModifier(self, ctx:tlangParser.AccessModifierContext):
        pass

    # Exit a parse tree produced by tlangParser#accessModifier.
    def exitAccessModifier(self, ctx:tlangParser.AccessModifierContext):
        pass


    # Enter a parse tree produced by tlangParser#methodDefinition.
    def enterMethodDefinition(self, ctx:tlangParser.MethodDefinitionContext):
        pass

    # Exit a parse tree produced by tlangParser#methodDefinition.
    def exitMethodDefinition(self, ctx:tlangParser.MethodDefinitionContext):
        pass


    # Enter a parse tree produced by tlangParser#function_list.
    def enterFunction_list(self, ctx:tlangParser.Function_listContext):
        pass

    # Exit a parse tree produced by tlangParser#function_list.
    def exitFunction_list(self, ctx:tlangParser.Function_listContext):
        pass


    # Enter a parse tree produced by tlangParser#functionDefinition.
    def enterFunctionDefinition(self, ctx:tlangParser.FunctionDefinitionContext):
        pass

    # Exit a parse tree produced by tlangParser#functionDefinition.
    def exitFunctionDefinition(self, ctx:tlangParser.FunctionDefinitionContext):
        pass


    # Enter a parse tree produced by tlangParser#paramList.
    def enterParamList(self, ctx:tlangParser.ParamListContext):
        pass

    # Exit a parse tree produced by tlangParser#paramList.
    def exitParamList(self, ctx:tlangParser.ParamListContext):
        pass


    # Enter a parse tree produced by tlangParser#instruction_list.
    def enterInstruction_list(self, ctx:tlangParser.Instruction_listContext):
        pass

    # Exit a parse tree produced by tlangParser#instruction_list.
    def exitInstruction_list(self, ctx:tlangParser.Instruction_listContext):
        pass


    # Enter a parse tree produced by tlangParser#strict_ilist.
    def enterStrict_ilist(self, ctx:tlangParser.Strict_ilistContext):
        pass

    # Exit a parse tree produced by tlangParser#strict_ilist.
    def exitStrict_ilist(self, ctx:tlangParser.Strict_ilistContext):
        pass


    # Enter a parse tree produced by tlangParser#instruction.
    def enterInstruction(self, ctx:tlangParser.InstructionContext):
        pass

    # Exit a parse tree produced by tlangParser#instruction.
    def exitInstruction(self, ctx:tlangParser.InstructionContext):
        pass


    # Enter a parse tree produced by tlangParser#functionCall.
    def enterFunctionCall(self, ctx:tlangParser.FunctionCallContext):
        pass

    # Exit a parse tree produced by tlangParser#functionCall.
    def exitFunctionCall(self, ctx:tlangParser.FunctionCallContext):
        pass


    # Enter a parse tree produced by tlangParser#methodCall.
    def enterMethodCall(self, ctx:tlangParser.MethodCallContext):
        pass

    # Exit a parse tree produced by tlangParser#methodCall.
    def exitMethodCall(self, ctx:tlangParser.MethodCallContext):
        pass


    # Enter a parse tree produced by tlangParser#argList.
    def enterArgList(self, ctx:tlangParser.ArgListContext):
        pass

    # Exit a parse tree produced by tlangParser#argList.
    def exitArgList(self, ctx:tlangParser.ArgListContext):
        pass


    # Enter a parse tree produced by tlangParser#returnStatement.
    def enterReturnStatement(self, ctx:tlangParser.ReturnStatementContext):
        pass

    # Exit a parse tree produced by tlangParser#returnStatement.
    def exitReturnStatement(self, ctx:tlangParser.ReturnStatementContext):
        pass


    # Enter a parse tree produced by tlangParser#conditional.
    def enterConditional(self, ctx:tlangParser.ConditionalContext):
        pass

    # Exit a parse tree produced by tlangParser#conditional.
    def exitConditional(self, ctx:tlangParser.ConditionalContext):
        pass


    # Enter a parse tree produced by tlangParser#ifConditional.
    def enterIfConditional(self, ctx:tlangParser.IfConditionalContext):
        pass

    # Exit a parse tree produced by tlangParser#ifConditional.
    def exitIfConditional(self, ctx:tlangParser.IfConditionalContext):
        pass


    # Enter a parse tree produced by tlangParser#ifElseConditional.
    def enterIfElseConditional(self, ctx:tlangParser.IfElseConditionalContext):
        pass

    # Exit a parse tree produced by tlangParser#ifElseConditional.
    def exitIfElseConditional(self, ctx:tlangParser.IfElseConditionalContext):
        pass


    # Enter a parse tree produced by tlangParser#loop.
    def enterLoop(self, ctx:tlangParser.LoopContext):
        pass

    # Exit a parse tree produced by tlangParser#loop.
    def exitLoop(self, ctx:tlangParser.LoopContext):
        pass


    # Enter a parse tree produced by tlangParser#gotoCommand.
    def enterGotoCommand(self, ctx:tlangParser.GotoCommandContext):
        pass

    # Exit a parse tree produced by tlangParser#gotoCommand.
    def exitGotoCommand(self, ctx:tlangParser.GotoCommandContext):
        pass


    # Enter a parse tree produced by tlangParser#assignment.
    def enterAssignment(self, ctx:tlangParser.AssignmentContext):
        pass

    # Exit a parse tree produced by tlangParser#assignment.
    def exitAssignment(self, ctx:tlangParser.AssignmentContext):
        pass


    # Enter a parse tree produced by tlangParser#moveCommand.
    def enterMoveCommand(self, ctx:tlangParser.MoveCommandContext):
        pass

    # Exit a parse tree produced by tlangParser#moveCommand.
    def exitMoveCommand(self, ctx:tlangParser.MoveCommandContext):
        pass


    # Enter a parse tree produced by tlangParser#moveOp.
    def enterMoveOp(self, ctx:tlangParser.MoveOpContext):
        pass

    # Exit a parse tree produced by tlangParser#moveOp.
    def exitMoveOp(self, ctx:tlangParser.MoveOpContext):
        pass


    # Enter a parse tree produced by tlangParser#penCommand.
    def enterPenCommand(self, ctx:tlangParser.PenCommandContext):
        pass

    # Exit a parse tree produced by tlangParser#penCommand.
    def exitPenCommand(self, ctx:tlangParser.PenCommandContext):
        pass


    # Enter a parse tree produced by tlangParser#pauseCommand.
    def enterPauseCommand(self, ctx:tlangParser.PauseCommandContext):
        pass

    # Exit a parse tree produced by tlangParser#pauseCommand.
    def exitPauseCommand(self, ctx:tlangParser.PauseCommandContext):
        pass


    # Enter a parse tree produced by tlangParser#methodCallExpr.
    def enterMethodCallExpr(self, ctx:tlangParser.MethodCallExprContext):
        pass

    # Exit a parse tree produced by tlangParser#methodCallExpr.
    def exitMethodCallExpr(self, ctx:tlangParser.MethodCallExprContext):
        pass


    # Enter a parse tree produced by tlangParser#number.
    def enterNumber(self, ctx:tlangParser.NumberContext):
        pass

    # Exit a parse tree produced by tlangParser#number.
    def exitNumber(self, ctx:tlangParser.NumberContext):
        pass


    # Enter a parse tree produced by tlangParser#unaryExpr.
    def enterUnaryExpr(self, ctx:tlangParser.UnaryExprContext):
        pass

    # Exit a parse tree produced by tlangParser#unaryExpr.
    def exitUnaryExpr(self, ctx:tlangParser.UnaryExprContext):
        pass


    # Enter a parse tree produced by tlangParser#addExpr.
    def enterAddExpr(self, ctx:tlangParser.AddExprContext):
        pass

    # Exit a parse tree produced by tlangParser#addExpr.
    def exitAddExpr(self, ctx:tlangParser.AddExprContext):
        pass


    # Enter a parse tree produced by tlangParser#mulExpr.
    def enterMulExpr(self, ctx:tlangParser.MulExprContext):
        pass

    # Exit a parse tree produced by tlangParser#mulExpr.
    def exitMulExpr(self, ctx:tlangParser.MulExprContext):
        pass


    # Enter a parse tree produced by tlangParser#atomExpr.
    def enterAtomExpr(self, ctx:tlangParser.AtomExprContext):
        pass

    # Exit a parse tree produced by tlangParser#atomExpr.
    def exitAtomExpr(self, ctx:tlangParser.AtomExprContext):
        pass


    # Enter a parse tree produced by tlangParser#parenExpr.
    def enterParenExpr(self, ctx:tlangParser.ParenExprContext):
        pass

    # Exit a parse tree produced by tlangParser#parenExpr.
    def exitParenExpr(self, ctx:tlangParser.ParenExprContext):
        pass


    # Enter a parse tree produced by tlangParser#objAccess.
    def enterObjAccess(self, ctx:tlangParser.ObjAccessContext):
        pass

    # Exit a parse tree produced by tlangParser#objAccess.
    def exitObjAccess(self, ctx:tlangParser.ObjAccessContext):
        pass


    # Enter a parse tree produced by tlangParser#varTerm.
    def enterVarTerm(self, ctx:tlangParser.VarTermContext):
        pass

    # Exit a parse tree produced by tlangParser#varTerm.
    def exitVarTerm(self, ctx:tlangParser.VarTermContext):
        pass


    # Enter a parse tree produced by tlangParser#funcCallTerm.
    def enterFuncCallTerm(self, ctx:tlangParser.FuncCallTermContext):
        pass

    # Exit a parse tree produced by tlangParser#funcCallTerm.
    def exitFuncCallTerm(self, ctx:tlangParser.FuncCallTermContext):
        pass


    # Enter a parse tree produced by tlangParser#thisTerm.
    def enterThisTerm(self, ctx:tlangParser.ThisTermContext):
        pass

    # Exit a parse tree produced by tlangParser#thisTerm.
    def exitThisTerm(self, ctx:tlangParser.ThisTermContext):
        pass


    # Enter a parse tree produced by tlangParser#superTerm.
    def enterSuperTerm(self, ctx:tlangParser.SuperTermContext):
        pass

    # Exit a parse tree produced by tlangParser#superTerm.
    def exitSuperTerm(self, ctx:tlangParser.SuperTermContext):
        pass


    # Enter a parse tree produced by tlangParser#instantiationTerm.
    def enterInstantiationTerm(self, ctx:tlangParser.InstantiationTermContext):
        pass

    # Exit a parse tree produced by tlangParser#instantiationTerm.
    def exitInstantiationTerm(self, ctx:tlangParser.InstantiationTermContext):
        pass


    # Enter a parse tree produced by tlangParser#multiplicative.
    def enterMultiplicative(self, ctx:tlangParser.MultiplicativeContext):
        pass

    # Exit a parse tree produced by tlangParser#multiplicative.
    def exitMultiplicative(self, ctx:tlangParser.MultiplicativeContext):
        pass


    # Enter a parse tree produced by tlangParser#additive.
    def enterAdditive(self, ctx:tlangParser.AdditiveContext):
        pass

    # Exit a parse tree produced by tlangParser#additive.
    def exitAdditive(self, ctx:tlangParser.AdditiveContext):
        pass


    # Enter a parse tree produced by tlangParser#unaryArithOp.
    def enterUnaryArithOp(self, ctx:tlangParser.UnaryArithOpContext):
        pass

    # Exit a parse tree produced by tlangParser#unaryArithOp.
    def exitUnaryArithOp(self, ctx:tlangParser.UnaryArithOpContext):
        pass


    # Enter a parse tree produced by tlangParser#condition.
    def enterCondition(self, ctx:tlangParser.ConditionContext):
        pass

    # Exit a parse tree produced by tlangParser#condition.
    def exitCondition(self, ctx:tlangParser.ConditionContext):
        pass


    # Enter a parse tree produced by tlangParser#binCondOp.
    def enterBinCondOp(self, ctx:tlangParser.BinCondOpContext):
        pass

    # Exit a parse tree produced by tlangParser#binCondOp.
    def exitBinCondOp(self, ctx:tlangParser.BinCondOpContext):
        pass


    # Enter a parse tree produced by tlangParser#logicOp.
    def enterLogicOp(self, ctx:tlangParser.LogicOpContext):
        pass

    # Exit a parse tree produced by tlangParser#logicOp.
    def exitLogicOp(self, ctx:tlangParser.LogicOpContext):
        pass


    # Enter a parse tree produced by tlangParser#value.
    def enterValue(self, ctx:tlangParser.ValueContext):
        pass

    # Exit a parse tree produced by tlangParser#value.
    def exitValue(self, ctx:tlangParser.ValueContext):
        pass


