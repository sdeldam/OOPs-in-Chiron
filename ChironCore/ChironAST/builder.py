#!/usr/bin/python3
# -*- coding: utf-8 -*-
# ChironLang Abstract Syntax Tree Builder

import os
import sys
sys.path.insert(0, os.path.join("..", "turtparse"))

from turtparse.tlangParser import tlangParser
from turtparse.tlangVisitor import tlangVisitor

from ChironAST import ChironAST


class astGenPass(tlangVisitor):

    def __init__(self):
        self.repeatInstrCount = 0   # keeps count for no of 'repeat' instructions
        self.functions = {}         # Dictionary to store function definitions
        self.structs = {}           # Dictionary to store struct definitions
        self.classes = {}           # Dictionary to store class definitions
        self.current_class = None   # track which class we’re visiting

    def visitStart(self, ctx:tlangParser.StartContext):
        # Visit the top_instruction_list and return the IR and functions dictionary
        ir = self.visit(ctx.top_instruction_list())
        # Return IR, functions, structs, and classes
        return ir, self.functions, self.structs, self.classes

    def visitTop_instruction_list(self, ctx:tlangParser.Top_instruction_listContext):
        # Visit struct definitions first
        if ctx.struct_list():
            self.visit(ctx.struct_list())
            
        # Then visit class definitions
        if ctx.class_list():
            self.visit(ctx.class_list())

        # Then visit function definitions
        if ctx.function_list():
            self.visit(ctx.function_list())
        
        # Then visit instruction list and return those instructions
        return self.visit(ctx.instruction_list())

    def visitStruct_list(self, ctx:tlangParser.Struct_listContext):
        for struct_def_ctx in ctx.structDefinition():
            struct_def = self.visit(struct_def_ctx)
            self.structs[struct_def.name] = struct_def
        # Return an empty list since struct definitions don't generate executable instructions
        return []

    def visitStructDefinition(self, ctx:tlangParser.StructDefinitionContext):
        name = ctx.NAME().getText()
        
        # Parse field list
        fields = []
        if ctx.fieldList():
            fields = self.visit(ctx.fieldList())
        
        return ChironAST.StructDefinition(name, fields)

    def visitFieldList(self, ctx:tlangParser.FieldListContext):
        fields = []
        for field_ctx in ctx.NAME():
            fields.append(field_ctx.getText())
        return fields

    def visitObjAccess(self, ctx:tlangParser.ObjAccessContext):
        # First evaluate the base object
        expr = self.visit(ctx.objTerm())
        # Walk through each suffix in the parse tree children:
        children = list(ctx.children)
        i = 1
        while i < len(children):
            # Expect a '.' then NAME
            if children[i].getText() != '.':
                i += 1
                continue
            field_name = children[i+1].getText()
            # Check if this is followed by '(' -> method call
            if i+2 < len(children) and children[i+2].getText() == '(':
                # Method call suffix
                args = []
                # If next child is ArgListContext, evaluate arguments
                if i+3 < len(children) and isinstance(children[i+3], tlangParser.ArgListContext):
                    args = self.visit(children[i+3])
                    if not isinstance(args, list):
                        args = [args]
                    # Skip ., NAME, '(', argList, ')'
                    i += 5
                else:
                    # Skip ., NAME, '(', ')'
                    i += 4
                expr = ChironAST.MethodCall(expr, field_name, args)
            else:
                # Plain field access
                expr = ChironAST.FieldAccess(expr, field_name)
                i += 2
        return expr

    def visitVarTerm(self, ctx:tlangParser.VarTermContext):
        return ChironAST.Var(ctx.VAR().getText())
        
    def visitFuncCallTerm(self, ctx:tlangParser.FuncCallTermContext):
        return self.visit(ctx.functionCall())

    # Object term handling methods
    def visitThisTerm(self, ctx:tlangParser.ThisTermContext):
        return ChironAST.ThisReference()
        
    def visitSuperTerm(self, ctx:tlangParser.SuperTermContext):
        return ChironAST.SuperReference()
        
    def visitInstantiationTerm(self, ctx:tlangParser.InstantiationTermContext):
        type_name = ctx.NAME().getText()
        
        # Parse arguments
        args = []
        if ctx.argList():
            args = self.visit(ctx.argList())
        
        # Determine if this is a struct or class instantiation
        if type_name in self.structs:
            return ChironAST.StructInstantiation(type_name, args)
        else:
            return ChironAST.ClassInstantiation(type_name, args)

    # Class-related visit methods
    def visitClass_list(self, ctx:tlangParser.Class_listContext):
        for class_def_ctx in ctx.classDefinition():
            class_def = self.visit(class_def_ctx)
            self.classes[class_def.name] = class_def
        # Return an empty list since class definitions don't generate executable instructions
        return []

    def visitClassDefinition(self, ctx:tlangParser.ClassDefinitionContext):
        name = ctx.NAME(0).getText()
        # enter class context
        prev_class = self.current_class
        self.current_class = name
        
        # Parse optional parent class
        parent_class = None
        if ctx.NAME(1):  # If there's a second name, it's the parent class
            parent_class = ctx.NAME(1).getText()
        
        # Parse fields and methods
        fields = []
        methods = {}
        
        # Process field declarations and method definitions
        for field_decl_ctx in ctx.fieldDeclaration():
            field_decl = self.visit(field_decl_ctx)
            fields.append(field_decl)
            
        for method_def_ctx in ctx.methodDefinition():
            method_def = self.visit(method_def_ctx)
            methods[method_def.name] = method_def
        
        cls_def = ChironAST.ClassDefinition(name, parent_class, fields, methods)
        # exit class context
        self.current_class = prev_class
        return cls_def

    def visitFieldDeclaration(self, ctx:tlangParser.FieldDeclarationContext):
        name = ctx.NAME().getText()
        
        # Parse optional access modifier
        access_modifier = None
        if ctx.accessModifier():
            access_modifier = ctx.accessModifier().getText()
        
        return ChironAST.FieldDeclaration(name, access_modifier)

    def visitMethodDefinition(self, ctx:tlangParser.MethodDefinitionContext):
        name = ctx.NAME().getText()
        
        # Parse parameters
        params = []
        if ctx.paramList():
            params = self.visit(ctx.paramList())
        
        # Parse method body
        body = self.visit(ctx.strict_ilist())
        
        # Parse access modifier if present in grammar
        access_modifier = None
        if ctx.accessModifier():
            access_modifier = ctx.accessModifier().getText()
        # Fall back to naming convention if no explicit modifier
        elif name.startswith('_') or name.startswith('validate'):
            access_modifier = "private"
        
        return ChironAST.MethodDefinition(name, params, body, access_modifier)

    # Function related visit methods
    def visitFunction_list(self, ctx:tlangParser.Function_listContext):
        for func_def_ctx in ctx.functionDefinition():
            func_def = self.visit(func_def_ctx)
            self.functions[func_def.name] = func_def
        # Return an empty list since function definitions don't generate executable instructions
        return []

    def visitFunctionDefinition(self, ctx:tlangParser.FunctionDefinitionContext):
        name = ctx.NAME().getText()
        
        # Parse parameters
        params = []
        if ctx.paramList():
            params = self.visit(ctx.paramList())
        
        # Parse function body
        body = self.visit(ctx.strict_ilist())
        
        return ChironAST.FunctionDefinition(name, params, body)

    def visitParamList(self, ctx:tlangParser.ParamListContext):
        params = []
        for var_ctx in ctx.VAR():
            params.append(ChironAST.Var(var_ctx.getText()))
        return params

    def visitFunctionCall(self, ctx:tlangParser.FunctionCallContext):
        name = ctx.NAME().getText()
        
        # Parse arguments
        args = []
        if ctx.argList():
            args = self.visit(ctx.argList())
            # Ensure args is a list, even if there's only one argument
            if not isinstance(args, list):
                args = [args]
        
        # Check if this is used as an expression or as an instruction
        parent = ctx.parentCtx
        if isinstance(parent, tlangParser.FuncCallTermContext):
            # Used as an expression - return just the function call object
            return ChironAST.FunctionCall(name, args)
        else:
            # Used as an instruction - return the instruction tuple
            return [(ChironAST.FunctionCall(name, args), 1)]

    # Method for handling method calls
    def visitMethodCall(self, ctx:tlangParser.MethodCallContext):
        # Visit the object access to get the object expression
        obj_expr = self.visit(ctx.objAccess())
        
        # Get the method name
        method_name = ctx.NAME().getText()
        
        # Parse arguments
        args = []
        if ctx.argList():
            args = self.visit(ctx.argList())
        
        # Create the method call AST node
        method_call = ChironAST.MethodCall(obj_expr, method_name, args)
        
        # Check if this is used as an expression or as an instruction
        parent = ctx.parentCtx
        # When the parent is any expression context (including the labeled MethodCallExpr),
        # or it’s the RHS of an assignment, treat this as an expression
        # Look for expression context classes
        expr_contexts = []
        
        # Safely add each context class if it exists
        for ctx_name in [
            'MethodCallExprContext', 
            'AtomExprContext',
            'ParenExprContext', 
            'AddExprContext',
            'MulExprContext', 
            'UnaryExprContext'
        ]:
            ctx_class = getattr(tlangParser, ctx_name, None)
            if ctx_class is not None:
                expr_contexts.append(ctx_class)
        
        expr_parents = tuple(expr_contexts)
        
        # Check if this is the RHS of an assignment - the previous check was too strict
        is_rhs_of_assign = False
        if isinstance(parent, tlangParser.AssignmentContext):
            # This handles direct assignments like ":var = :obj.method()"
            is_rhs_of_assign = True
            
        # Check for being nested in a larger expression that's part of an assignment
        current = parent
        while current and not is_rhs_of_assign:
            if hasattr(current, 'parentCtx'):
                if isinstance(current.parentCtx, tlangParser.AssignmentContext):
                    is_rhs_of_assign = True
                    break
                current = current.parentCtx
            else:
                break

        if isinstance(parent, expr_parents) or is_rhs_of_assign:
            return method_call

        # Otherwise it’s a standalone instruction
        return [(method_call, 1)]

    def visitArgList(self, ctx:tlangParser.ArgListContext):
        args = []
        for expr_ctx in ctx.expression():
            args.append(self.visit(expr_ctx))
        return args

    def visitReturnStatement(self, ctx:tlangParser.ReturnStatementContext):
        # Parse optional return expression
        expr = None
        if ctx.expression():
            expr = self.visit(ctx.expression())
        
        return [(ChironAST.ReturnStatement(expr), 1)]

    def _collect_instructions(self, instructions):
        """
        Helper method to collect and process instructions.
        Used by both instruction_list and strict_ilist.
        """
        instrList = []
        for instr in instructions:
            instrList.extend(self.visit(instr))
        return instrList

    def visitInstruction_list(self, ctx:tlangParser.Instruction_listContext):
        return self._collect_instructions(ctx.instruction())

    def visitStrict_ilist(self, ctx:tlangParser.Strict_ilistContext):
        return self._collect_instructions(ctx.instruction())

    def visitAssignment(self, ctx:tlangParser.AssignmentContext):
        if ctx.objAccess():
            # Explicit field assignment: obj.field = value
            base       = self.visit(ctx.objAccess())
            field_name = ctx.NAME().getText()
            lval       = ChironAST.FieldAccess(base, field_name)
        else:
            # Variable or shorthand field assignment inside a method
            var_name = ctx.VAR().getText()
            if self.current_class:
                # If the name matches a declared field, treat as this.field
                class_def = self.classes.get(self.current_class)
                field_names = [f.name for f in class_def.fields] if class_def else []
                if var_name in field_names:
                    lval = ChironAST.FieldAccess(ChironAST.ThisReference(), var_name)
                else:
                    lval = ChironAST.Var(var_name)
            else:
                lval = ChironAST.Var(var_name)
        # Common RHS and return
        rval = self.visit(ctx.expression())
        return [(ChironAST.AssignmentCommand(lval, rval), 1)]

    def visitIfConditional(self, ctx:tlangParser.IfConditionalContext):
        condObj = ChironAST.ConditionCommand(self.visit(ctx.condition()))
        thenInstrList = self.visit(ctx.strict_ilist())
        return [(condObj, len(thenInstrList) + 1)] + thenInstrList

    def visitIfElseConditional(self, ctx:tlangParser.IfElseConditionalContext):
        condObj = ChironAST.ConditionCommand(self.visit(ctx.condition()))
        thenInstrList = self.visit(ctx.strict_ilist(0))
        elseInstrList = self.visit(ctx.strict_ilist(1))
        jumpOverElseBlock = [(ChironAST.ConditionCommand(ChironAST.BoolFalse()), len(elseInstrList) + 1)]
        return [(condObj, len(thenInstrList) + 2)] + thenInstrList + jumpOverElseBlock + elseInstrList

    def visitGotoCommand(self, ctx:tlangParser.GotoCommandContext):
        xcor = self.visit(ctx.expression(0))
        ycor = self.visit(ctx.expression(1))
        return [(ChironAST.GotoCommand(xcor, ycor), 1)]

    def visitPauseCommand(self, ctx:tlangParser.PauseCommandContext):
        return [(ChironAST.PauseCommand(), 1)]

    # Visit a parse tree produced by tlangParser#unaryExpr.
    def visitUnaryExpr(self, ctx:tlangParser.UnaryExprContext):
        expr1 = self.visit(ctx.expression())
        if ctx.unaryArithOp().MINUS():
            return ChironAST.UMinus(expr1)
        
        return self.visitChildren(ctx)


    # Visit a parse tree produced by tlangParser#addExpr.
    def visitAddExpr(self, ctx:tlangParser.AddExprContext):
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        if ctx.additive().PLUS():
            return ChironAST.Sum(left, right)
        elif ctx.additive().MINUS():
            return ChironAST.Diff(left, right)

    # Visit a parse tree produced by tlangParser#mulExpr.
    def visitMulExpr(self, ctx:tlangParser.MulExprContext):
        left = self.visit(ctx.expression(0))
        right = self.visit(ctx.expression(1))
        if ctx.multiplicative().MUL():
            return ChironAST.Mult(left, right)
        elif ctx.multiplicative().DIV():
            return ChironAST.Div(left, right)


    # Visit a parse tree produced by tlangParser#parenExpr.
    def visitParenExpr(self, ctx:tlangParser.ParenExprContext):
        return self.visit(ctx.expression()) 
   

    def visitCondition(self, ctx:tlangParser.ConditionContext):
        if ctx.PENCOND():
            return ChironAST.PenStatus();

        if ctx.NOT():
            expr1 = self.visit(ctx.condition(0))
            return ChironAST.NOT(expr1)


        if ctx.logicOp():
            expr1 = self.visit(ctx.condition(0))
            expr2 = self.visit(ctx.condition(1))
            logicOpCtx = ctx.logicOp()

            if logicOpCtx.AND():
                return ChironAST.AND(expr1, expr2)
            elif logicOpCtx.OR():
                return ChironAST.OR(expr1, expr2)


        if ctx.binCondOp():
            expr1 = self.visit(ctx.expression(0))
            expr2 = self.visit(ctx.expression(1))
            binOpCtx = ctx.binCondOp()

            if binOpCtx.LT():
                return ChironAST.LT(expr1, expr2)
            elif binOpCtx.GT():
                return ChironAST.GT(expr1, expr2)
            elif binOpCtx.EQ():
                return ChironAST.EQ(expr1, expr2)
            elif binOpCtx.NEQ():
                return ChironAST.NEQ(expr1, expr2)
            elif binOpCtx.LTE():
                return ChironAST.LTE(expr1, expr2)
            elif binOpCtx.GTE():
                return ChironAST.GTE(expr1, expr2)

        if ctx.condition():
            # condition is inside paranthesis
            return self.visit(ctx.condition(0))

        return self.visitChildren(ctx)

    def visitValue(self, ctx:tlangParser.ValueContext):
        if ctx.NUM():
            return ChironAST.Num(ctx.NUM().getText())
        elif ctx.VAR():
            return ChironAST.Var(ctx.VAR().getText())

    def visitLoop(self, ctx:tlangParser.LoopContext):
        # insert counter variable in IR for tracking repeat count
        self.repeatInstrCount += 1
        repeatNum = self.visit(ctx.value())
        counterVar = ChironAST.Var(":__rep_counter_" + str(self.repeatInstrCount))
        counterVarInitInstr = ChironAST.AssignmentCommand(counterVar, repeatNum)
        constZero = ChironAST.Num(0)
        constOne = ChironAST.Num(1)
        loopCond = ChironAST.ConditionCommand(ChironAST.GT(counterVar, constZero))
        counterVarDecrInstr = ChironAST.AssignmentCommand(counterVar, ChironAST.Diff(counterVar, constOne))

        thenInstrList = []
        for instr in ctx.strict_ilist().instruction():
            temp = self.visit(instr)
            thenInstrList.extend(temp)

        boolFalse = ChironAST.ConditionCommand(ChironAST.BoolFalse())
        return [(counterVarInitInstr, 1), (loopCond, len(thenInstrList) + 3)] + thenInstrList +\
            [(counterVarDecrInstr, 1), (boolFalse, -len(thenInstrList) - 2)]

    def visitMoveCommand(self, ctx:tlangParser.MoveCommandContext):
        mvcommand = ctx.moveOp().getText()
        mvexpr = self.visit(ctx.expression())
        return [(ChironAST.MoveCommand(mvcommand, mvexpr), 1)]

    def visitPenCommand(self, ctx:tlangParser.PenCommandContext):
        return [(ChironAST.PenCommand(ctx.getText()), 1)]
        
    # Visit a parse tree produced by tlangParser#number.
    def visitNumber(self, ctx:tlangParser.NumberContext):
        # Reuse the existing logic for handling numeric literals
        return ChironAST.Num(ctx.NUM().getText())
