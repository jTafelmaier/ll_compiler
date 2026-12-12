



START ANY Main
    | To "Test, Hello, World, 00"
    | Split ", "
    | Filter Isalphabetic
    | Map Length
    | Getaverage
    | WriteToConsole

    START LIST[INTEGER] Getaverage
        | Length
        + countItems
        | To input
        | Sum
        | Dividefloat countItems

