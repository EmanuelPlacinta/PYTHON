s = "abcdefghijklmnopqrstuvwxyz" * 10
n = len(s)
c = 0
i = 1

while c + i <= n:
    c += i
    i += 1
l = i - 1

start = 0
for r in range(1, l + 1):
    end = start + r
    print(s[start:end])
    start = end