                                #   TASK 01
graph = {
    'Arad': {'Zerind':75,'Timisoara':118,'Sibiu':140},
    'Zerind': {'Arad':75,'Oradea':71},
    'Oradea': {'Zerind':71,'Sibiu':151},
    'Timisoara': {'Arad':118,'Lugoj':111},
    'Lugoj': {'Timisoara':111,'Mehadia':70},
    'Mehadia': {'Lugoj':70,'Drobeta':75},
    'Drobeta': {'Mehadia':75,'Craiova':120},
    'Craiova': {'Drobeta':120,'Pitesti':138,'Rimnicu Vilcea':146},
    'Sibiu': {'Arad':140,'Oradea':151,'Fagaras':99,'Rimnicu Vilcea':80},
    'Fagaras': {'Sibiu':99,'Bucharest':211},
    'Rimnicu Vilcea': {'Sibiu':80,'Craiova':146,'Pitesti':97},
    'Pitesti': {'Rimnicu Vilcea':97,'Craiova':138,'Bucharest':101},
    'Bucharest': {'Fagaras':211,'Pitesti':101}
}

# Heuristic values (straight-line distance to Bucharest)
h = {
    'Arad': 366,
    'Bucharest': 0,
    'Craiova': 160,
    'Drobeta': 242,
    'Fagaras': 176,
    'Lugoj': 244,
    'Mehadia': 241,
    'Oradea': 380,
    'Pitesti': 100,
    'Rimnicu Vilcea': 193,
    'Sibiu': 253,
    'Timisoara': 329,
    'Zerind': 374
}

open_list = ['Arad']
g = {'Arad': 0}
parent = {'Arad': None}

goal = 'Bucharest'

while open_list:

    current = min(open_list, key=lambda x: g[x] + h[x])

    if current == goal:
        break

    open_list.remove(current)

    for neighbor in graph[current]:

        cost = g[current] + graph[current][neighbor]

        if neighbor not in g or cost < g[neighbor]:

            g[neighbor] = cost
            parent[neighbor] = current

            if neighbor not in open_list:
                open_list.append(neighbor)

# Reconstruct path
path = []
node = goal

while node:
    path.append(node)
    node = parent[node]

path.reverse()

print("Path:", " -> ".join(path))
print("Cost:", g[goal])


#                                 TASK 02
graph = {
    'Arad': {'Zerind':75,'Timisoara':118,'Sibiu':140},
    'Zerind': {'Arad':75,'Oradea':71},
    'Oradea': {'Zerind':71,'Sibiu':151},
    'Timisoara': {'Arad':118,'Lugoj':111},
    'Lugoj': {'Timisoara':111,'Mehadia':70},
    'Mehadia': {'Lugoj':70,'Drobeta':75},
    'Drobeta': {'Mehadia':75,'Craiova':120},
    'Craiova': {'Drobeta':120,'Pitesti':138,'Rimnicu Vilcea':146},
    'Sibiu': {'Arad':140,'Oradea':151,'Fagaras':99,'Rimnicu Vilcea':80},
    'Fagaras': {'Sibiu':99,'Bucharest':211},
    'Rimnicu Vilcea': {'Sibiu':80,'Craiova':146,'Pitesti':97},
    'Pitesti': {'Rimnicu Vilcea':97,'Craiova':138,'Bucharest':101},
    'Bucharest': {'Fagaras':211,'Pitesti':101}
}

h = {
    'Arad': 366,
    'Bucharest': 0,
    'Craiova': 160,
    'Drobeta': 242,
    'Fagaras': 176,
    'Lugoj': 244,
    'Mehadia': 241,
    'Oradea': 380,
    'Pitesti': 100,
    'Rimnicu Vilcea': 193,
    'Sibiu': 253,
    'Timisoara': 329,
    'Zerind': 374
}

open_list = ['Arad']
visited = []
parent = {'Arad': None}

goal = 'Bucharest'

while open_list:

    current = min(open_list, key=lambda x: h[x])

    if current == goal:
        break

    open_list.remove(current)
    visited.append(current)

    for neighbor in graph[current]:

        if neighbor not in visited and neighbor not in open_list:

            parent[neighbor] = current
            open_list.append(neighbor)

# Path reconstruction
path = []
node = goal

while node:
    path.append(node)
    node = parent[node]

path.reverse()

print("Path:", " -> ".join(path))


#                                 TASK 03

start = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]


# h(n) = number of misplaced tiles
def heuristic(state):

    count = 0

    for i in range(3):
        for j in range(3):

            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1

    return count


def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


# CHANGED: now also returns the name of each move
def generate_children(state):

    x, y = find_blank(state)

    moves = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]

    children = []

    for dx, dy, name in moves:

        nx = x + dx
        ny = y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:

            new_state = [row[:] for row in state]
# new_state = []            # start with an empty list
# for row in state:         # take each row of the state
#     new_row = row[:]      # copy that row
#     new_state.append(new_row)   # add the copy to the new list

            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]

            children.append((new_state, name))
            # children = [([[1,0,3],[4,2,6],[7,5,8]], "Up")]
            # ([[1,2,3],[4,5,6],[7,0,8]], "Down")
            # ([[1,2,3],[0,4,6],[7,5,8]], "Left")
            # ([[1,2,3],[4,6,0],[7,5,8]], "Right")

    return children


# NEW: print a board the nice way (0 shown as _)
def show(state):

    for row in state:
        print("  ", " ".join(str(n) if n != 0 else "_" for n in row))
# f = g + h for one card
def get_f(card):
    return card["g"] + heuristic(card["board"])

# A "card" is a small dictionary with 3 labelled things:
#   board = the puzzle picture
#   g     = how many moves made so far
#   path  = the diary of (board, move) steps taken so far
start_card = {"board": start, "g": 0, "path": [(start, None)]}

open_list = [start_card]      # the box of cards waiting to be looked at
visited = []                  # boards we have already looked at
solution = None               # will hold the answer

while len(open_list) > 0:

    # STEP 1: find the card with the smallest f = g + h
    best_card = open_list[0]
    for card in open_list:
        if get_f(card) < get_f(best_card):
            best_card = card

    # STEP 2: take that card out of the box
    open_list.remove(best_card)

    # STEP 3: is it the goal? then we are done
    if best_card["board"] == goal:
        solution = best_card["path"]
        break

    # STEP 4: otherwise, mark it as looked at and make new cards
    visited.append(best_card["board"])

    for child, move in generate_children(best_card["board"]):
        if child not in visited:
            new_card = {
                "board": child,
                "g": best_card["g"] + 1,
                "path": best_card["path"] + [(child, move)]
            }
            open_list.append(new_card)

# ------------------- PRINT THE ANSWER -------------------

if solution is None:
    print("No solution found")
else:
    print("Solved in", len(solution) - 1, "moves!\n")

    for i in range(len(solution)):
        board, move = solution[i]

        if move is None:
            print("Start:")
        else:
            print("Step", i, "- move the blank", move)

        show(board)
        print()