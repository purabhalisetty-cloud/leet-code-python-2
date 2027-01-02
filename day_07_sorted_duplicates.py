def unique(values):
    result = []
    for value in values:
        if not result or result[-1] != value:
            result.append(value)
    return result

print(unique([1, 1, 4]))
