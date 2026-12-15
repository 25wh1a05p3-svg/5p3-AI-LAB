from collections import deque

maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

queue = deque([[start]])
visited = [start]

while queue:
    path = queue.popleft()
    x, y = path[-1]

    if (x, y) == goal:
        print("Shortest Path:", path)
        break

    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy

        if (0 <= nx < 5 and 0 <= ny < 5 and
            maze[nx][ny] == 0 and (nx, ny) not in visited):

            visited.append((nx, ny))
            queue.append(path + [(nx, ny)])

else:
    print("No path found")
