#!/usr/bin/python3
# -*- coding: utf-8 -*-
# Abstract syntax tree for ChironLang

class AST:
    def __eq__(self, other):
        if type(self) != type(other):
            return False
        return self.__dict__ == other.__dict__


# --Instruction Classes-----------------------------------------------

class Instruction(AST):
    pass


class AssignmentCommand(Instruction):
    def __init__(self, leftvar, rexpr):
        self.lvar = leftvar
        self.rexpr = rexpr

    def __str__(self):
        return f"{self.lvar} = {self.rexpr}"


class ConditionCommand(Instruction):
    def __init__(self, condition):
        self.cond = condition

    def __str__(self):
        return str(self.cond)


class AssertCommand(Instruction):
    def __init__(self, condition):
        self.cond = condition

    def __str__(self):
        return f"assert {self.cond}"


class MoveCommand(Instruction):
    def __init__(self, motion, expr):
        self.direction = motion
        self.expr = expr

    def __str__(self):
        return f"{self.direction} {self.expr}"


class PenCommand(Instruction):
    def __init__(self, penstat):
        self.status = penstat

    def __str__(self):
        return self.status


class GotoCommand(Instruction):
    def __init__(self, x, y):
        self.xcor = x
        self.ycor = y

    def __str__(self):
        return f"goto {self.xcor} {self.ycor}"


class NoOpCommand(Instruction):
    def __init__(self):
        pass

    def __str__(self):
        return "NOP"


class PauseCommand(Instruction):
    def __init__(self):
        pass

    def __str__(self):
        return "pause"


# --Function-related Classes------------------------------------------

class FunctionDefinition(AST):
    def __init__(self, name, parameters, body):
        self.name = name
        self.parameters = parameters
        self.body = body

    def __str__(self):
        params_str = ", ".join([str(param) for param in self.parameters])
        return f"function {self.name}({params_str}) [...]"
    
    def get_parameter_names(self):
        return [str(param).replace(':', '') for param in self.parameters]


class FunctionCall(Instruction):
    def __init__(self, name, arguments):
        self.name = name
        # Ensure arguments is always a list
        if not isinstance(arguments, list):
            self.arguments = [arguments]
        else:
            self.arguments = arguments

    def __str__(self):
        args_str = ", ".join([str(arg) for arg in self.arguments])
        return f"{self.name}({args_str})"


class ReturnStatement(Instruction):
    def __init__(self, expression=None):
        self.expression = expression

    def __str__(self):
        if self.expression:
            return f"return {self.expression}"
        else:
            return "return"


# --Expression Classes------------------------------------------------

class Expression(AST):
    pass


# --Arithmetic Expressions--------------------------------------------

class ArithExpr(Expression):
    pass


class BinArithOp(ArithExpr):
    def __init__(self, expr1, expr2, opsymbol):
        self.lexpr = expr1
        self.rexpr = expr2
        self.symbol = opsymbol

    def __str__(self):
        return f"({self.lexpr} {self.symbol} {self.rexpr})"


class UnaryArithOp(ArithExpr):
    def __init__(self, expr1, opsymbol):
        self.expr = expr1
        self.symbol = opsymbol

    def __str__(self):
        return f"{self.symbol}{self.expr}"


class UMinus(UnaryArithOp):
    def __init__(self, lexpr):
        super().__init__(lexpr, "-")


class Sum(BinArithOp):
    def __init__(self, lexpr, rexpr):
        super().__init__(lexpr, rexpr, "+")


class Diff(BinArithOp):
    def __init__(self, lexpr, rexpr):
        super().__init__(lexpr, rexpr, "-")


class Mult(BinArithOp):
    def __init__(self, lexpr, rexpr):
        super().__init__(lexpr, rexpr, "*")


class Div(BinArithOp):
    def __init__(self, lexpr, rexpr):
        super().__init__(lexpr, rexpr, "/")


# --Boolean Expressions-----------------------------------------------

class BoolExpr(Expression):
    pass


class BinCondOp(BoolExpr):
    def __init__(self, expr1, expr2, opsymbol):
        self.lexpr = expr1
        self.rexpr = expr2
        self.symbol = opsymbol

    def __str__(self):
        return f"({self.lexpr} {self.symbol} {self.rexpr})"


class AND(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, "and")


class OR(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, "or")


class LT(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, "<")


class GT(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, ">")


class LTE(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, "<=")


class GTE(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, ">=")


class EQ(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, "==")


class NEQ(BinCondOp):
    def __init__(self, expr1, expr2):
        super().__init__(expr1, expr2, "!=")


class NOT(BoolExpr):
    def __init__(self, uexpr):
        self.expr = uexpr
        self.symbol = "not"

    def __str__(self):
        return f"{self.symbol} {self.expr}"


class PenStatus(BoolExpr):
    def __init__(self):
        pass

    def __str__(self):
        return "pendown?"


