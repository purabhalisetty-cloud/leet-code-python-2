def digit_total(n):
    if n < 10:
        return n * (n + 1) // 2
    prefix, last = divmod(n, 10)
    complete = 10 * digit_total(prefix - 1) + 45 * prefix
    partial = (last + 1) * sum(map(int, str(prefix)))
    return complete + partial + last * (last + 1) // 2

print(digit_total(12))
