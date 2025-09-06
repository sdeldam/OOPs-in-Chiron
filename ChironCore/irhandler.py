#!/usr/bin/python3
# -*- coding: utf-8 -*-
# ChironLang IR (Intermediate Representation) Handler

import antlr4
import pickle
import os
import sys

# Import parser and lexer
try:
    from turtparse.parseError import SyntaxErrorListener
    from turtparse.tlangParser import tlangParser
    from turtparse.tlangLexer import tlangLexer
except ImportError:
    # Try to find the turtparse module
    parent_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    sys.path.insert(0, parent_dir)
    from turtparse.parseError import SyntaxErrorListener
    from turtparse.tlangParser import tlangParser
    from turtparse.tlangLexer import tlangLexer

from ChironAST import ChironAST


class IRHandlerError(Exception):
    """Base class for IRHandler exceptions."""
    pass


class ParseError(IRHandlerError):
    """Exception raised for parsing errors."""
    pass


class IRError(IRHandlerError):
    """Exception raised for IR processing errors."""
    pass


def getParseTree(progfl):
    """
    Parse a ChironLang source file and return the parse tree.
    
    Args:
        progfl (str): Path to the source file
        
    Returns:
        object: ANTLR parse tree
        
    Raises:
        ParseError: If parsing fails
    """
    try:
        input_stream = antlr4.FileStream(progfl)
        print(f"Processing file: {progfl}")
        
        lexer = tlangLexer(input_stream)
        stream = antlr4.CommonTokenStream(lexer)
        lexer._listeners = [SyntaxErrorListener()]
        
        tparser = tlangParser(stream)
        tparser._listeners = [SyntaxErrorListener()]
        
        tree = tparser.start()
        return tree
        
    except Exception as e:
        error_msg = f"Error parsing file {progfl}: {str(e)}"
        print("\033[91m\n====================")
        print(error_msg + "\033[0m\n")
        raise ParseError(error_msg) from e


