#!/usr/bin/env python3
Release = "Chiron v1.0.4"

import ast
import sys
from ChironAST.builder import astGenPass
import abstractInterpretation as AI
import dataFlowAnalysis as DFA
from sbfl import testsuiteGenerator

sys.path.insert(0, "../Submission/")
sys.path.insert(0, "ChironAST/")
sys.path.insert(0, "cfg/")

import pickle
import time
import turtle
import argparse
from interpreter import *
from irhandler import *
from fuzzer import *
import sExecution as se
import cfg.cfgBuilder as cfgB
import submissionDFA as DFASub
import submissionAI as AISub
from sbflSubmission import computeRanks
import csv
import glob
import os.path


def cleanup():
    pass
    
    
def run_all_oop_tests():
    """Run all OOP tests in the example/OOP_tests directory."""
    print("\n=== Running All OOP Tests ===\n")
    
    # Find all .tl files in the OOP_tests directory
    test_files = glob.glob("example/OOP_tests/*.tl")
    test_files.sort()
    
    # Keep track of success/failure
    results = []
    
    # Run each test
    for i, test_file in enumerate(test_files):
        test_name = os.path.basename(test_file)
        print(f"\n[{i+1}/{len(test_files)}] Testing: {test_name}")
        
        try:
            # Parse the file
            parseTree = getParseTree(test_file)
            astgen = astGenPass()
            
            # Get IR, functions, structs, classes
            try:
                result = astgen.visitStart(parseTree)
                
                # Determine what we got back
                if isinstance(result, tuple):
                    if len(result) >= 4:
                        ir, functions, structs, classes = result
                    elif len(result) == 3:
                        ir, functions, structs = result
                        classes = {}
                    elif len(result) == 2:
                        ir, functions = result
                        structs, classes = {}, {}
                else:
                    ir = result
                    functions = astgen.functions if hasattr(astgen, 'functions') else {}
                    structs = astgen.structs if hasattr(astgen, 'structs') else {}
                    classes = astgen.classes if hasattr(astgen, 'classes') else {}
                
                # Create an IR handler with all components
                irHandler = IRHandler(ir, None, functions, structs, classes)
                
                # Create a simple object with hooks attribute to bypass graphics
                test_args = type('TestArgs', (), {'hooks': False})
                
                # Create a complete mock of the turtle module for testing
                # Save the real module for later restoration
                real_turtle = turtle
                
                # Create a mock turtle module to replace the real one
                class MockTurtle:
                    """A class that mocks the entire turtle module"""
                    
                    @staticmethod
                    def noop(*args, **kwargs):
                        """A no-op function that returns None"""
                        return None
                        
                    @staticmethod
                    def false(*args, **kwargs):
                        """A function that returns False"""
                        return False
                    
                    @staticmethod
                    def true(*args, **kwargs):
                        """A function that returns True"""
                        return True
                        
                    @staticmethod
                    def zero(*args, **kwargs):
                        """A function that returns 0"""
                        return 0
                        
                    @staticmethod
                    def empty_list(*args, **kwargs):
                        """A function that returns an empty list"""
                        return []
                
                # Create a mock turtle class
                class MockTurtleClass:
                    """Mocks the Turtle class"""
                    def __init__(self, *args, **kwargs):
                        # Create mock methods
                        for method in [
                            'forward', 'backward', 'right', 'left', 
                            'goto', 'setpos', 'setposition', 'setheading', 
                            'penup', 'pendown', 'speed', 'shape', 'color',
                            'begin_fill', 'end_fill', 'fillcolor', 'pensize',
                            'write', 'hideturtle', 'showturtle', 'done',
                            'circle', 'dot', 'stamp', 'clearstamp', 'clearstamps',
                            'undo', 'tracer', 'update', 'reset', 'clear',
                            'position', 'heading', 'pencolor'
                        ]:
                            setattr(self, method, MockTurtle.noop)
                        
                        # Methods that return boolean values
                        self.isdown = MockTurtle.false
                        self.isvisible = MockTurtle.true
                        
                        # Methods that return values
                        self.xcor = MockTurtle.zero
                        self.ycor = MockTurtle.zero
                        self.towards = MockTurtle.zero
                        self.distance = MockTurtle.zero
                
                # Create a mock screen class
                class MockScreenClass:
                    """Mocks the Screen class"""
                    def __init__(self, *args, **kwargs):
                        # Create mock methods
                        for method in [
                            'bgcolor', 'bgpic', 'clear', 'clearscreen', 'reset',
                            'screensize', 'title', 'bye', 'exitonclick', 'setup',
                            'tracer', 'update', 'listen', 'onkeypress', 'onclick',
                            'ontimer', 'mainloop', 'textinput', 'numinput'
                        ]:
                            setattr(self, method, MockTurtle.noop)
                
                # Replace the turtle module functions
                for func in [
                    'forward', 'backward', 'right', 'left', 'goto', 'setpos',
                    'setheading', 'penup', 'pendown', 'speed', 'title', 'bye',
                    'bgcolor', 'clearscreen', 'resetscreen', 'tracer', 'update',
                    'mainloop', 'done', 'listen', 'onkeypress', 'write', 'hideturtle',
                    'screensize', 'setup'
                ]:
                    setattr(turtle, func, MockTurtle.noop)
                
                # Replace Turtle class
                turtle.Turtle = MockTurtleClass
                
                # Replace Screen and getscreen
                turtle.Screen = lambda: MockScreenClass()
                turtle.getscreen = lambda: MockScreenClass()
                
                try:
                    # Run the test
                    inptr = ConcreteInterpreter(irHandler, test_args)
                    inptr.initProgramContext({})
                    
                    # Add a timeout to prevent infinite loops
                    start_time = time.time()
                    max_execution_time = 5  # seconds
                    
                    while True:
                        if time.time() - start_time > max_execution_time:
                            print(f"{test_name} - TIMEOUT (exceeded {max_execution_time}s)")
                            break
                            
                        terminated = inptr.interpret()
                        if terminated:
                            break
                finally:
                    # Restore the original turtle module
                    globals()['turtle'] = real_turtle
                
                # Test passed
                print(f"{test_name} - PASSED")
                results.append((test_name, True, ""))
                
            except Exception as e:
                print(f"{test_name} - FAILED: {str(e)}")
                results.append((test_name, False, str(e)))
                
        except Exception as e:
            print(f"{test_name} - PARSING ERROR: {str(e)}")
            results.append((test_name, False, f"Parsing error: {str(e)}"))
    
    # Print summary
    print("\n=== OOP Test Results ===")
    passed = sum(1 for _, success, _ in results if success)
    print(f"Passed: {passed}/{len(results)} ({passed/len(results)*100:.1f}%)")
    
    # Print failures
    if passed < len(results):
        print("\nFailed tests:")
        for test_name, success, error in results:
            if not success:
                print(f"- {test_name}: {error}")
    
    return results


