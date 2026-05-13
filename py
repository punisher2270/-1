n = int(input())
a = list(map(int, input().split()))

imax = 0
imin = 0

for i in range(1, n):
    if a[i] > a[imax]:
        imax = i
    if a[i] < a[imin]:
        imin = i

l = min(imax, imin)
r = max(imax, imin)

s = 0
for i in range(l + 1, r):
    if a[i] < 0:
        s += a[i]

print(s)