class BoolTrue(BoolExpr):
    def __init__(self):
        pass

    def __str__(self):
        return "True"


class BoolFalse(BoolExpr):
    def __init__(self):
        pass

    def __str__(self):
        return "False"


# --Value Classes----------------------------------------------------

class Value(Expression):
    pass

class Num(Value):
    def __init__(self, v):
        self.val = int(v)

    def __str__(self):
        return str(self.val)


class Var(Value):
    def __init__(self, vname):
        self.varname = vname

    def __str__(self):
        return self.varname

# --Struct-related Classes------------------------------------------

class StructDefinition(AST):
    """Represents a struct definition with a name and list of fields."""
    def __init__(self, name, fields):
        self.name = name
        self.fields = fields  # List of field names (strings)

    def __str__(self):
        fields_str = ", ".join(self.fields)
        return f"struct {self.name} [{fields_str}]"

class ObjectValue(Value):
    """Base class for all object values (structs and classes)."""
    def __init__(self, obj_type, fields=None):
        self.obj_type = obj_type      # Name of the object type (struct or class)
        self.fields = fields or {}    # Dictionary mapping field names to values
    
    def __str__(self):
        fields_str = ", ".join([f"{k}={v}" for k, v in self.fields.items()])
        return f"{self.obj_type}[{fields_str}]"
    
    def _check_field_access(self, field_name, from_class=None, for_write=False):
        """
        Check if a field exists and can be accessed.
        
        Args:
            field_name (str): Name of the field to check
            from_class (str, optional): Class context for access control checks
            for_write (bool): Whether this is for a write operation
            
        Returns:
            bool: True if the field exists and can be accessed
            
        Raises:
            AttributeError: If the field doesn't exist or access is denied
        """
        raise NotImplementedError("_check_field_access must be implemented by subclasses")
    
    def get_field(self, field_name, from_class=None):
        """
        Get the value of a field with access control.
        
        Args:
            field_name (str): Name of the field to get
            from_class (str, optional): Class context for access control checks
        """
        # Check access permissions
        self._check_field_access(field_name, from_class, for_write=False)
        return self.fields[field_name]
    
    def set_field(self, field_name, value, from_class=None):
        """
        Set the value of a field with access control.
        
        Args:
            field_name (str): Name of the field to set
            value: Value to assign to the field
            from_class (str, optional): Class context for access control checks
        """
        # Check access permissions
        is_new_field = field_name not in self.fields
        self._check_field_access(field_name, from_class, for_write=True)
        
        # Set the field value
        self.fields[field_name] = value
        
        # Debug output for structs (classes will override this)
        if is_new_field:
            print(f"DEBUG set_field: Created new field {field_name}={value}")
        else:
            print(f"DEBUG set_field: Updated field {field_name}={value}, object now has fields {self.fields}")
    
    def get_field_names(self):
        """Get the list of field names for this object type."""
        return list(self.fields.keys())

class StructValue(ObjectValue):
    """Represents a struct instance in memory."""
    def __init__(self, struct_type, fields=None):
        super().__init__(struct_type, fields)
        self.struct_type = struct_type  # For backward compatibility
    
    def _check_field_access(self, field_name, from_class=None, for_write=False):
        """
        Check if a field exists and can be accessed.
        
        Args:
            field_name (str): Name of the field to check
            from_class (str, optional): Class context for access control checks
            for_write (bool): Whether this is for a write operation
            
        Returns:
            bool: True if the field exists and can be accessed
            
        Raises:
            AttributeError: If the field doesn't exist or access is denied
        """
        # If the field exists, check access permissions
        if field_name in self.fields:
            # For existing fields, basic struct fields are always accessible
            # (More complex access control would be implemented in subclasses)
            return True
            
        # Field doesn't exist - only allow creating new fields from the owning class
        if for_write and from_class == self.obj_type:
            return True
            
        # Field doesn't exist and can't be created
        raise AttributeError(f"Object of struct '{self.obj_type}' has no field '{field_name}'")
    
    def set_field(self, field_name, value, from_class=None):
        """
        Set the value of a field with access control.
        
        Args:
            field_name (str): Name of the field to set
            value: Value to assign to the field
            from_class (str, optional): Class context for access control checks
        """
        print(f"DEBUG set_field: struct={self.obj_type}, field={field_name}, value={value}")
        super().set_field(field_name, value, from_class)

class StructInstantiation(Expression):
    """Expression for creating a new struct instance."""
    def __init__(self, struct_type, field_values=None):
        self.struct_type = struct_type    # Name of the struct type
        self.field_values = field_values or []  # List of expressions for field values

    def __str__(self):
        values_str = ", ".join([str(val) for val in self.field_values])
        return f"new {self.struct_type}({values_str})"

class FieldAccess(Expression):
    """Expression for accessing a field of a struct or class."""
    def __init__(self, obj_expr, field_name):
        self.obj_expr = obj_expr      # Expression that evaluates to an object
        self.field_name = field_name  # Field name (string)

    def __str__(self):
        return f"{self.obj_expr}.{self.field_name}"

