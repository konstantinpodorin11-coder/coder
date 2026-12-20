#Вариант 21

k1, m, k2, p2, n2 = map(int, input().split())

results = []

for k in range(1, max(k1, k2) + 2):
    a = (k2 - 1) // k

    p = a // m + 1
    n = a % m + 1

    if p == p2 and n == n2:
        b = (k1 - 1) // k

        p1 = b // m + 1
        n1 = b % m + 1

        results.append((p1, n1))

if len(results) == 0:
    print(-1, -1)
else:
    p_values = set(x[0] for x in results)
    n_values = set(x[1] for x in results)

    p1 = p_values.pop() if len(p_values) == 1 else 0
    n1 = n_values.pop() if len(n_values) == 1 else 0

    print(p1, n1)
