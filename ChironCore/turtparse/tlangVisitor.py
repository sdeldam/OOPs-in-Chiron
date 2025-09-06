# Generated from tlang.g4 by ANTLR 4.7.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .tlangParser import tlangParser
else:
    from tlangParser import tlangParser

# This class defines a complete generic visitor for a parse tree produced by tlangParser.

class tlangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by tlangParser#start.
    def visitStart(self, ctx:tlangParser.StartContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#top_instruction_list.
    def visitTop_instruction_list(self, ctx:tlangParser.Top_instruction_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#struct_list.
    def visitStruct_list(self, ctx:tlangParser.Struct_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#structDefinition.
    def visitStructDefinition(self, ctx:tlangParser.StructDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#fieldList.
    def visitFieldList(self, ctx:tlangParser.FieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#class_list.
    def visitClass_list(self, ctx:tlangParser.Class_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#classDefinition.
    def visitClassDefinition(self, ctx:tlangParser.ClassDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#fieldDeclaration.
    def visitFieldDeclaration(self, ctx:tlangParser.FieldDeclarationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#accessModifier.
    def visitAccessModifier(self, ctx:tlangParser.AccessModifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#methodDefinition.
    def visitMethodDefinition(self, ctx:tlangParser.MethodDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#function_list.
    def visitFunction_list(self, ctx:tlangParser.Function_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#functionDefinition.
    def visitFunctionDefinition(self, ctx:tlangParser.FunctionDefinitionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#paramList.
    def visitParamList(self, ctx:tlangParser.ParamListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#instruction_list.
    def visitInstruction_list(self, ctx:tlangParser.Instruction_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#strict_ilist.
    def visitStrict_ilist(self, ctx:tlangParser.Strict_ilistContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#instruction.
    def visitInstruction(self, ctx:tlangParser.InstructionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#functionCall.
    def visitFunctionCall(self, ctx:tlangParser.FunctionCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#methodCall.
    def visitMethodCall(self, ctx:tlangParser.MethodCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#argList.
    def visitArgList(self, ctx:tlangParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#returnStatement.
    def visitReturnStatement(self, ctx:tlangParser.ReturnStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#conditional.
    def visitConditional(self, ctx:tlangParser.ConditionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#ifConditional.
    def visitIfConditional(self, ctx:tlangParser.IfConditionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#ifElseConditional.
    def visitIfElseConditional(self, ctx:tlangParser.IfElseConditionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#loop.
    def visitLoop(self, ctx:tlangParser.LoopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#gotoCommand.
    def visitGotoCommand(self, ctx:tlangParser.GotoCommandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#assignment.
    def visitAssignment(self, ctx:tlangParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#moveCommand.
    def visitMoveCommand(self, ctx:tlangParser.MoveCommandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#moveOp.
    def visitMoveOp(self, ctx:tlangParser.MoveOpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#penCommand.
    def visitPenCommand(self, ctx:tlangParser.PenCommandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#pauseCommand.
    def visitPauseCommand(self, ctx:tlangParser.PauseCommandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#methodCallExpr.
    def visitMethodCallExpr(self, ctx:tlangParser.MethodCallExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#number.
    def visitNumber(self, ctx:tlangParser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#unaryExpr.
    def visitUnaryExpr(self, ctx:tlangParser.UnaryExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#addExpr.
    def visitAddExpr(self, ctx:tlangParser.AddExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#mulExpr.
    def visitMulExpr(self, ctx:tlangParser.MulExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#atomExpr.
    def visitAtomExpr(self, ctx:tlangParser.AtomExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#parenExpr.
    def visitParenExpr(self, ctx:tlangParser.ParenExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#objAccess.
    def visitObjAccess(self, ctx:tlangParser.ObjAccessContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#varTerm.
    def visitVarTerm(self, ctx:tlangParser.VarTermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#funcCallTerm.
    def visitFuncCallTerm(self, ctx:tlangParser.FuncCallTermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#thisTerm.
    def visitThisTerm(self, ctx:tlangParser.ThisTermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#superTerm.
    def visitSuperTerm(self, ctx:tlangParser.SuperTermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#instantiationTerm.
    def visitInstantiationTerm(self, ctx:tlangParser.InstantiationTermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#multiplicative.
    def visitMultiplicative(self, ctx:tlangParser.MultiplicativeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#additive.
    def visitAdditive(self, ctx:tlangParser.AdditiveContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#unaryArithOp.
    def visitUnaryArithOp(self, ctx:tlangParser.UnaryArithOpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#condition.
    def visitCondition(self, ctx:tlangParser.ConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#binCondOp.
    def visitBinCondOp(self, ctx:tlangParser.BinCondOpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#logicOp.
    def visitLogicOp(self, ctx:tlangParser.LogicOpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#value.
    def visitValue(self, ctx:tlangParser.ValueContext):
        return self.visitChildren(ctx)



del tlangParser