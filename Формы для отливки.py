f = open('Input5.txt', 'r')
sp = [i.split() for i in f if i.strip()]
f.close()
n = int(sp[0][0])
sl = {}
for i in range(n + 1, 3 * n + 1):
    st = sp[i]
    u = ''.join(st[0:5])
    m = ''.join(st[5:10])
    w = ''.join(st[10:15])
    sl[u + m + w] = i - n
    sl[w[::-1] + m[::-1] + u[::-1]] = i - n
f = open('Output.txt', 'w')
for i in range(1, n + 1):
    st = sp[i]
    a = ''.join(st[0:5])
    b = ''.join(st[5:10])
    c = ''.join(st[10:15])
    d = ''.join(st[15:20])
    for q in range(8):
        if q == 4:
            a, b, c, d = a[::-1], d[::-1], c[::-1], b[::-1]
        k1 = a + d + c
        k2 = a[::-1] + b[::-1] + c[::-1]
        if k1 in sl and k2 in sl and sl[k1] != sl[k2]:
            p1, p2 = sl[k1], sl[k2]
            if p1 > p2:
                p1, p2 = p2, p1
            f.write(f'{p1} {p2}\n')
            break
        a, b, c, d = b, c, d, a
f.close()