# --Class-related Classes------------------------------------------

class ClassDefinition(AST):
    """Represents a class definition with a name, optional parent class, and list of fields and methods."""
    def __init__(self, name, parent_class=None, fields=None, methods=None):
        self.name = name
        self.parent_class = parent_class  # Name of the parent class (or None)
        self.fields = fields or []        # List of field declarations (FieldDeclaration objects)
        self.methods = methods or {}      # Dictionary mapping method names to MethodDefinition objects

    def __str__(self):
        extends_str = f" extends {self.parent_class}" if self.parent_class else ""
        return f"class {self.name}{extends_str} [...]"
    
    def get_field_names(self):
        """Get the list of field names for this class."""
        return [field.name for field in self.fields]
    
    def get_method_names(self):
        """Get the list of method names for this class."""
        return list(self.methods.keys())


class FieldDeclaration(AST):
    """Represents a field declaration in a class."""
    def __init__(self, name, access_modifier=None):
        self.name = name
        self.access_modifier = access_modifier  # 'public', 'private', or None

    def __str__(self):
        modifier = f"{self.access_modifier} " if self.access_modifier else ""
        return f"{modifier}{self.name}"
    
    def is_public(self):
        """Check if this field is public."""
        # Fields are public by default if no access modifier is specified
        return self.access_modifier != "private"


class MethodDefinition(AST):
    """Represents a method definition in a class."""
    def __init__(self, name, parameters, body, access_modifier=None, is_override=False):
        self.name = name
        self.parameters = parameters  # List of parameter variables
        self.body = body              # List of instructions
        self.access_modifier = access_modifier  # 'public', 'private', or None (public by default)
        self.is_override = is_override  # Flag to indicate if this method overrides a parent method

    def __str__(self):
        modifier = f"{self.access_modifier} " if self.access_modifier else ""
        override = "override " if self.is_override else ""
        params_str = ", ".join([str(param) for param in self.parameters])
        return f"{modifier}{override}method {self.name}({params_str}) [...]"
    
    def get_parameter_names(self):
        """Get the list of parameter names for this method."""
        return [str(param).replace(':', '') for param in self.parameters]
    
    def is_public(self):
        """Check if this method is public."""
        # Methods are public by default if no access modifier is specified
        return self.access_modifier != "private"


class ClassValue(ObjectValue):
    """Represents a class instance (object) in memory."""
    def __init__(self, class_type, fields=None):
        super().__init__(class_type, fields)
        self.class_type = class_type  # For backward compatibility
    
    def _check_field_access(self, field_name, from_class=None, for_write=False):
        """
        Check if a field exists and can be accessed.
        
        Args:
            field_name (str): Name of the field to check
            from_class (str, optional): Class context for access control checks
            for_write (bool): Whether this is for a write operation
            
        Returns:
            bool: True if the field exists and can be accessed
            
        Raises:
            AttributeError: If the field doesn't exist or access is denied
        """
        # If the field exists, just check basic existence
        # More complex access control is implemented in the interpreter
        if field_name in self.fields:
            return True
            
        # Field doesn't exist
        raise AttributeError(f"Object of class '{self.class_type}' has no field '{field_name}'")
    
    # get_field is inherited from ObjectValue
    
    # set_field is inherited from ObjectValue


class ClassInstantiation(Expression):
    """Expression for creating a new class instance."""
    def __init__(self, class_type, arguments=None):
        self.class_type = class_type        # Name of the class type
        self.arguments = arguments or []    # List of expressions for constructor arguments

    def __str__(self):
        args_str = ", ".join([str(arg) for arg in self.arguments])
        return f"new {self.class_type}({args_str})"


class MethodCall(Instruction, Expression):
    """Represents a method call, which can function as both an instruction and an expression."""
    def __init__(self, obj_expr, method_name, arguments=None):
        self.obj_expr = obj_expr            # Expression that evaluates to an object
        self.method_name = method_name      # Method name (string)
        self.arguments = arguments or []    # List of expressions for method arguments

    def __str__(self):
        args_str = ", ".join([str(arg) for arg in self.arguments])
        return f"{self.obj_expr}.{self.method_name}({args_str})"


class ThisReference(Value):
    """Reference to the current object within a method."""
    def __init__(self):
        pass

    def __str__(self):
        return "this"


class SuperReference(Value):
    """Reference to the parent class of the current object within a method."""
    def __init__(self):
        pass

    def __str__(self):
        return "super"

class SuperProxy(Value):
    """
    Proxy object that redirects method calls to parent class methods.
    Used for implementing the 'super' keyword.
    """
    def __init__(self, obj, current_class):
        self.obj = obj                  # The actual object instance
        self.current_class = current_class  # The class from which super was called
        
    def __str__(self):
        return f"super<{self.current_class}>"