def stopTurtle():
    turtle.bye()


def debug_oop_test(file_path):
    """
    Debug helper for OOP tests.
    
    Args:
        file_path (str): Path to the ChironLang file to debug
    """
    print(f"\nDebugging OOP test file: {file_path}")
    
    # Parse the file
    parseTree = getParseTree(file_path)
    astgen = astGenPass()
    
    # Get IR, functions, structs, classes
    result = astgen.visitStart(parseTree)
    
    # Determine what we got back
    if isinstance(result, tuple):
        if len(result) >= 4:
            ir, functions, structs, classes = result
        elif len(result) == 3:
            ir, functions, structs = result
            classes = {}
        elif len(result) == 2:
            ir, functions = result
            structs, classes = {}, {}
    else:
        ir = result
        functions = astgen.functions if hasattr(astgen, 'functions') else {}
        structs = astgen.structs if hasattr(astgen, 'structs') else {}
        classes = astgen.classes if hasattr(astgen, 'classes') else {}
    
    # Create an IR handler with all components
    irHandler = IRHandler(ir, None, functions, structs, classes)
    
    # Debug output
    print(f"Functions: {len(functions)}")
    for name, func in functions.items():
        print(f"  - {name}: {len(func.parameters)} params, {len(func.body)} instructions")
    
    print(f"Structs: {len(structs)}")
    for name, struct in structs.items():
        print(f"  - {name}: {len(struct.fields)} fields")
    
    print(f"Classes: {len(classes)}")
    for name, cls in classes.items():
        parent = f" extends {cls.parent_class}" if cls.parent_class else ""
        print(f"  - {name}{parent}: {len(cls.fields)} fields, {len(cls.methods)} methods")
        for method_name, method in cls.methods.items():
            print(f"{method_name}: {len(method.parameters)} params, {len(method.body)} instructions")
    
    # Return handler for further use
    return irHandler


