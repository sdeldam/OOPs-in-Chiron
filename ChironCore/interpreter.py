from ChironAST import ChironAST
from ChironHooks import Chironhooks
import ActivationRecord
import turtle

Release = "Chiron v6.0"


class Interpreter:
    """Base interpreter class with abstract methods."""
    # Turtle program should not contain variable with names "ir", "pc", "t_screen"
    ir = None
    pc = None
    t_screen = None
    trtl = None

    def __init__(self, irHandler, params):
        self.ir = irHandler.ir
        self.cfg = irHandler.cfg
        self.pc = 0
        self.t_screen = turtle.getscreen()
        self.trtl = turtle.Turtle()
        self.trtl.shape("turtle")
        self.trtl.color("blue", "yellow")
        self.trtl.fillcolor("green")
        self.trtl.begin_fill()
        self.trtl.pensize(4)
        self.trtl.speed(1) # TODO: Make it user friendly

        if params is not None:
            self.args = params
        else:
            self.args = None

        turtle.title(Release)
        turtle.bgcolor("white")
        turtle.hideturtle()

    def handleAssignment(self, stmt, tgt):
        raise NotImplementedError('Assignments are not handled!')

    def handleCondition(self, stmt, tgt):
        raise NotImplementedError('Conditions are not handled!')

    def handleMove(self, stmt, tgt):
        raise NotImplementedError('Moves are not handled!')

    def handlePen(self, stmt, tgt):
        raise NotImplementedError('Pens are not handled!')

    def handleGotoCommand(self, stmt, tgt):
        raise NotImplementedError('Gotos are not handled!')

    def handleNoOpCommand(self, stmt, tgt):
        raise NotImplementedError('No-Ops are not handled!')

    def handlePauseCommand(self, stmt, tgt):
        raise NotImplementedError('Pause commands are not handled!')
        
    def handleFunctionCall(self, stmt, tgt):
        raise NotImplementedError('Function calls are not handled!')
        
    def handleReturnStatement(self, stmt, tgt):
        raise NotImplementedError('Return statements are not handled!')

    def sanityCheck(self, irInstr):
        stmt, tgt = irInstr
        # if not a condition command, rel. jump can't be anything but 1
        if not isinstance(stmt, (ChironAST.ConditionCommand, ChironAST.ReturnStatement)):
            if tgt != 1:
                raise ValueError("Improper relative jump for non-conditional instruction", str(stmt), tgt)
    
    def interpret(self):
        pass

    def initProgramContext(self, params):
        pass

