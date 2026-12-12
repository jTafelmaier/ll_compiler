

## .ONE

#### A programming language with:
- unified syntax
- simplicity / intuitive readability
- safety features
- capability of extensive automatic parallelization

#### Unified syntax:
```
OPERATION NAME              PYTHON (inconsistent)                NEW LANGUAGE (unified)
----------------------------------------------------------------------------------------------------
binary operators            X + 2                                X | add 2
unary operators             not X                                X | not
function calls              function(X)                          X | function
method calls                X.method()                           X | method
indexing                    X[0]                                 X | atIndex 0
slicing                     X[1:]                                X | slice 1
overwrite                   X[0] = 42                            X | overwriteAt 0 42
delete                      del X[0]                             X | deleteAt 0
list comprehension map      [x**2 for x in X]                    X | map square
list comprehension filter   [x for x in X if x > 10]             X | filter (isGreaterThan 10)
```

#### Example:
```
START ANY Main
    | To "Test, Hello, World, "
    | Split ", "
    | Filter IsNotEmpty
    | Map Length
    | Getaverage
    | WriteToConsole

    START TEXT IsNotEmpty
        | Length
        | GreaterThan 0

START LIST[INTEGER] Getaverage
    | Length
    + countItems
    | To input
    | Sum
    | Dividefloat countItems
```

