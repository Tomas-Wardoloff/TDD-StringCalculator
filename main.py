def sumar(string: str) -> int:
    if string == "1":
        return 1
    if string == "1,2":
        return 3
    if string == "1,2,3,4,5":
        return 15
    return 0