class ExpressionEvaluator:
    """Evaluates ChironAST expressions without using eval()."""
    def __init__(self, interpreter):
        self.interpreter = interpreter
        # Map operators to their Python functions
        self.binary_ops = {
            '+': lambda a, b: a + b,  # Sum
            '-': lambda a, b: a - b,  # Diff
            '*': lambda a, b: a * b,  # Mult
            '/': lambda a, b: a / b if b != 0 else ValueError("Division by zero")  # Div
        }
        self.unary_ops = {
            '-': lambda a: -a,  # UMinus
        }
    
    def evaluate(self, expr):
        """Evaluate any expression type by dispatching to the appropriate method."""
        if expr is None:
            return None
            
        # Generic handlers for binary and unary arithmetic operations
        if isinstance(expr, ChironAST.BinArithOp):
            return self.evaluate_BinaryArithOp(expr)
        elif isinstance(expr, ChironAST.UnaryArithOp):
            return self.evaluate_UnaryArithOp(expr)
            
        # For other types, use specific handlers
        method_name = f"evaluate_{expr.__class__.__name__}"
        if hasattr(self, method_name):
            return getattr(self, method_name)(expr)
        else:
            raise ValueError(f"Cannot evaluate expression of type {expr.__class__.__name__}")
    
    def evaluate_BinaryArithOp(self, expr):
        """Generic handler for binary arithmetic operations."""
        left = self.evaluate(expr.lexpr)
        right = self.evaluate(expr.rexpr)
        
        if expr.symbol in self.binary_ops:
            return self.binary_ops[expr.symbol](left, right)
        else:
            raise ValueError(f"Unknown binary operator: {expr.symbol}")
    
    def evaluate_UnaryArithOp(self, expr):
        """Generic handler for unary arithmetic operations."""
        value = self.evaluate(expr.expr)
        
        if expr.symbol in self.unary_ops:
            return self.unary_ops[expr.symbol](value)
        else:
            raise ValueError(f"Unknown unary operator: {expr.symbol}")
    
    def evaluate_Num(self, expr):
        """Evaluate a numeric literal."""
        return expr.val
    
    def evaluate_Var(self, expr):
        """Evaluate a variable reference."""
        var_name = str(expr.varname).replace(':', '')
        return self.interpreter.get_var(var_name)
    
    # These methods are kept for backward compatibility and clarity,
    # but they now delegate to the generic handlers
    def evaluate_Sum(self, expr):
        return self.evaluate_BinaryArithOp(expr)
    
    def evaluate_Diff(self, expr):
        return self.evaluate_BinaryArithOp(expr)
    
    def evaluate_Mult(self, expr):
        return self.evaluate_BinaryArithOp(expr)
    
    def evaluate_Div(self, expr):
        return self.evaluate_BinaryArithOp(expr)
    
    def evaluate_UMinus(self, expr):
        return self.evaluate_UnaryArithOp(expr)
    
    def evaluate_FunctionCall(self, expr):
        """Evaluate a function call expression."""
        # Execute the function and get its return value
        return self.interpreter.execute_function(expr.name, expr.arguments)
        
    def evaluate_MethodCall(self, expr):
        """Evaluate a method call expression (obj.method())."""
        # Evaluate the object expression
        obj = self.evaluate(expr.obj_expr)
        
        # Get the current class context (if any)
        calling_class_context = None
        if self.interpreter.current_record:
            calling_class_context = self.interpreter.current_record.class_context
        
        # Special handling for SuperProxy objects
        if isinstance(obj, ChironAST.SuperProxy):
            return self.interpreter.execute_method(obj, expr.method_name, expr.arguments)
        
        # Verify that the object is a class instance
        if not isinstance(obj, (ChironAST.ClassValue, ChironAST.StructValue)):
            raise TypeError(f"Cannot call method '{expr.method_name}' on non-object value")
        
        # If it's a struct, convert it to a method call
        if isinstance(obj, ChironAST.StructValue):
            # For now, structs don't have methods
            raise AttributeError(f"Struct '{obj.struct_type}' has no method '{expr.method_name}'")
        
        # For classes, get the class definition
        if obj.class_type not in self.interpreter.classes:
            raise ValueError(f"Unknown class type: {obj.class_type}")
        
        class_def = self.interpreter.classes[obj.class_type]
        
        # Execute the method and return its result
        return self.interpreter.execute_method(obj, expr.method_name, expr.arguments)

    def evaluate_StructInstantiation(self, expr):
        """Evaluate a struct instantiation expression."""
        # Check if the struct type exists
        if expr.struct_type not in self.interpreter.structs:
            raise ValueError(f"Undefined struct type: {expr.struct_type}")
        
        struct_def = self.interpreter.structs[expr.struct_type]
        
        # Evaluate the field values
        field_values = [self.evaluate(arg) for arg in expr.field_values]
        
        # Check if the number of provided values matches the number of fields
        if len(field_values) != len(struct_def.fields):
            raise ValueError(f"Struct '{expr.struct_type}' requires {len(struct_def.fields)} fields, but got {len(field_values)}")
        
        # Create a new struct instance with field values
        fields = {field: value for field, value in zip(struct_def.fields, field_values)}
        return ChironAST.StructValue(expr.struct_type, fields)
    
    def evaluate_FieldAccess(self, expr):
        """Evaluate a field access expression (obj.field) with access control."""
        # Evaluate the object expression
        obj = self.evaluate(expr.obj_expr)
        print(f"DEBUG evaluate_FieldAccess: obj={obj}, type={type(obj)}, field={expr.field_name}")
        
        # Get the current class context from the activation record
        class_context = None
        if self.interpreter.current_record:
            class_context = self.interpreter.current_record.class_context
        
        # Check if the object is a struct or class
        if isinstance(obj, ChironAST.StructValue):
            # Struct fields are always public
            return obj.get_field(expr.field_name)
        elif isinstance(obj, ChironAST.ClassValue):
            # For classes, we need to check access control
            
            # Get the class definition
            if obj.class_type not in self.interpreter.classes:
                raise ValueError(f"Unknown class type: {obj.class_type}")
                
            class_def = self.interpreter.classes[obj.class_type]
            
            # Find the field declaration to check its access modifier
            field_decl = None
            current_class = class_def
            
            # Look for the field in the class hierarchy
            while current_class and not field_decl:
                # Check if the field is defined in this class
                for field in current_class.fields:
                    if field.name == expr.field_name:
                        field_decl = field
                        break
                        
                # If not found, look in the parent class
                if not field_decl and current_class.parent_class:
                    if current_class.parent_class in self.interpreter.classes:
                        current_class = self.interpreter.classes[current_class.parent_class]
                    else:
                        current_class = None
                else:
                    break
            
            if not field_decl:
                raise AttributeError(f"Class '{obj.class_type}' has no field '{expr.field_name}'")
            
            # Check access control
            if field_decl.access_modifier == "private":
                # Private fields can only be accessed from methods of the same class
                if class_context != current_class.name:
                    raise AttributeError(f"Cannot access private field '{expr.field_name}' of class '{current_class.name}' from '{class_context}'")
            
            # Access is allowed, get the field value
            return obj.get_field(expr.field_name, class_context)
        else:
            raise TypeError(f"Cannot access field '{expr.field_name}' on non-object value")

    def evaluate_ThisReference(self, expr):
        """Evaluate a 'this' reference within a method."""
        # Get the current 'this' object from the activation record
        if not self.interpreter.current_record or not self.interpreter.current_record.this_object:
            raise ValueError("'this' reference used outside of a method context")
        
        return self.interpreter.current_record.this_object
    
    def evaluate_SuperReference(self, expr):
        """Evaluate a 'super' reference within a method."""
        # Get the current 'this' object and class context from the activation record
        if not self.interpreter.current_record or not self.interpreter.current_record.this_object:
            raise ValueError("'super' reference used outside of a method context")
        
        obj = self.interpreter.current_record.this_object
        class_context = self.interpreter.current_record.class_context
        
        if not class_context:
            raise ValueError("'super' reference used outside of a class context")
            
        # Get the class definition
        if obj.class_type not in self.interpreter.classes:
            raise ValueError(f"Unknown class type: {obj.class_type}")
            
        class_def = self.interpreter.classes[obj.class_type]
        
        # Check if the class has a parent
        if not class_def.parent_class:
            raise ValueError(f"Class '{obj.class_type}' has no parent class for 'super' reference")
            
        # Return a SuperProxy object that will redirect method calls to the parent class
        return ChironAST.SuperProxy(obj, class_context)
    
    def evaluate_ClassInstantiation(self, expr):
        """Evaluate a class instantiation expression."""
        # Check if the class type exists
        if expr.class_type not in self.interpreter.classes:
            raise ValueError(f"Undefined class type: {expr.class_type}")
        
        class_def = self.interpreter.classes[expr.class_type]
        
        # Evaluate constructor arguments
        arg_values = [self.evaluate(arg) for arg in expr.arguments]
        
        # Create a new class instance with empty fields
        obj = ChironAST.ClassValue(expr.class_type, {})
        
        # Initialize fields defined in the class
        for field_decl in class_def.fields:
            obj.fields[field_decl.name] = None  # Default value
        
        # Initialize fields from parent classes
        parent_class_name = class_def.parent_class
        while parent_class_name and parent_class_name in self.interpreter.classes:
            parent_class = self.interpreter.classes[parent_class_name]
            for field_decl in parent_class.fields:
                if field_decl.name not in obj.fields:  # Don't override child class fields
                    obj.fields[field_decl.name] = None
            parent_class_name = parent_class.parent_class
        
        # Call constructor if it exists
        if "constructor" in class_def.methods:
            # Save current activation record
            saved_record = self.interpreter.current_record
            
            # Create activation record for constructor
            constructor_record = ActivationRecord.ActivationRecord(
                function_name=f"{expr.class_type}.constructor",
                parent=saved_record
            )
            constructor_record.set_this_object(obj)
            constructor_record.set_class_context(expr.class_type)
            
            # Push record to stack
            self.interpreter.activation_records.append(constructor_record)
            self.interpreter.current_record = constructor_record
            
            # Bind arguments to constructor parameters
            constructor_def = class_def.methods["constructor"]
            if len(arg_values) != len(constructor_def.parameters):
                raise ValueError(f"Constructor for '{expr.class_type}' called with {len(arg_values)} arguments, but requires {len(constructor_def.parameters)}")
            
            for i, param in enumerate(constructor_def.parameters):
                param_name = str(param).replace(':', '')
                constructor_record.set(param_name, arg_values[i])
            
            # Execute constructor body
            pc = 0
            while pc < len(constructor_def.body):
                stmt, tgt = constructor_def.body[pc]
                
                # Skip return statements in constructor
                if isinstance(stmt, ChironAST.ReturnStatement):
                    break
                
                # Handle assignment statements
                if isinstance(stmt, ChironAST.AssignmentCommand):
                    if isinstance(stmt.lvar, ChironAST.FieldAccess):
                        # Field assignment
                        field_obj = self.evaluate(stmt.lvar.obj_expr)
                        rhs_value = self.evaluate(stmt.rexpr)
                        
                        if isinstance(field_obj, ChironAST.ClassValue):
                            field_obj.set_field(stmt.lvar.field_name, rhs_value, expr.class_type)
                        else:
                            raise TypeError(f"Cannot access field '{stmt.lvar.field_name}' on non-object value")
                    else:
                        # Local variable assignment
                        lhs = str(stmt.lvar).replace(":", "")
                        rhs_value = self.evaluate(stmt.rexpr)
                        constructor_record.set(lhs, rhs_value)
                elif isinstance(stmt, ChironAST.ConditionCommand):
                    # Handle conditional statements
                    condition_result = self.interpreter.evaluate_condition(stmt.cond)
                    pc += 1 if condition_result else tgt
                    continue  # Skip the normal PC increment
                elif isinstance(stmt, ChironAST.MethodCall):
                    # Handle method calls in constructor
                    method_obj = self.evaluate(stmt.obj_expr)
                    method_args = [self.evaluate(arg) for arg in stmt.arguments]
                    self.interpreter.execute_method(method_obj, stmt.method_name, method_args)
                
                # Move to next instruction
                pc += tgt
            
            # Restore activation record
            self.interpreter.activation_records.pop()
            self.interpreter.current_record = saved_record
        
        return obj

