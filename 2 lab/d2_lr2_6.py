n = int(input("Введите n: "))

matrix = [[0] * n for _ in range(n)]

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

row = n // 2
col = n // 2
matrix[row][col] = 1

num = 2
step = 1
dir_idx = 0

while num <= n * n:
    for _ in range(2):
        dr, dc = directions[dir_idx % 4]
        for _ in range(step):
            if num > n * n:
                break
            row += dr
            col += dc
            matrix[row][col] = num
            num += 1
        dir_idx += 1
    step += 1

for r in matrix:
    print(" ".join(f"{x:2d}" for x in r))