class IRHandler:
    """
    Handler for Chiron's Intermediate Representation (IR).
    Manages IR instructions, control flow graph, function, struct, and class definitions.
    """
    
    def __init__(self, ir=None, cfg=None, functions=None, structs=None, classes=None):
        """
        Initialize the IR Handler.
        
        Args:
            ir (list, optional): Initial IR instruction list
            cfg (object, optional): Control flow graph
            functions (dict, optional): Function definitions
            structs (dict, optional): Struct definitions
            classes (dict, optional): Class definitions
        """
        # Statement list (list of tuples: (statement, target))
        self.ir = ir or []
        # Control flow graph
        self.cfg = cfg
        # Function definitions (name -> FunctionDefinition objects)
        self.functions = functions or {}
        # Struct definitions (name -> StructDefinition objects)
        self.structs = structs or {}
        # Class definitions (name -> ClassDefinition objects)
        self.classes = classes or {}

    def setIR(self, ir):
        """Set the IR instruction list."""
        self.ir = ir

    def setCFG(self, cfg):
        """Set the control flow graph."""
        self.cfg = cfg
        
    def setFunctions(self, functions):
        """Set the function definitions dictionary."""
        self.functions = functions
        
    def setStructs(self, structs):
        """Set the struct definitions dictionary."""
        self.structs = structs

    def setClasses(self, classes):
        """Set the class definitions dictionary."""
        self.classes = classes

    def _dump(self, filename, obj, obj_type):
        """
        Generic method to dump an object to a file.
        
        Args:
            filename (str): Output file path
            obj: Object to dump
            obj_type (str): Type of object for messages
        """
        try:
            with open(filename, "wb") as f:
                pickle.dump(obj, f)
            print(f"{obj_type} saved to {filename}")
        except Exception as e:
            raise IRError(f"Failed to dump {obj_type} to {filename}: {str(e)}") from e
            
    def dumpIR(self, filename, ir=None):
        """
        Dump IR instructions to a file.
        
        Args:
            filename (str): Output file path
            ir (list, optional): IR to dump, defaults to self.ir
        """
        ir_to_dump = ir if ir is not None else self.ir
        self._dump(filename, ir_to_dump, "IR")
            
    def dumpFunctions(self, filename, functions=None):
        """
        Dump function definitions to a file.
        
        Args:
            filename (str): Output file path
            functions (dict, optional): Functions to dump, defaults to self.functions
        """
        funcs_to_dump = functions if functions is not None else self.functions
        self._dump(filename, funcs_to_dump, "Functions")
            
    def dumpStructs(self, filename, structs=None):
        """
        Dump struct definitions to a file.
        
        Args:
            filename (str): Output file path
            structs (dict, optional): Structs to dump, defaults to self.structs
        """
        structs_to_dump = structs if structs is not None else self.structs
        self._dump(filename, structs_to_dump, "Structs")

    def dumpClasses(self, filename, classes=None):
        """
        Dump class definitions to a file.
        
        Args:
            filename (str): Output file path
            classes (dict, optional): Classes to dump, defaults to self.classes
        """
        classes_to_dump = classes if classes is not None else self.classes
        self._dump(filename, classes_to_dump, "Classes")

    def dumpAll(self, filename):
        """
        Dump IR, functions, structs, and classes to a single file.
        
        Args:
            filename (str): Output file path
        """
        try:
            with open(filename, "wb") as f:
                pickle.dump((self.ir, self.functions, self.structs, self.classes), f)
            print(f"IR, functions, structs, and classes saved to {filename}")
        except Exception as e:
            raise IRError(f"Failed to dump all data to {filename}: {str(e)}") from e

    def _load(self, filename, obj_type):
        """
        Generic method to load an object from a file.
        
        Args:
            filename (str): Input file path
            obj_type (str): Type of object for messages
            
        Returns:
            The loaded object
        """
        try:
            with open(filename, "rb") as f:
                obj = pickle.load(f)
                print(f"{obj_type} loaded from {filename}")
                return obj
        except Exception as e:
            raise IRError(f"Failed to load {obj_type} from {filename}: {str(e)}") from e
    
    def loadIR(self, filename):
        """
        Load IR instructions from a file.
        
        Args:
            filename (str): Input file path
            
        Returns:
            list: The loaded IR instruction list
        """
        self.ir = self._load(filename, "IR")
        return self.ir
        
    def loadFunctions(self, filename):
        """
        Load function definitions from a file.
        
        Args:
            filename (str): Input file path
            
        Returns:
            dict: The loaded function definitions
        """
        self.functions = self._load(filename, "Functions")
        return self.functions

    def loadStructs(self, filename):
        """
        Load struct definitions from a file.
        
        Args:
            filename (str): Input file path
            
        Returns:
            dict: The loaded struct definitions
        """
        self.structs = self._load(filename, "Structs")
        return self.structs

    def loadClasses(self, filename):
        """
        Load class definitions from a file.
        
        Args:
            filename (str): Input file path
            
        Returns:
            dict: The loaded class definitions
        """
        self.classes = self._load(filename, "Classes")
        return self.classes

    def loadAll(self, filename):
        """
        Load IR, functions, structs, and classes from a single file.
        
        Args:
            filename (str): Input file path
            
        Returns:
            tuple: (ir, functions, structs, classes) - the loaded IR, function, struct, and class definitions
        """
        try:
            with open(filename, "rb") as f:
                data = pickle.load(f)
                
                # Handle multiple format versions
                if len(data) == 2:
                    self.ir, self.functions = data
                    self.structs = {}
                    self.classes = {}
                    print(f"IR and functions loaded from {filename} (old format)")
                    return self.ir, self.functions, {}, {}
                elif len(data) == 3:
                    self.ir, self.functions, self.structs = data
                    self.classes = {}
                    print(f"IR, functions, and structs loaded from {filename} (older OOP format)")
                    return self.ir, self.functions, self.structs, {}
                else:
                    self.ir, self.functions, self.structs, self.classes = data
                    print(f"IR, functions, structs, and classes loaded from {filename}")
                    return self.ir, self.functions, self.structs, self.classes
        except Exception as e:
            raise IRError(f"Failed to load data from {filename}: {str(e)}") from e

    def updateJump(self, stmtList, index, pos):
        """
        Update jump targets after inserting an instruction.
        
        Args:
            stmtList (list): List of IR statements
            index (int): Index of the statement to update
            pos (int): Position where a new instruction is inserted
        """
        stmt, tgt = stmtList[index]
        # Don't update the conditional nodes whose
        # loops and targets are above the insertion point
        # since these don't get affected in any way.
        if tgt > 0 and index + tgt > pos:
            newTgt = tgt + 1
            # update curr conditional instruction's target
            stmtList[index] = (stmt, newTgt)
            # update the target instruction's jump value
            # if it is a backedge, else leave it as is.
            backJumpInstr, backJmpTgt = stmtList[index + tgt - 1]
            if backJmpTgt < 0:
                print(f"Loop Target: {backJumpInstr}, {backJmpTgt}")
                stmtList[index + tgt - 1] = (backJumpInstr, backJmpTgt - 1)

    def addInstruction(self, stmtList, inst, pos):
        """
        Add an instruction to the IR at the specified position.
        
        Args:
            stmtList (list): List of IR statements
            inst (ChironAST.Instruction): Instruction to be added
            pos (int): Position in IR List to add the instruction
            
        Raises:
            IRError: If position is invalid or instruction type not supported
        """
        if pos >= len(stmtList):
            raise IRError(f"Position {pos} is past the end of the instruction list (length {len(stmtList)})")

        if isinstance(inst, ChironAST.ConditionCommand):
            print("[Skip] Instruction Type not supported for addition.")
            return
            
        index = 0

        # We must consider the conditional jumps and targets of
        # instructions that appear before the position where the
        # instruction must be added. Other conditional statements
        # will just shift without change of labels since
        # all the jump target numbers are relative.
        while index < pos:
            if isinstance(stmtList[index][0], ChironAST.ConditionCommand):
                # Update the target of this conditional statement and the
                # target statement's target number accordingly.
                self.updateJump(stmtList, index, pos)
            index += 1
            
        # We only allow non-jump statement addition as of now.
        stmtList.insert(pos, (inst, 1))
        print(f"Added instruction {inst} at position {pos}")

    def removeInstruction(self, stmtList, pos):
        """
        Replace an instruction with a no-op.
        
        Args:
            stmtList (list): List of IR statements
            pos (int): Position in IR List to remove the instruction
            
        Raises:
            IRError: If position is invalid or instruction type not supported
        """
        if pos >= len(stmtList):
            raise IRError(f"Position {pos} is past the end of the instruction list (length {len(stmtList)})")

        inst = stmtList[pos][0]
        if isinstance(inst, ChironAST.ConditionCommand):
            print("[Skip] Instruction Type not supported for removal.")
            return

        if isinstance(inst, ChironAST.AssignmentCommand) and "__rep_counter_" in str(inst.lvar):
            print("[Skip] Instruction affecting loop counter.")
            return

        # We only allow non-jump/non-conditional statement removal as of now.
        original = stmtList[pos]
        stmtList[pos] = (ChironAST.NoOpCommand(), 1)
        print(f"Replaced instruction {original[0]} at position {pos} with NoOpCommand")

    def pretty_print(self, irList=None):
        """
        Print the IR in a readable format.
        
        Args:
            irList (list, optional): IR list to print, defaults to self.ir
        """
        ir_to_print = irList if irList is not None else self.ir
        
        if not ir_to_print:
            print("\n========== Empty Chiron IR ==========\n")
            return
            
        print("\n========== Chiron IR ==========\n")
        print("The first label before the opcode name represents the IR index or label")
        print("on the control flow graph for that node.\n")
        print("The number after the opcode name represents the jump offset")
        print("relative to that statement.\n")
        
        for idx, item in enumerate(ir_to_print):
            print(f"[L{idx}]".rjust(5), item[0], f"[{item[1]}]")

    def pretty_print_classes(self):
        """
        Print the class definitions in a readable format.
        """
        if not self.classes:
            print("\nNo class definitions found.\n")
            return
            
        print("\n========== Chiron Classes ==========\n")
        for name, class_def in self.classes.items():
            # Print class header
            extends_str = f" extends {class_def.parent_class}" if class_def.parent_class else ""
            print(f"class {name}{extends_str}")
            
            # Print fields
            if class_def.fields:
                print("  Fields:")
                for field in class_def.fields:
                    modifier = f"{field.access_modifier} " if field.access_modifier else ""
                    print(f"    {modifier}{field.name}")
            
            # Print methods
            if class_def.methods:
                print("  Methods:")
                for method_name, method_def in class_def.methods.items():
                    params_str = ", ".join([str(param) for param in method_def.parameters])
                    print(f"    method {method_name}({params_str})")
                    for idx, (stmt, tgt) in enumerate(method_def.body):
                        print(f"      [{idx}] {stmt} [{tgt}]")
            
            print("\n")

    def pretty_print_structs(self):
        """
        Print the struct definitions in a readable format.
        """
        if not self.structs:
            print("\nNo struct definitions found.\n")
            return
            
        print("\n========== Chiron Structs ==========\n")
        for name, struct_def in self.structs.items():
            fields_str = ", ".join(struct_def.fields)
            print(f"struct {name} [{fields_str}]")
        print("\n")
        
    def pretty_print_functions(self):
        """
        Print the function definitions in a readable format.
        """
        if not self.functions:
            print("\nNo function definitions found.\n")
            return
            
        print("\n========== Chiron Functions ==========\n")
        for name, func_def in self.functions.items():
            params_str = ", ".join([str(param) for param in func_def.parameters])
            print(f"function {name}({params_str})")
            print("  Body:")
            for idx, (stmt, tgt) in enumerate(func_def.body):
                print(f"    [{idx}] {stmt} [{tgt}]")
            print("\n")

    def validate_ir(self):
        """
        Validate the IR for common issues.
        
        Returns:
            bool: True if valid, False otherwise
        """
        if not self.ir:
            print("Warning: Empty IR")
            return False
            
        valid = True
        # Check for unreachable code
        for idx, (stmt, tgt) in enumerate(self.ir):
            if isinstance(stmt, ChironAST.ConditionCommand) and tgt > len(self.ir) - idx:
                print(f"Warning: Condition at [{idx}] has an out-of-bounds target: {tgt}")
                valid = False
                
        # Check for undefined functions, classes, and structs
        function_calls = set()
        method_calls = set()
        struct_instantiations = set()
        class_instantiations = set()
        
        for idx, (stmt, _) in enumerate(self.ir):
            if isinstance(stmt, ChironAST.FunctionCall):
                function_calls.add(stmt.name)
            elif isinstance(stmt, ChironAST.MethodCall):
                # For method calls, we can't verify them statically since the object type is determined at runtime
                pass
            elif isinstance(stmt, ChironAST.AssignmentCommand):
                if isinstance(stmt.rexpr, ChironAST.StructInstantiation):
                    struct_instantiations.add(stmt.rexpr.struct_type)
                elif isinstance(stmt.rexpr, ChironAST.ClassInstantiation):
                    class_instantiations.add(stmt.rexpr.class_type)
                
        # Check for undefined functions
        defined_functions = set(self.functions.keys())
        undefined = function_calls - defined_functions
        if undefined:
            print(f"Warning: Calls to undefined functions: {', '.join(undefined)}")
            valid = False
        
        # Check for undefined structs
        defined_structs = set(self.structs.keys())
        undefined = struct_instantiations - defined_structs
        if undefined:
            print(f"Warning: Instantiations of undefined structs: {', '.join(undefined)}")
            valid = False
        
        # Check for undefined classes
        defined_classes = set(self.classes.keys())
        undefined = class_instantiations - defined_classes
        if undefined:
            print(f"Warning: Instantiations of undefined classes: {', '.join(undefined)}")
            valid = False
        
        # Check for class inheritance cycles
        for class_name, class_def in self.classes.items():
            visited = set()
            current = class_name
            
            while current:
                if current in visited:
                    print(f"Warning: Class inheritance cycle detected involving '{class_name}'")
                    valid = False
                    break
                
                visited.add(current)
                
                # Move to parent class
                class_def = self.classes.get(current)
                if not class_def:
                    break
                
                current = class_def.parent_class
        
        return valid


