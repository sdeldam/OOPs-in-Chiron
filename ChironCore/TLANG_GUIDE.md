# TLang Language Guide and Best Practices

## Grammar Structure

TLang programs must follow this strict order:

1. Struct definitions
2. Class definitions
3. Function definitions
4. Othe Instructions (main code)

## Naming Conventions

### Functions, Methods, Classes, and Structs

- Use proper identifiers without a leading colon
- Use camelCase for methods and functions
- Use PascalCase for classes and structs
- Examples: `class Dog`, `function createPoint`, `method getName`

## Running tests

The main directory for source files is `ChironCore`. The examples of the oops part of the kachua programs are in `examples/OOP_tests` folder.
To pass parameters (input params) for running a turtle program, use the `-d` flag. Pass the parameters as a python dictionary.

```bash
$ cd ChironCore
$ ./chiron.py -r ./example/example1.tl -d '{":x": 20, "y": 30, ":z": 20, ":p": 40}'
```

### Additional flags added

-oop, --debug_oop : This will print all the functions, structs and classes along with its methods. It will also show parent methods along with its child and other information

--test_oop flag: Calls run_all_oop_tests() to batch test all .tl files under example/OOP_tests/ . it uses MockTurtleClass to disable turtle GUI during test