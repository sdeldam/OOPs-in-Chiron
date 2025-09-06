class ActivationRecord:
    """
    Represents a function or method activation record that encapsulates local variables
    and provides methods for variable lookup, assignment, and management.
    
    Activation records form a chain that implements lexical scoping. When a
    variable is looked up, if it's not found in the current record, the lookup
    continues in the parent record, and so on up to the global scope.
    """
    
    def __init__(self, function_name=None, parent=None, this_object=None, class_context=None):
        """
        Initialize a new activation record.
        
        Args:
            function_name (str, optional): Name of the function or method this record belongs to.
            parent (ActivationRecord, optional): Parent activation record for lookups.
            this_object (object, optional): The 'this' object for method calls.
            class_context (str, optional): Name of the class this method belongs to.
        """
        self.locals = {}  # Dictionary to store local variables
        self.function_name = function_name
        self.parent = parent
        self.return_value = None
        
        # OOP-related state
        self.this_object = this_object  # The 'this' object for method calls
        self.class_context = class_context  # Name of the class for access control
        
        # Debugging information
        self.debug_enabled = False
    
    def _debug(self, message):
        """
        Log a debug message if debug is enabled.
        
        Args:
            message (str): The debug message to log.
        """
        if self.debug_enabled:
            print(f"[DEBUG] [{self.function_name}] {message}")
        
    def get(self, var_name):
        """
        Get a variable's value from this activation record or its parent chain.
        Special handling for 'this' and 'super' references.
        
        Args:
            var_name (str): The name of the variable to retrieve.
            
        Returns:
            The value of the variable if found, or raises an AttributeError.
        """
        # Handle special object references
        if var_name == "this" and self.this_object is not None:
            self._debug(f"Getting special var 'this' = {self.this_object}")
            return self.this_object
            
        if var_name == "super" and self.this_object is not None:
            # In a full implementation, this would return a special proxy object
            # For now, just return the this_object with a flag indicating super access
            self._debug(f"Getting special var 'super' = {self.this_object}")
            return self.this_object  # Will be enhanced later
        
        # Normal variable lookup
        if var_name in self.locals:
            self._debug(f"Getting var '{var_name}' = {self.locals[var_name]}")
            return self.locals[var_name]
        
        # Variable not found in this record, try the parent if available
        if self.parent:
            return self.parent.get(var_name)
        
        # Variable not found anywhere in the chain
        raise AttributeError(f"Variable '{var_name}' not found in activation record chain")

    def set(self, var_name, value):
        """
        Set a variable's value in this activation record.
        
        Args:
            var_name (str): The name of the variable to set.
            value: The value to assign to the variable.
        """
        self.locals[var_name] = value
        self._debug(f"Setting var '{var_name}' = {value}")
    
    def has(self, var_name):
        """
        Check if a variable exists in this activation record.
        
        Args:
            var_name (str): The name of the variable to check.
            
        Returns:
            bool: True if the variable exists, False otherwise.
        """
        return var_name in self.locals
    
    def set_this_object(self, obj):
        """
        Set the 'this' object for a method activation record.
        
        Args:
            obj: The object to use as 'this'.
        """
        self.this_object = obj
        self._debug(f"Setting 'this' object = {obj}")
    
    def set_class_context(self, class_name):
        """
        Set the class context for a method activation record.
        
        Args:
            class_name (str): Name of the class this method belongs to.
        """
        self.class_context = class_name
        self._debug(f"Setting class context = {class_name}")
    
    def merge(self, other_record):
        """
        Merge variables from another activation record into this one.
        
        Args:
            other_record (ActivationRecord): The record to merge from.
        """
        self.locals.update(other_record.locals)
        self._debug(f"Merged variables from {other_record.function_name}")
    
    def set_return_value(self, value):
        """
        Set the return value for this activation record.
        
        Args:
            value: The return value to set.
        """
        self.return_value = value
        self._debug(f"Setting return value = {value}")
    
    def get_return_value(self):
        """
        Get the return value from this activation record.
        
        Returns:
            The stored return value.
        """
        self._debug(f"Getting return value = {self.return_value}")
        return self.return_value
    
    def enable_debug(self):
        """Enable debug logging for this activation record."""
        self.debug_enabled = True
    
    def disable_debug(self):
        """Disable debug logging for this activation record."""
        self.debug_enabled = False
    
    def __str__(self):
        """String representation of the activation record."""
        vars_str = ", ".join([f"{k}={v}" for k, v in self.locals.items()])
        this_str = f", this={self.this_object}" if self.this_object else ""
        class_str = f", class={self.class_context}" if self.class_context else ""
        return f"ActivationRecord({self.function_name})[{vars_str}{this_str}{class_str}]"

    def get_variable_snapshot(self):
        """
        Get a snapshot of all variables in this activation record and its parents.
        Useful for debugging.
        
        Returns:
            dict: Dictionary mapping variable names to their values
        """
        snapshot = {}
        
        # Add variables from parent records first (may be overridden by locals)
        if self.parent:
            snapshot.update(self.parent.get_variable_snapshot())
        
        # Add local variables
        snapshot.update(self.locals)
        
        # Add special variables
        if self.this_object:
            snapshot["this"] = self.this_object
        
        return snapshot
    
    def lookup_variable_record(self, var_name):
        """
        Find which activation record contains a variable.
        Useful for debugging scoping issues.
        
        Args:
            var_name (str): The variable name to look up
            
        Returns:
            ActivationRecord: The record containing the variable, or None if not found
        """
        if var_name in self.locals:
            return self
        
        if self.parent:
            return self.parent.lookup_variable_record(var_name)
        
        return None
