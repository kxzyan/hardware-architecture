from itertools import product

for a, b, c, d in product((0, 1), repeat=4):
    assert ((1-a) & b | a & (1-b)) == (a ^ b)
    chain = (a & (1-b)) | (b & (1-c)) | (c & (1-d))
    assert chain == int(a > b or b > c or c > d)
    first = 1 - (((1-a) | c) ^ (a & (1-b)))
    assert first == (a & (b ^ c))
    second = (1 - (a & ((1-b) | c))) | d
    assert second == ((1-a) | (b & (1-c)) | d)
    s = a ^ b ^ c
    carry = (a & b) | ((a ^ b) & c)
    assert a + b + c == s + 2 * carry
    print(a,b,c,d,'|',first,second,'|',s,carry)
