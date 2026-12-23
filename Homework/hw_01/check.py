from itertools import product


def bits(a, b, c):
    return (int(not (a & b)) | int(not (a | c)),
            (a & b) | (int(not b) & c),
            (a & b) | int(not c))


def logic(a, b, c):
    return (not (a and b) or not (a or c),
            (a and b) or (not b and c),
            (a and b) or not c)


print('A B C | F1 F2 F3 | Логические значения')
for row in product((0, 1), repeat=3):
    binary = bits(*row)
    boolean = logic(*map(bool, row))
    assert binary == tuple(map(int, boolean))
    print(*row, '|', *binary, '|', *boolean)

print('Для 3, 8, 4 с оператором not:', bits(3, 8, 4))
a, b, c = 3, 8, 4
mask = 0b1111
print('Инверсия в пределах четырёх бит:',
      (~(a & b) | ~(a | c)) & mask,
      (a & b) | (~b & c),
      ((a & b) | ~c) & mask)
