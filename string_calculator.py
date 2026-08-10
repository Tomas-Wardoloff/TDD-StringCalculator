def sumar(string: str) -> int:
    if string == "":
        return 0
    
    numbers = string.split(",")
    total = 0
    for number in numbers:
        total += int(number)
    return total