from itertools import permutations
import matplotlib.pyplot as plt

weights = [
    [0,360,390,500,470,220,180,430,110,600,450,320],
    [360,0,680,820,170,540,520,720,390,450,620,650],
    [390,680,0,160,500,130,230,120,310,420,210,270],
    [500,820,160,0,650,270,350,180,430,550,260,190],
    [470,170,500,650,0,400,560,570,420,520,580,650],
    [220,540,130,270,400,0,120,160,190,480,250,220],
    [180,520,230,350,560,120,0,280,100,530,370,150],
    [430,720,120,180,570,160,280,0,350,390,100,300],
    [110,390,310,430,420,190,100,350,0,570,390,230],
    [600,450,420,550,520,480,530,390,570,0,300,600],
    [450,620,210,260,580,250,370,100,390,300,0,350],
    [320,650,270,190,650,220,150,300,230,600,350,0]
]


def path_cost(mat, seq):
    size = len(seq)
    return sum(mat[seq[idx]][seq[(idx + 1) % size]] for idx in range(size))


# ======= Brute force ==========
num_cities = len(weights)
opt_path = list(range(num_cities))
opt_cost = path_cost(weights, opt_path)
progress = [opt_cost]

for rest in permutations(range(1, num_cities)):
    if rest[0] > rest[-1]:
        continue
    cand_cost = weights[0][rest[0]] + weights[rest[-1]][0]
    for k in range(num_cities - 2):
        cand_cost += weights[rest[k]][rest[k + 1]]
    if cand_cost < opt_cost:
        opt_cost = cand_cost
        opt_path = [0] + list(rest)
        progress.append(opt_cost)

print(opt_path, opt_cost)

plt.plot(progress, marker="o")
plt.title("Brute Force")
plt.xlabel("Improvement step")
plt.ylabel("Cost")
plt.grid(True)
plt.show()

