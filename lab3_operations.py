n, m = 15, 4
print(n, "+", m, "=", n + m)
print(n, "-", m, "=", n - m)
print(n, "*", m, "=", n * m)
print(n, "/", m, "=", n / m)
print(n, "//", m, "=", n // m)
print(n, "%", m, "=", n % m)
print(n, "**", m, "=", n ** m)
print("2 ** 3 ** 2 =", 2 ** 3 ** 2)

grand, petit = 20, 15
print(grand == petit, grand != petit, grand < petit, sep="\n")
print(grand > petit, grand <= petit, grand >= petit, sep="\n")
print("abc" < "abd")
print(0.1 + 0.2 == 0.3)
print(abs(0.1 + 0.2 - 0.3) < 1e-9)

age, permis, casier_vierge = 22, True, False
print("Peut conduire :", age >= 18 and permis)
print("Peut louer une voiture :", age >= 21 or permis and casier_vierge)
print("Sanction :", not casier_vierge)
