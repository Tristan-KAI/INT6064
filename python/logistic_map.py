# Logistic Map — how many fish can we harvest sustainably?
# Rule:  next = r * P * (1 - P)   (growth x environmental resistance)
import matplotlib.pyplot as plt

# ---------------------------------------------------------------
# 1) Naive idea: if fish only reproduce, the population explodes.
# ---------------------------------------------------------------
r = 1.5
P = [0.1]
for _ in range(30):
    P.append(r * P[-1])                 # unlimited growth (no limit)
plt.figure(figsize=(9, 3.5))
plt.plot(P, '.-', color='#dc2626')
plt.title('1) Naive: unlimited growth (impossible)')
plt.xlabel('Generation'); plt.ylabel('P (fraction of pond)'); plt.ylim(0, 3)
plt.show()

# ---------------------------------------------------------------
# 2) Add carrying capacity: (1 - P) is the environmental resistance.
# ---------------------------------------------------------------
r = 2.8
P = [0.1]
for _ in range(40):
    P.append(r * P[-1] * (1 - P[-1]))   # growth x spare space
plt.figure(figsize=(9, 3.5))
plt.plot(P, '.-', color='#2563eb')
plt.title('2) With carrying capacity: settles at P* = %.3f' % (1 - 1 / r))
plt.xlabel('Generation'); plt.ylabel('P (fraction of pond)'); plt.ylim(0, 1)
plt.show()

# ---------------------------------------------------------------
# 3) The full picture: carrying capacity P* = 1 - 1/r.
# ---------------------------------------------------------------
rs = [i / 100 for i in range(100, 301)]     # r from 1.0 to 3.0
Ps = [1 - 1 / x for x in rs]
plt.figure(figsize=(9, 5))
plt.plot(rs, Ps, color='#2563eb')
plt.axvline(2.8, color='#dc2626', linestyle='--')
plt.title('3) Bigger r -> higher carrying capacity P* = 1 - 1/r')
plt.xlabel('r (growth rate)'); plt.ylabel('P* (steady population)'); plt.ylim(0, 1)
plt.show()

# ---------------------------------------------------------------
# 4) Sustainable harvesting: sell less than the growth.
# ---------------------------------------------------------------
def harvest(r, h, P0=0.5, gens=100):
    P = [P0]
    for _ in range(gens):
        P.append(max(0.0, r * P[-1] * (1 - P[-1]) - h))
    return P

K = 1000                        # a full pond holds 1000 fish
r = 2.8
h_max = (r - 1) ** 2 / (4 * r)  # maximum sustainable harvest
print('r = %.1f: max sustainable harvest = %.3f of the pond' % (r, h_max))
print('   = about %d fish/year (never more than 1/3)' % round(h_max * K))

plt.figure(figsize=(9, 5))
for h in [0.0, 0.1, h_max, 0.3]:
    plt.plot(harvest(r, h), '.-', label='h = %.2f' % h)
plt.title('4) Harvest less than growth -> sustainable; too much -> collapse')
plt.xlabel('Generation'); plt.ylabel('P'); plt.ylim(-0.02, 1); plt.legend()
plt.show()

# Try: change r and h. When does the pond collapse?