class ConditionEvaluator:
    """Evaluates ChironAST condition expressions without using eval()."""
    def __init__(self, interpreter):
        self.interpreter = interpreter
        self.expr_evaluator = ExpressionEvaluator(interpreter)
        
        # Map comparison operators to their Python functions
        self.compare_ops = {
            '<': lambda a, b: a < b,    # LT
            '>': lambda a, b: a > b,    # GT
            '<=': lambda a, b: a <= b,  # LTE
            '>=': lambda a, b: a >= b,  # GTE
            '==': lambda a, b: a == b,  # EQ
            '!=': lambda a, b: a != b   # NEQ
        }
        
        # Map logical operators to their functions (with special handling for short-circuit)
        self.logical_ops = {
            'and': self.evaluate_AND,  # Special handling for short-circuit
            'or': self.evaluate_OR,    # Special handling for short-circuit
            'not': self.evaluate_NOT   # Unary operator
        }
    
    def evaluate(self, cond):
        """Evaluate any condition type by dispatching to the appropriate method."""
        # Generic handler for binary comparison operations
        if isinstance(cond, ChironAST.BinCondOp) and cond.symbol in self.compare_ops:
            return self.evaluate_ComparisonOp(cond)
        
        method_name = f"evaluate_{cond.__class__.__name__}"
        if hasattr(self, method_name):
            return getattr(self, method_name)(cond)
        else:
            raise ValueError(f"Cannot evaluate condition of type {cond.__class__.__name__}")
    
    def evaluate_ComparisonOp(self, cond):
        """Generic handler for comparison operations."""
        left = self.expr_evaluator.evaluate(cond.lexpr)
        right = self.expr_evaluator.evaluate(cond.rexpr)
        return self.compare_ops[cond.symbol](left, right)
    
    def evaluate_BoolTrue(self, cond):
        return True
    
    def evaluate_BoolFalse(self, cond):
        return False
    
    def evaluate_PenStatus(self, cond):
        return self.interpreter.trtl.isdown()
    
    def evaluate_AND(self, cond):
        left = self.evaluate(cond.lexpr)
        # Short-circuit evaluation
        if not left:
            return False
        return self.evaluate(cond.rexpr)
    
    def evaluate_OR(self, cond):
        left = self.evaluate(cond.lexpr)
        # Short-circuit evaluation
        if left:
            return True
        return self.evaluate(cond.rexpr)
    
    def evaluate_NOT(self, cond):
        return not self.evaluate(cond.expr)
    
    # These methods are kept for backward compatibility and clarity,
    # but they now delegate to the generic handlers
    def evaluate_LT(self, cond):
        return self.evaluate_ComparisonOp(cond)
    
    def evaluate_GT(self, cond):
        return self.evaluate_ComparisonOp(cond)
    
    def evaluate_LTE(self, cond):
        return self.evaluate_ComparisonOp(cond)
    
    def evaluate_GTE(self, cond):
        return self.evaluate_ComparisonOp(cond)
    
    def evaluate_EQ(self, cond):
        return self.evaluate_ComparisonOp(cond)
    
    def evaluate_NEQ(self, cond):
        return self.evaluate_ComparisonOp(cond)

