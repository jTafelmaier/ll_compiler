

## .ONE

#### A programming language with:
- unified syntax
- simplicity / intuitive readability
- safety features
- capability of extensive automatic parallelization

#### Unified syntax:
```
OPERATION NAME                  PYTHON (inconsistent)                NEW LANGUAGE (unified)
----------------------------------------------------------------------------------------------------
binary operators                X + 2                                X | Add 2
unary operators                 not X                                X | Not
function calls                  Function(X)                          X | Function
method calls                    X.Method()                           X | Method
indexing                        X[0]                                 X | AtIndex 0
slicing                         X[1:]                                X | Slice 1
overwrite                       X[0] = 42                            X | OverwriteAt 0 42
delete                          del X[0]                             X | DeleteAt 0
list comprehension map          [x**2 for x in X]                    X | Map Square
list comprehension filter       [x for x in X if x > 10]             X | Filter (GreaterThan 10)
```

#### Example:
```
START ANY Main
    | To "Test, Hello, World, "
    | Split ", "
    | Filter IsNotEmpty
    | Map Length
    | GetAverage
    | WriteToConsole

    START TEXT IsNotEmpty
        | Length
        | GreaterThan 0

START LIST[INTEGER] GetAverage
    | Length
    + countItems
    | To input
    | Sum
    | DivideFloat countItems
```

