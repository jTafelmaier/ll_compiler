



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