class ConcreteInterpreter(Interpreter):
    """Concrete implementation of the Chiron interpreter."""
    
    def __init__(self, irHandler, params):
        super().__init__(irHandler, params)
        
        # Function-related state
        self.functions = {}  # Dictionary to store function definitions
        self.function_contexts = []  # Stack of function contexts
        
        # OOP-related state
        self.structs = {}    # Dictionary to store struct definitions
        self.classes = {}    # Dictionary to store class definitions
        
        # Create global activation record
        self.global_record = ActivationRecord.ActivationRecord(function_name="global")
        self.activation_records = [self.global_record]
        self.current_record = self.global_record
        
        # Expression and condition evaluators
        self.expr_evaluator = ExpressionEvaluator(self)
        self.cond_evaluator = ConditionEvaluator(self)
        
        # Hooks
        if self.args is not None and hasattr(self.args, 'hooks') and self.args.hooks:
            self.chironhook = Chironhooks.ConcreteChironHooks()
        
        # Load definitions from irHandler
        if hasattr(irHandler, 'functions'):
            self.functions = irHandler.functions
        else:
            self.functions = {}
            
        if hasattr(irHandler, 'structs'):
            self.structs = irHandler.structs
        else:
            self.structs = {}
            
        if hasattr(irHandler, 'classes'):
            self.classes = irHandler.classes
        else:
            self.classes = {}

    # Helper methods for activation record management
    def get_var(self, var_name):
        """Get a variable value from the current activation record."""
        if self.current_record:
            try:
                value = self.current_record.get(var_name)
                print(f"Retrieved variable '{var_name}' = {value} from {self.current_record.function_name}")
                return value
            except AttributeError as e:
                # Print the detailed error
                print(f"Variable '{var_name}' not found in activation record chain")
                # Print details of all activation records for debugging
                print("Active activation records:")
                for i, record in enumerate(self.activation_records):
                    print(f"  [{i}] {record.function_name}: {record.locals}")
                return 0
        else:
            print("Warning: No active activation record, using default value 0")
            return 0

    def set_var(self, var_name, value):
        """Set a variable value in the current activation record."""
        print(f"DEBUG set_var: var_name={var_name}, value={value}, type={type(value)}")
        if self.current_record:
            self.current_record.set(var_name, value)
            print(f"Set variable '{var_name}' = {value} in {self.current_record.function_name}")
        else:
            print(f"Warning: No active activation record, couldn't set '{var_name}' = {value}")

    def push_activation_record(self, func_name):
        """Push a new activation record onto the stack."""
        new_record = ActivationRecord.ActivationRecord(function_name=func_name, parent=self.current_record)
        self.activation_records.append(new_record)
        self.current_record = new_record
        return new_record
    
    def pop_activation_record(self):
        """Pop the current activation record from the stack."""
        if len(self.activation_records) > 1:  # Keep at least the global record
            old_record = self.activation_records.pop()
            self.current_record = self.activation_records[-1]
            return old_record
        return None
    
    def evaluate_expression(self, expr):
        """Evaluate an expression using the expression evaluator."""
        try:
            result = self.expr_evaluator.evaluate(expr)
            return result
        except Exception as e:
            print(f"Error evaluating expression {expr}: {e}")
            # For debugging: print current activation record state
            if self.current_record:
                print(f"Current activation record: {self.current_record}")
                print(f"Local variables: {self.current_record.locals}")
            raise
    
    def evaluate_condition(self, cond):
        """Evaluate a condition using the condition evaluator."""
        return self.cond_evaluator.evaluate(cond)
    
    def interpret(self):
        """Main interpretation loop."""
        # Check if we've reached the end of the program
        if self.pc >= len(self.ir):
            # End of program
            self.trtl.write("End, Press ESC", font=("Arial", 15, "bold"))
            if self.args is not None and self.args.hooks:
                self.chironhook.ChironEndHook(self)
            return True
        
        # Execute next instruction in the main program
        print(f"Program counter: {self.pc}")
        stmt, tgt = self.ir[self.pc]
        print(f"{stmt}, {stmt.__class__.__name__}, {tgt}")
        
        self.sanityCheck(self.ir[self.pc])
        
        # Dispatch to appropriate handler
        if isinstance(stmt, ChironAST.AssignmentCommand):
            ntgt = self.handleAssignment(stmt, tgt)
        elif isinstance(stmt, ChironAST.ConditionCommand):
            ntgt = self.handleCondition(stmt, tgt)
        elif isinstance(stmt, ChironAST.MoveCommand):
            ntgt = self.handleMove(stmt, tgt)
        elif isinstance(stmt, ChironAST.PenCommand):
            ntgt = self.handlePen(stmt, tgt)
        elif isinstance(stmt, ChironAST.GotoCommand):
            ntgt = self.handleGotoCommand(stmt, tgt)
        elif isinstance(stmt, ChironAST.NoOpCommand):
            ntgt = self.handleNoOpCommand(stmt, tgt)
        elif isinstance(stmt, ChironAST.PauseCommand):
            ntgt = self.handlePauseCommand(stmt, tgt)
        elif isinstance(stmt, ChironAST.FunctionCall):
            ntgt = self.handleFunctionCall(stmt, tgt)
        elif isinstance(stmt, ChironAST.MethodCall):
            ntgt = self.handleMethodCall(stmt, tgt)
        elif isinstance(stmt, ChironAST.ReturnStatement):
            # This should not happen in the main program, but handle it to be safe
            print("Warning: Return statement outside of function")
            ntgt = 1
        else:
            raise NotImplementedError(f"Unknown instruction: {type(stmt)}, {stmt}")
        
        # Update program counter
        self.pc += ntgt
        return False
    
    def initProgramContext(self, params):
        """Initialize the program with starting parameters."""
        # Setup graphics
        if self.args is not None and self.args.hooks:
            self.chironhook.ChironStartHook(self)
        self.trtl.write("Start", font=("Arial", 15, "bold"))
        
        # Initialize global variables in global activation record
        if params:
            for key, val in params.items():
                var = key.replace(":", "")
                self.global_record.set(var, val)
        
        # Make sure we're using the global record
        self.current_record = self.global_record
        
        # Add all activation records to a debug list for inspection
        print("Initial activation records:")
        for i, record in enumerate(self.activation_records):
            print(f"  [{i}] {record.function_name}: {record.locals}")

    def handleAssignment(self, stmt, tgt):
        """Handle assignment statements, including field assignments with access control."""
        print("  Assignment Statement")
        
        # Handle field assignment: obj.field = value
        if isinstance(stmt.lvar, ChironAST.FieldAccess):
            print(f"DEBUG handleAssignment: Field access assignment")
            
            # Get the variable name if the object expression is a variable
            var_name = None
            if isinstance(stmt.lvar.obj_expr, ChironAST.Var):
                var_name = str(stmt.lvar.obj_expr).replace(':', '')
                print(f"DEBUG handleAssignment: Field access for variable {var_name}")
            
            # Evaluate the object expression
            obj = self.evaluate_expression(stmt.lvar.obj_expr)
            print(f"DEBUG handleAssignment: Object evaluated to {obj}")
            
            # Evaluate the right-hand side expression
            rhs_value = self.evaluate_expression(stmt.rexpr)
            print(f"DEBUG handleAssignment: RHS evaluated to {rhs_value}")
            
            # Get the current class context from the activation record
            class_context = None
            if self.current_record:
                class_context = self.current_record.class_context
            
            # Check if the object is a struct or class
            if isinstance(obj, ChironAST.StructValue):
                # Struct fields are always public
                print(f"DEBUG handleAssignment: Setting field {stmt.lvar.field_name} on struct {obj.struct_type}")
                obj.set_field(stmt.lvar.field_name, rhs_value)
                
                # If this is a variable, update it in the activation record
                if var_name:
                    print(f"DEBUG handleAssignment: Updating variable {var_name} with modified struct {obj}")
                    self.set_var(var_name, obj)
            elif isinstance(obj, ChironAST.ClassValue):
                # For classes, we need to check access control
                
                # Get the class definition
                if obj.class_type not in self.classes:
                    raise ValueError(f"Unknown class type: {obj.class_type}")
                    
                class_def = self.classes[obj.class_type]
                
                # Find the field declaration to check its access modifier
                field_decl = None
                current_class = class_def
                owning_class = None
                
                # Look for the field in the class hierarchy
                while current_class and not field_decl:
                    # Check if the field is defined in this class
                    for field in current_class.fields:
                        if field.name == stmt.lvar.field_name:
                            field_decl = field
                            owning_class = current_class.name
                            break
                            
                    # If not found, look in the parent class
                    if not field_decl and current_class.parent_class:
                        if current_class.parent_class in self.classes:
                            current_class = self.classes[current_class.parent_class]
                        else:
                            current_class = None
                    else:
                        break
                
                # Check access control for existing fields
                if field_decl:
                    if field_decl.access_modifier == "private":
                        # Private fields can only be accessed from methods of the same class
                        if class_context != owning_class:
                            raise AttributeError(f"Cannot modify private field '{stmt.lvar.field_name}' of class '{owning_class}' from '{class_context}'")
                    
                    # Access is allowed, set the field value
                    obj.set_field(stmt.lvar.field_name, rhs_value, class_context)
                    
                    # If this is a variable, update it in the activation record
                    if var_name:
                        print(f"DEBUG handleAssignment: Updating variable {var_name} with modified class {obj}")
                        self.set_var(var_name, obj)
                else:
                    # Field doesn't exist yet, might be creating a new field in a constructor
                    obj.set_field(stmt.lvar.field_name, rhs_value, class_context)
                    
                    # If this is a variable, update it in the activation record
                    if var_name:
                        print(f"DEBUG handleAssignment: Updating variable {var_name} with modified class {obj}")
                        self.set_var(var_name, obj)
            else:
                raise TypeError(f"Cannot access field '{stmt.lvar.field_name}' on non-object value")
                
            return 1
        
        # For regular variable assignment
        lhs = str(stmt.lvar).replace(":", "")
        
        # Handle function calls on the right side
        if isinstance(stmt.rexpr, ChironAST.FunctionCall):
            # Execute function directly
            result = self.execute_function(
                stmt.rexpr.name,
                stmt.rexpr.arguments,
                lhs  # Store result in this variable
            )
            print(f"Function {stmt.rexpr.name} returned {result}, stored in {lhs}")
            return 1  # Continue with next instruction
        else:
            # Normal expression evaluation
            try:
                rhs_value = self.evaluate_expression(stmt.rexpr)
                self.set_var(lhs, rhs_value)
            except Exception as e:
                print(f"Error evaluating expression: {e}")
                raise
            
            return 1

    def handleMethodCall(self, stmt, tgt):
        """
        Execute a standalone method call instruction: obj.method(args...)
        """
        # Evaluate the target object
        obj = self.evaluate_expression(stmt.obj_expr)
        # Evaluate arguments
        arg_values = [self.evaluate_expression(arg) for arg in stmt.arguments]
        # Dispatch to the executor
        self.execute_method(obj, stmt.method_name, arg_values)
        return 1

    def handleCondition(self, stmt, tgt):
        """Handle conditional statements."""
        print("  Branch Instruction")
        condition_result = self.evaluate_condition(stmt.cond)
        return 1 if condition_result else tgt

    def handleMove(self, stmt, tgt):
        """Handle movement commands."""
        print("  MoveCommand")
        direction = stmt.direction
        value = self.evaluate_expression(stmt.expr)
        getattr(self.trtl, direction)(value)
        return 1

    def handleNoOpCommand(self, stmt, tgt):
        """Handle no-op commands."""
        print("  No-Op Command")
        return 1
    
    def handlePauseCommand(self, stmt, tgt):
        """Handle pause commands."""
        print("  Pause Command")
        # Implementation for pause mechanism
        return 1

    def handlePen(self, stmt, tgt):
        """Handle pen commands."""
        print("  PenCommand")
        getattr(self.trtl, stmt.status)()
        return 1

    def handleGotoCommand(self, stmt, tgt):
        """Handle goto commands."""
        print("  GotoCommand")
        xcor = self.evaluate_expression(stmt.xcor)
        ycor = self.evaluate_expression(stmt.ycor)
        self.trtl.goto(xcor, ycor)
        return 1

    def execute_function(self, function_name, arguments, result_var=None):
        """
        Execute a function and return its result.
        
        Args:
            function_name (str): Name of the function to execute
            arguments (list): List of argument expressions
            result_var (str, optional): Variable to store the result in
            
        Returns:
            The return value of the function
        """
        # Check if function exists
        if function_name not in self.functions:
            raise ValueError(f"Function '{function_name}' not defined")
        
        func_def = self.functions[function_name]
        
        # Save current activation record to ensure proper variable lookup during argument evaluation
        saved_current_record = self.current_record
        
        # Evaluate arguments in the caller's scope
        arg_values = []
        for arg in arguments:
            arg_value = self.evaluate_expression(arg)
            arg_values.append(arg_value)
        
        # Create new activation record for this function
        new_record = self.push_activation_record(function_name)
        
        # Bind evaluated arguments to parameters
        if len(arguments) != len(func_def.parameters):
            raise ValueError(f"Function '{function_name}' called with {len(arguments)} arguments, but requires {len(func_def.parameters)}")
        
        for i, param in enumerate(func_def.parameters):
            param_name = str(param).replace(":", "")
            new_record.set(param_name, arg_values[i])
        
        # Execute function body
        return_value = None
        pc = 0
        
        while pc < len(func_def.body):
            stmt, tgt = func_def.body[pc]
            
            # Handle different instruction types
            if isinstance(stmt, ChironAST.ReturnStatement):
                # Process return statement
                if stmt.expression:
                    return_value = self.evaluate_expression(stmt.expression)
                break
            elif isinstance(stmt, ChironAST.AssignmentCommand):
                # Process assignment
                if isinstance(stmt.lvar, ChironAST.FieldAccess):
                    print(f"DEBUG execute_function: Field assignment in function")
                    
                    # Get the variable name if the object expression is a variable
                    var_name = None
                    if isinstance(stmt.lvar.obj_expr, ChironAST.Var):
                        var_name = str(stmt.lvar.obj_expr).replace(':', '')
                        print(f"DEBUG execute_function: Field access for variable {var_name}")
                    
                    # Evaluate the object expression
                    obj = self.evaluate_expression(stmt.lvar.obj_expr)
                    print(f"DEBUG execute_function: Object evaluated to {obj}")
                    
                    # Evaluate the right-hand side expression
                    rhs_value = self.evaluate_expression(stmt.rexpr)
                    print(f"DEBUG execute_function: RHS evaluated to {rhs_value}")
                    
                    # Check if the object is a struct or class
                    if isinstance(obj, ChironAST.StructValue):
                        # Struct fields are always public
                        print(f"DEBUG execute_function: Setting field {stmt.lvar.field_name} on struct {obj.struct_type}")
                        obj.set_field(stmt.lvar.field_name, rhs_value)
                        
                        # If this is a variable, update it in the activation record
                        if var_name:
                            print(f"DEBUG execute_function: Updating variable {var_name} with modified struct {obj}")
                            new_record.set(var_name, obj)
                    elif isinstance(obj, ChironAST.ClassValue):
                        # For classes, we need to check access control
                        # ... (similar to handleAssignment)
                        obj.set_field(stmt.lvar.field_name, rhs_value)
                        
                        # If this is a variable, update it in the activation record
                        if var_name:
                            print(f"DEBUG execute_function: Updating variable {var_name} with modified class {obj}")
                            new_record.set(var_name, obj)
                    else:
                        raise TypeError(f"Cannot access field '{stmt.lvar.field_name}' on non-object value")
                else:
                    # Regular variable assignment
                    lhs = str(stmt.lvar).replace(":", "")
                    if isinstance(stmt.rexpr, ChironAST.FunctionCall):
                        # Handle nested function call
                        nested_result = self.execute_function(
                            stmt.rexpr.name, 
                            stmt.rexpr.arguments
                        )
                        new_record.set(lhs, nested_result)
                    else:
                        # Handle normal assignment
                        rhs_value = self.evaluate_expression(stmt.rexpr)
                        new_record.set(lhs, rhs_value)
            elif isinstance(stmt, ChironAST.ConditionCommand):
                # Process condition
                condition_result = self.evaluate_condition(stmt.cond)
                pc += 1 if condition_result else tgt
                continue  # Skip the normal PC increment
            elif isinstance(stmt, ChironAST.FunctionCall):
                # Process standalone function call
                self.execute_function(stmt.name, stmt.arguments)
            elif isinstance(stmt, ChironAST.MoveCommand):
                direction = stmt.direction
                value = self.evaluate_expression(stmt.expr)
                getattr(self.trtl, direction)(value)

            elif isinstance(stmt, ChironAST.PenCommand):
                getattr(self.trtl, stmt.status)()

            elif isinstance(stmt, ChironAST.GotoCommand):
                xcor = self.evaluate_expression(stmt.xcor)
                ycor = self.evaluate_expression(stmt.ycor)
                self.trtl.goto(xcor,ycor)
            else:
                # Other instruction types are unlikely in functions
                pass
            
            # Move to next instruction
            pc += tgt
        
        # If result_var is provided, store the return value there
        if result_var:
            # Find the appropriate scope for this variable
            if len(self.activation_records) > 1:
                # We're inside a function, store in the caller's scope
                parent_record = self.activation_records[-2]
                parent_record.set(result_var, return_value)
            else:
                # We're at top level, store in global scope
                self.global_record.set(result_var, return_value)
        
        # Clean up
        self.pop_activation_record()
        
        # Restore the original activation record
        self.current_record = saved_current_record
        
        return return_value

    
    def handleFunctionCall(self, stmt, tgt):
        """Handle function call statements."""
        print("  FunctionCall")
        
        # Execute function directly
        self.execute_function(stmt.name, stmt.arguments)
        
        return 1  # Continue with next instruction

    def handleReturnStatement(self, stmt, tgt):
        """Handle return statements."""
        print("  ReturnStatement")
        
        # Check if we're inside a function
        if not self.function_contexts:
            raise RuntimeError("Return statement outside of function")
        
        # Evaluate return expression if present
        return_value = None
        if stmt.expression:
            return_value = self.evaluate_expression(stmt.expression)
            print(f"Function returning value: {return_value}")
        
        # Get current context
        context = self.function_contexts.pop()
        
        # Store return value in the activation record
        context.activation_record.set_return_value(return_value)
        
        # Store return value if needed (assignment context)
        if context.result_var:
            # Use set_var which will set it in the proper scope
            print(f"Storing return value {return_value} in variable '{context.result_var}'")
            self.set_var(context.result_var, return_value)
        
        # Pop activation record
        popped_record = self.pop_activation_record()
        
        # Determine where to continue execution
        if self.function_contexts:
            # We're returning to another function
            calling_context = self.function_contexts[-1]
            
            # If the calling function is expecting a result, capture it
            if calling_context.last_result_var:
                print(f"Propagating return value to calling function var '{calling_context.last_result_var}'")
                self.set_var(calling_context.last_result_var, return_value)
                
            # Resume in the calling function
            return 0  # Let interpret method handle control flow
        else:
            # We're returning to main program
            if context.return_address >= 0:
                # Jump to the return address
                self.pc = context.return_address
                
                # If this is a top-level function call in an assignment, store result in global scope
                if context.top_level_result_var:
                    print(f"Top-level function result {return_value} going to '{context.top_level_result_var}'")
                    self.global_record.set(context.top_level_result_var, return_value)
                    
            return 0  # Skip normal PC advancement

    def enforce_method_access(self, class_def, method_name, calling_class_context):
        """
        Find a method in a class hierarchy and check access control.
        
        Args:
            class_def (ClassDefinition): The class to start searching from
            method_name (str): The name of the method to find
            calling_class_context (str): The class context from which the method is being called
            
        Returns:
            tuple: (method_def, owning_class) if method found and accessible
            
        Raises:
            AttributeError: If method not found or not accessible
        """
        # First, find the method in the class hierarchy
        method_def = None
        owning_class = None
        current_class = class_def
        
        while current_class and not method_def:
            # Check if the method is defined in this class
            if method_name in current_class.methods:
                method_def = current_class.methods[method_name]
                owning_class = current_class.name
                break
                
            # If not found, look in the parent class
            if current_class.parent_class:
                if current_class.parent_class in self.classes:
                    current_class = self.classes[current_class.parent_class]
                else:
                    current_class = None
            else:
                break
        
        if not method_def:
            raise AttributeError(f"Method '{method_name}' not found in class '{class_def.name}' or its parents")
        
        # Now check access control
        if method_def.access_modifier == "private":
            # Private methods can only be accessed from methods of the same class
            if calling_class_context != owning_class:
                raise AttributeError(f"Cannot access private method '{method_name}' of class '{owning_class}' from '{calling_class_context}'")
        
        # If we get here, access is allowed
        return method_def, owning_class

    def handleMethodCall(self, stmt, tgt):
        """Handle method call statements with access control."""
        print("  MethodCall")
        
        # Evaluate the object expression
        obj = self.evaluate_expression(stmt.obj_expr)
        
        # Get the current class context (if any)
        calling_class_context = None
        if self.current_record:
            calling_class_context = self.current_record.class_context
        
        # Special handling for SuperProxy objects
        if isinstance(obj, ChironAST.SuperProxy):
            # For super calls, use execute_method which already handles SuperProxy
            self.execute_method(obj, stmt.method_name, stmt.arguments)
            return 1
        
        # Verify that the object is a class instance
        if not isinstance(obj, ChironAST.ClassValue):
            raise TypeError(f"Cannot call method '{stmt.method_name}' on non-object value")
        
        # Get the class definition
        if obj.class_type not in self.classes:
            raise ValueError(f"Unknown class type: {obj.class_type}")
        
        class_def = self.classes[obj.class_type]
        
        # Use enforce_method_access to check access control and find the method
        try:
            method_def, owning_class = self.enforce_method_access(class_def, stmt.method_name, calling_class_context)
        except AttributeError as e:
            # Method not found or access denied
            raise AttributeError(f"Cannot call method '{stmt.method_name}' on class '{obj.class_type}': {str(e)}")
        
        # Evaluate arguments in the current scope
        arg_values = []
        for arg in stmt.arguments:
            arg_value = self.evaluate_expression(arg)
            arg_values.append(arg_value)
        
        # Create new activation record for this method
        new_record = self.push_activation_record(f"{obj.class_type}.{stmt.method_name}")
        
        # Set 'this' object and class context
        new_record.set_this_object(obj)
        new_record.set_class_context(owning_class)
        
        # Bind arguments to parameters
        if len(stmt.arguments) != len(method_def.parameters):
            raise ValueError(f"Method '{stmt.method_name}' called with {len(stmt.arguments)} arguments, but requires {len(method_def.parameters)}")
        
        for i, param in enumerate(method_def.parameters):
            param_name = str(param).replace(":", "")
            new_record.set(param_name, arg_values[i])
        
        # Execute method body
        return_value = None
        pc = 0
        
        while pc < len(method_def.body):
            method_stmt, method_tgt = method_def.body[pc]
            
            # Method execution logic...
            # (Keeping the existing method execution code here)
            if isinstance(method_stmt, ChironAST.ReturnStatement):
                # Process return statement
                if method_stmt.expression:
                    return_value = self.evaluate_expression(method_stmt.expression)
                break
            elif isinstance(method_stmt, ChironAST.AssignmentCommand):
                # Process assignment in method
                if isinstance(method_stmt.lvar, ChironAST.FieldAccess):
                    # Field assignment within method
                    field_obj = self.evaluate_expression(method_stmt.lvar.obj_expr)
                    rhs_value = self.evaluate_expression(method_stmt.rexpr)
                    
                    if isinstance(field_obj, ChironAST.ClassValue):
                        field_obj.set_field(method_stmt.lvar.field_name, rhs_value, owning_class)
                    else:
                        raise TypeError(f"Cannot access field '{method_stmt.lvar.field_name}' on non-object value")
                else:
                    # Local variable assignment
                    lhs = str(method_stmt.lvar).replace(":", "")
                    rhs_value = self.evaluate_expression(method_stmt.rexpr)
                    new_record.set(lhs, rhs_value)
            elif isinstance(method_stmt, ChironAST.ConditionCommand):
                # Process condition in method
                condition_result = self.evaluate_condition(method_stmt.cond)
                pc += 1 if condition_result else method_tgt
                continue  # Skip the normal PC increment
            elif isinstance(method_stmt, ChironAST.FunctionCall):
                # Process function call in method
                self.execute_function(method_stmt.name, method_stmt.arguments)
            elif isinstance(method_stmt, ChironAST.MethodCall):
                # Process nested method call
                inner_obj = self.evaluate_expression(method_stmt.obj_expr)
                if isinstance(inner_obj, (ChironAST.ClassValue, ChironAST.SuperProxy)):
                    # Call method recursively
                    self.execute_method(inner_obj, method_stmt.method_name, method_stmt.arguments)
                else:
                    raise TypeError(f"Cannot call method '{method_stmt.method_name}' on non-object value")
            
            # Move to next instruction
            pc += method_tgt
        
        # Pop activation record
        self.pop_activation_record()
        
        return 1  # Continue with next instruction


    def execute_method(self, obj, method_name, arguments, result_var=None):
        """
        Execute a method on an object and return its result with access control.
        
        Args:
            obj (ClassValue or SuperProxy): The object instance
            method_name (str): Name of the method to execute
            arguments (list): List of argument expressions
            result_var (str, optional): Variable to store the result in
            
        Returns:
            The return value of the method
        """
        # Get the current class context (if any)
        calling_class_context = None
        if self.current_record:
            calling_class_context = self.current_record.class_context
        
        # Special handling for SuperProxy objects
        if isinstance(obj, ChironAST.SuperProxy):
            # Get the actual object and the calling class context
            actual_obj = obj.obj
            super_calling_class = obj.current_class
            
            # Verify that the object is a class instance
            if not isinstance(actual_obj, ChironAST.ClassValue):
                raise TypeError(f"Cannot call method '{method_name}' on non-object value")
                
            # Get the class definition of the calling class
            if super_calling_class not in self.classes:
                raise ValueError(f"Unknown class context: {super_calling_class}")
                
            calling_class_def = self.classes[super_calling_class]
            
            # Find the parent class
            if not calling_class_def.parent_class or calling_class_def.parent_class not in self.classes:
                raise ValueError(f"Class '{super_calling_class}' has no valid parent class for 'super' call")
                
            # Start searching from the parent of the calling class
            parent_class_def = self.classes[calling_class_def.parent_class]
            
            # Find the method in the parent class
            try:
                method_def, owning_class = self.enforce_method_access(parent_class_def, method_name, super_calling_class)
            except AttributeError as e:
                # Method not found or access denied
                raise AttributeError(f"Cannot call method '{method_name}' through super: {str(e)}")
            
            # Use the actual object but the method from the parent class
            obj = actual_obj
        else:
            # Regular method call on an object
            # Verify that the object is a class instance
            if not isinstance(obj, ChironAST.ClassValue):
                raise TypeError(f"Cannot call method '{method_name}' on non-object value")
            
            # Get the class definition
            if obj.class_type not in self.classes:
                raise ValueError(f"Unknown class type: {obj.class_type}")
                
            class_def = self.classes[obj.class_type]
            
            # Find the method with access control check
            try:
                method_def, owning_class = self.enforce_method_access(class_def, method_name, calling_class_context)
            except AttributeError as e:
                # Method not found or access denied
                raise AttributeError(f"Cannot call method '{method_name}' on class '{obj.class_type}': {str(e)}")
        
        # Save current activation record
        saved_current_record = self.current_record
        
        # Evaluate arguments in the caller's scope
        arg_values = []
        for arg in arguments:
            arg_value = self.evaluate_expression(arg)
            arg_values.append(arg_value)
        
        # Create new activation record for this method
        new_record = self.push_activation_record(f"{obj.class_type}.{method_name}")
        
        # Set 'this' object and class context
        new_record.set_this_object(obj)
        new_record.set_class_context(owning_class)
        
        # Bind arguments to parameters
        if len(arguments) != len(method_def.parameters):
            raise ValueError(f"Method '{method_name}' called with {len(arguments)} arguments, but requires {len(method_def.parameters)}")
        
        for i, param in enumerate(method_def.parameters):
            param_name = str(param).replace(":", "")
            new_record.set(param_name, arg_values[i])
        
        # Execute method body
        return_value = None
        pc = 0
        
        while pc < len(method_def.body):
            stmt, tgt = method_def.body[pc]
            
            # Handle different instruction types
            if isinstance(stmt, ChironAST.ReturnStatement):
                # Process return statement
                if stmt.expression:
                    return_value = self.evaluate_expression(stmt.expression)
                break
            elif isinstance(stmt, ChironAST.AssignmentCommand):
                # Handle assignments
                if isinstance(stmt.lvar, ChironAST.FieldAccess):
                    # Field assignment within method
                    field_obj = self.evaluate_expression(stmt.lvar.obj_expr)
                    rhs_value = self.evaluate_expression(stmt.rexpr)
                    
                    if isinstance(field_obj, ChironAST.ClassValue):
                        # Pass the current class context for access control
                        field_obj.set_field(stmt.lvar.field_name, rhs_value, owning_class)
                    else:
                        raise TypeError(f"Cannot access field '{stmt.lvar.field_name}' on non-object value")
                else:
                    # Local variable assignment
                    lhs = str(stmt.lvar).replace(":", "")
                    if isinstance(stmt.rexpr, ChironAST.FunctionCall):
                        # Handle nested function call
                        nested_result = self.execute_function(
                            stmt.rexpr.name, 
                            stmt.rexpr.arguments
                        )
                        new_record.set(lhs, nested_result)
                    elif isinstance(stmt.rexpr, ChironAST.MethodCall):
                        # Handle nested method call
                        inner_obj = self.evaluate_expression(stmt.rexpr.obj_expr)
                        nested_result = self.execute_method(
                            inner_obj,
                            stmt.rexpr.method_name, 
                            stmt.rexpr.arguments
                        )
                        new_record.set(lhs, nested_result)
                    else:
                        # Handle normal assignment
                        rhs_value = self.evaluate_expression(stmt.rexpr)
                        new_record.set(lhs, rhs_value)
            elif isinstance(stmt, ChironAST.ConditionCommand):
                # Process condition
                condition_result = self.evaluate_condition(stmt.cond)
                pc += 1 if condition_result else tgt
                continue  # Skip the normal PC increment
            elif isinstance(stmt, ChironAST.FunctionCall):
                # Process standalone function call
                self.execute_function(stmt.name, stmt.arguments)
            elif isinstance(stmt, ChironAST.MethodCall):
                # Process standalone method call
                inner_obj = self.evaluate_expression(stmt.obj_expr)
                if isinstance(inner_obj, (ChironAST.ClassValue, ChironAST.SuperProxy)):
                    self.execute_method(inner_obj, stmt.method_name, stmt.arguments)
                else:
                    raise TypeError(f"Cannot call method '{stmt.method_name}' on non-object value")
            elif isinstance(stmt, ChironAST.MoveCommand):
                # Handle movement commands within methods
                direction = stmt.direction
                value = self.evaluate_expression(stmt.expr)
                getattr(self.trtl, direction)(value)
            elif isinstance(stmt, ChironAST.PenCommand):
                # Handle pen commands within methods
                getattr(self.trtl, stmt.status)()
            elif isinstance(stmt, ChironAST.GotoCommand):
                # Handle goto commands within methods
                xcor = self.evaluate_expression(stmt.xcor)
                ycor = self.evaluate_expression(stmt.ycor)
                self.trtl.goto(xcor, ycor)
            elif isinstance(stmt, ChironAST.PauseCommand):
                # Handle pause commands within methods
                pass  # Implemented as no-op for now
            elif isinstance(stmt, ChironAST.NoOpCommand):
                # Handle no-op commands
                pass
            
            # Move to next instruction
            pc += tgt
        
        # If result_var is provided, store the return value there
        if result_var:
            # Find the appropriate scope for this variable
            if len(self.activation_records) > 1:
                # We're inside a function or method, store in the caller's scope
                parent_record = self.activation_records[-2]
                parent_record.set(result_var, return_value)
            else:
                # We're at top level, store in global scope
                self.global_record.set(result_var, return_value)
        
        # Clean up
        self.pop_activation_record()
        
        # Restore the original activation record
        self.current_record = saved_current_record
        
        return return_value
