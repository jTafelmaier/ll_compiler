



START ANY Main
    | To "Test, Hello, World, , 00"
    | Split ", "
    | Filter IsNotEmpty
    | Filter Isalphabetic
    | Map Length
    | Getaverage
    | WriteToConsole

    import STATISTICS

    START TEXT IsNotEmpty
        | Length
        | GreaterThan 0

    START LIST[INTEGER] Getaverage
        | Length
        + countItems
        | To input
        | Sum
        | Dividefloat countItems

START ANY Two
    | To "Second"

