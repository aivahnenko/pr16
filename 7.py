agent = (2, 2)
points = {(1, 1), (5, 5), (0, 3)}

closest = None
min_dist = 1000

for p in points:
    dist = abs(agent[0] - p[0]) + abs(agent[1] - p[1])
    if dist < min_dist:
        min_dist = dist
        closest = p

print('Ближайшая точка эвакуации:', *sorted([closest]))
print(f'Манхэттенское расстояние: {min_dist}')