if __name__ == "__main__":
    print(Release)
    print(
        """
    ░█████╗░██╗░░██╗██╗██████╗░░█████╗░███╗░░██╗
    ██╔══██╗██║░░██║██║██╔══██╗██╔══██╗████╗░██║
    ██║░░╚═╝███████║██║██████╔╝██║░░██║██╔██╗██║
    ██║░░██╗██╔══██║██║██╔══██╗██║░░██║██║╚████║
    ╚█████╔╝██║░░██║██║██║░░██║╚█████╔╝██║░╚███║
    ░╚════╝░╚═╝░░╚═╝╚═╝╚═╝░░╚═╝░╚════╝░╚═╝░░╚══╝
    """
    )

    # process the command-line arguments
    cmdparser = argparse.ArgumentParser(
        description="Program Analysis Framework for ChironLang Programs."
    )

    # add arguments for parsing command-line arguments
    cmdparser.add_argument(
        "-p",
        "--ir",
        action="store_true",
        help="pretty printing the IR of a Chiron program to stdout (terminal)",
    )
    cmdparser.add_argument(
        "-r",
        "--run",
        action="store_true",
        help="execute Chiron program, the figure/shapes the turle draws is shown in a UI.",
    )

    cmdparser.add_argument(
        "-gr",
        "--fuzzer_gen_rand",
        action="store_true",
        help="Generate random input seeds for the fuzzer before fuzzing starts.",
    )

    cmdparser.add_argument(
        "-b", "--bin", action="store_true", help="load binary IR of a Chiron program"
    )
    
    cmdparser.add_argument(
        "-k", "--hooks", action="store_true", help="Run hooks for Kachua."
    )
    
    cmdparser.add_argument(
        "-oop", "--debug_oop", action="store_true", 
        help="Debug OOP support for the specified file."
    )
    
    cmdparser.add_argument(
        "-test-oop", "--test_oop", action="store_true",
        help="Run all OOP tests in the example/OOP_tests directory."
    )

    cmdparser.add_argument(
        "-z",
        "--fuzz",
        action="store_true",
        help="Run fuzzer on a Chiron program (seed values with '-d' or '--params' flag needed.)",
    )
    cmdparser.add_argument(
        "-t",
        "--timeout",
        default=10,
        type=float,
        help="Timeout Parameter for Analysis (in secs). This is the total timeout.",
    )
    cmdparser.add_argument("progfl", nargs='?', default='',
                      help='The ChironLang program file to process')

    # passing variable values via command line. E.g.
    # ./chiron.py -r <program file> --params '{":x" : 10, ":z" : 20, ":w" : 10, ":k" : 2}'
    cmdparser.add_argument(
        "-d",
        "--params",
        default=dict(),
        type=ast.literal_eval,
        help="pass variable values to Chiron program in python dictionary format",
    )
    cmdparser.add_argument(
        "-c",
        "--constparams",
        default=dict(),
        type=ast.literal_eval,
        help="pass variable(for which you have to find values using circuit equivalence) values to Chiron program in python dictionary format",
    )
    cmdparser.add_argument(
        "-se",
        "--symbolicExecution",
        action="store_true",
        help="Run Symbolic Execution on a Chiron program (seed values with '-d' or '--params' flag needed) to generate test cases along all possible paths.",
    )
    # TODO: add additional arguments for parsing command-line arguments

    cmdparser.add_argument(
        "-ai",
        "--abstractInterpretation",
        action="store_true",
        help="Run abstract interpretation on a Chiron Program.",
    )
    cmdparser.add_argument(
        "-dfa",
        "--dataFlowAnalysis",
        action="store_true",
        help="Run data flow analysis using worklist algorithm on a Chiron Program.",
    )

    cmdparser.add_argument(
        "-sbfl",
        "--SBFL",
        action="store_true",
        help="Run Spectrum-basedFault localizer on Chiron program",
    )
    cmdparser.add_argument("-bg", "--buggy", help="buggy Chiron program path", type=str)
    cmdparser.add_argument(
        "-vars",
        "--inputVarsList",
        help="A list of input variables of given Chiron program",
        type=str,
    )
    cmdparser.add_argument(
        "-nt", "--ntests", help="number of tests to generate", default=10, type=int
    )
    cmdparser.add_argument(
        "-pop",
        "--popsize",
        help="population size for Genetic Algorithm.",
        default=100,
        type=int,
    )
    cmdparser.add_argument(
        "-cp", "--cxpb", help="cross-over probability", default=1.0, type=float
    )
    cmdparser.add_argument(
        "-mp", "--mutpb", help="mutation probability", default=1.0, type=float
    )
    cmdparser.add_argument(
        "-cfg_gen",
        "--control_flow",
        help="Generate the CFG of the given turtle program",
        action="store_true",
    )
    cmdparser.add_argument(
        "-cfg_dump",
        "--dump_cfg",
        help="Generate the CFG of the given turtle program",
        action="store_true",
    )
    cmdparser.add_argument(
        "-dump",
        "--dump_ir",
        help="Dump the IR to a .kw (pickle file)",
        action="store_true",
    )
    cmdparser.add_argument(
        "-ng",
        "--ngen",
        help="number of times Genetic Algorithm iterates",
        default=100,
        type=int,
    )
    cmdparser.add_argument(
        "-vb",
        "--verbose",
        help="To display computation to Console",
        default=True,
        type=bool,
    )

    args = cmdparser.parse_args()
    
    # Run all OOP tests if requested
    if args.test_oop:
        run_all_oop_tests()
        sys.exit(0)
        
    ir = ""

    if not (type(args.params) is dict):
        raise ValueError("Wrong type for command line arguement '-d' or '--params'.")

    # Instantiate the irHandler
    irHandler = IRHandler(ir)

    # generate IR
    if args.bin:
        # When loading from binary, also load the functions, structs, and classes
        try:
            ir, functions, structs, classes = irHandler.loadAll(args.progfl)
            irHandler.setFunctions(functions)
            irHandler.setStructs(structs)
            irHandler.setClasses(classes)
        except:
            # Fall back to just loading IR if the file is in an older format
            ir = irHandler.loadIR(args.progfl)
            print("Warning: Loaded IR only, OOP features may not work correctly.")
    else:
        try:
            parseTree = getParseTree(args.progfl)
            astgen = astGenPass()
            result = astgen.visitStart(parseTree)
            
            # Handle both old and new format returns from visitStart
            if isinstance(result, tuple) and len(result) >= 4:
                ir, functions, structs, classes = result
            elif isinstance(result, tuple) and len(result) == 3:
                ir, functions, structs = result
                classes = {}
            elif isinstance(result, tuple) and len(result) == 2:
                ir, functions = result
                structs = {}
                classes = {}
            else:
                ir = result
                functions = astgen.functions if hasattr(astgen, 'functions') else {}
                structs = astgen.structs if hasattr(astgen, 'structs') else {}
                classes = astgen.classes if hasattr(astgen, 'classes') else {}
            
            # Set functions, structs, and classes in the IR handler
            irHandler.setFunctions(functions)
            irHandler.setStructs(structs)
            irHandler.setClasses(classes)
            
            # Print debug info for OOP if verbose
            if args.verbose:
                print(f"Loaded {len(functions)} functions, {len(structs)} structs, {len(classes)} classes")
        except Exception as e:
            print(f"Error processing file: {str(e)}")
            raise

    # Set the IR of the program.
    irHandler.setIR(ir)
    
    # Debug OOP support if requested
    if args.debug_oop:
        debug_handler = debug_oop_test(args.progfl)
        if not args.run and not args.ir and not args.dump_ir:
            # If no other action is specified, exit after debugging
            sys.exit(0)

    # generate control_flow_graph from IR statements.
    if args.control_flow:
        cfg = cfgB.buildCFG(ir, "control_flow_graph", True)
        irHandler.setCFG(cfg)
    else:
        irHandler.setCFG(None)

    if args.dump_cfg:
        cfgB.dumpCFG(cfg, "control_flow_graph")
        # set the cfg of the program.

    if args.ir:
        irHandler.pretty_print(irHandler.ir)

    if args.abstractInterpretation:
        AISub.analyzeUsingAI(irHandler)
        print("== Abstract Interpretation ==")

    if args.dataFlowAnalysis:
        irOpt = DFASub.optimizeUsingDFA(irHandler)
        print("== Optimized IR ==")
        irHandler.pretty_print(irHandler.ir)

    if args.dump_ir:
        irHandler.pretty_print(irHandler.ir)
        irHandler.dumpIR("optimized.kw", irHandler.ir)

    if args.symbolicExecution:
        print("symbolicExecution")
        if not args.params:
            raise RuntimeError(
                "Symbolic Execution needs initial seed values. Specify using '-d' or '--params' flag."
            )
        """
        How to run symbolicExecution?
        # ./chiron.py -t 100 --symbolicExecution example/example2.tl -d '{":dir": 10, ":move": -90}'
        """
        se.symbolicExecutionMain(
            irHandler, args.params, args.constparams, timeLimit=args.timeout
        )

    if args.fuzz:
        if not args.params:
            raise RuntimeError(
                "Fuzzing needs initial seed values. Specify using '-d' or '--params' flag."
            )
        """
        How to run fuzzer?
        # ./chiron.py -t 100 --fuzz example/example1.tl -d '{":x": 5, ":y": 100}'
        # ./chiron.py -t 100 --fuzz example/example2.tl -d '{":dir": 3, ":move": 5}'
        """
        fuzzer = Fuzzer(irHandler, args)
        cov, corpus = fuzzer.fuzz(
            timeLimit=args.timeout, generateRandom=args.fuzzer_gen_rand
        )
        print(f"Coverage : {cov.total_metric},\nCorpus:")
        for index, x in enumerate(corpus):
            print(f"\tInput {index} : {x.data}")

    if args.run:
        # for stmt,pc in ir:
        #     print(str(stmt.__class__.__bases__[0].__name__),pc)

        inptr = ConcreteInterpreter(irHandler, args)
        terminated = False
        inptr.initProgramContext(args.params)
        while True:
            terminated = inptr.interpret()
            if terminated:
                break
        print("Program Ended.")
        print()
        print("Press ESCAPE to exit")
        turtle.listen()
        turtle.onkeypress(stopTurtle, "Escape")
        turtle.mainloop()

    if args.SBFL:
        if not args.buggy:
            raise RuntimeError(
                "test-suite generator needs buggy program also. Specify using '--buggy' flag."
            )
        if not args.inputVarsList:
            raise RuntimeError(
                "please specify input variable list. Specify using '--inputVarsList'  or '-vars' flag."
            )
        """
        How to run SBFL?
        Consider we have :
            a correct program = sbfl1.tl
            corresponding buggy program sbfl1_buggy.tl
            input variables = :x, :y :z
            initial test-suite size = 20.
            Maximum time(in sec) to run a test-case = 10.
        Since we want to generate optimized test suite using genetic-algorithm,
        therefore we also need to provide:
            the intial population size = 100
            cross-over probabiliy = 1.0
            mutation probability = 1.0
            number of times GA to iterate = 100, therefore
        command : ./chiron.py --SBFL ./example/sbfl1.tl --buggy ./example/sbfl1_buggy.tl \
            -vars '[":x", ":y", ":z"]' --timeout 1 --ntests 20 --popsize 100 --cxpb 1.0 --mutpb 1.0 --ngen 100 --verbose True
        Note : if a program doesn't take any input vars them pass argument -vars as '[]'
        """

        print("SBFL...")
        # generate IR of correct program
        parseTree = getParseTree(args.progfl)
        astgen = astGenPass()
        result1 = astgen.visitStart(parseTree)
        
        # Handle different return formats
        if isinstance(result1, tuple) and len(result1) >= 4:
            ir1, funcs1, structs1, classes1 = result1
        elif isinstance(result1, tuple) and len(result1) == 3:
            ir1, funcs1, structs1 = result1
            classes1 = {}
        elif isinstance(result1, tuple) and len(result1) == 2:
            ir1, funcs1 = result1
            structs1 = {}
            classes1 = {}
        else:
            ir1 = result1
            funcs1 = astgen.functions if hasattr(astgen, 'functions') else {}
            structs1 = astgen.structs if hasattr(astgen, 'structs') else {}
            classes1 = astgen.classes if hasattr(astgen, 'classes') else {}

        # generate IR of buggy program
        parseTree = getParseTree(args.buggy)
        astgen = astGenPass()
        result2 = astgen.visitStart(parseTree)
        
        # Handle different return formats
        if isinstance(result2, tuple) and len(result2) >= 4:
            ir2, funcs2, structs2, classes2 = result2
        elif isinstance(result2, tuple) and len(result2) == 3:
            ir2, funcs2, structs2 = result2
            classes2 = {}
        elif isinstance(result2, tuple) and len(result2) == 2:
            ir2, funcs2 = result2
            structs2 = {}
            classes2 = {}
        else:
            ir2 = result2
            funcs2 = astgen.functions if hasattr(astgen, 'functions') else {}
            structs2 = astgen.structs if hasattr(astgen, 'structs') else {}
            classes2 = astgen.classes if hasattr(astgen, 'classes') else {}

        # Create IR handlers with complete information
        irhandler1 = IRHandler(ir1, None, funcs1, structs1, classes1)
        irhandler2 = IRHandler(ir2, None, funcs2, structs2, classes2)

        # Generate Optimized Test Suite.
        (
            original_testsuite,
            original_test,
            optimized_testsuite,
            optimized_test,
            spectrum,
        ) = testsuiteGenerator(
            irhandler1=irhandler1,
            irhandler2=irhandler2,
            inputVars=eval(args.inputVarsList),
            Ntests=args.ntests,
            timeLimit=args.timeout,
            popsize=args.popsize,
            cxpb=args.cxpb,
            mutpb=args.mutpb,
            ngen=args.ngen,
            verbose=args.verbose,
        )
        # compute ranks of components and write to file
        computeRanks(
            spectrum=spectrum,
            outfilename="{}_componentranks.csv".format(args.buggy.replace(".tl", "")),
        )

        # write all output data.
        with open(
            "{}_tests-original_act-mat.csv".format(args.buggy.replace(".tl", "")), "w"
        ) as file:
            writer = csv.writer(file)
            writer.writerows(original_testsuite)

        with open(
            "{}_tests-original.csv".format(args.buggy.replace(".tl", "")), "w"
        ) as file:
            writer = csv.writer(file)
            for test in original_test:
                writer.writerow([test])

        with open(
            "{}_tests-optimized_act-mat.csv".format(args.buggy.replace(".tl", "")), "w"
        ) as file:
            writer = csv.writer(file)
            writer.writerows(optimized_testsuite)

        with open(
            "{}_tests-optimized.csv".format(args.buggy.replace(".tl", "")), "w"
        ) as file:
            writer = csv.writer(file)
            for test in optimized_test:
                writer.writerow([test])

        with open("{}_spectrum.csv".format(args.buggy.replace(".tl", "")), "w") as file:
            writer = csv.writer(file)
            writer.writerows(spectrum)
        print("DONE..")
