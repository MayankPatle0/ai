import random

N = 8

def random_state():
    return [random.randint(0, N-1) for _ in range(N)]

def heuristic(state):
    attacks = 0
    for i in range(N):
        for j in range(i+1, N):
            if state[i] == state[j]:
                attacks += 1
            if abs(state[i] - state[j]) == abs(i - j):
                attacks += 1
    return attacks

def get_best_neighbor(state):
    best = state[:]
    min_h = heuristic(state)

    for col in range(N):
        for row in range(N):
            if state[col] != row:
                new_state = state[:]
                new_state[col] = row
                h = heuristic(new_state)

                if h < min_h:
                    best = new_state[:]
                    min_h = h

    return best, min_h

def hill_climbing():
    current = random_state()

    while True:
        current_h = heuristic(current)
        next_state, next_h = get_best_neighbor(current)

        if next_h >= current_h:
            return current, current_h

        current = next_state

def solve():
    while True:
        state, h = hill_climbing()
        if h == 0:
            return state

def print_board(state):
    for i in range(N):
        row = ['.'] * N
        row[state[i]] = 'Q'
        print(' '.join(row))
    print()

solution = solve()
print("Solution:", solution)
print_board(solution)