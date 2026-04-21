def water_jug_problem():
    jug1_capacity = 4
    jug2_capacity = 3

    visited = set()
    queue = [(0, 0)]   

    while queue:
        jug1, jug2 = queue.pop(0)

        if (jug1, jug2) in visited:
            continue

        visited.add((jug1, jug2))
        print(jug1, jug2)

        if jug1 == 2 or jug2 == 2:
            print("Goal reached!")
            return

        states = [
            (jug1_capacity, jug2),   
            (jug1, jug2_capacity),   
            (0, jug2),               
            (jug1, 0),               
            (min(jug1 + jug2, jug1_capacity),
             jug2 - (min(jug1 + jug2, jug1_capacity) - jug1)),  
            (jug1 - (min(jug1 + jug2, jug2_capacity) - jug2),
             min(jug1 + jug2, jug2_capacity))   
        ]

        for state in states:
            if state not in visited:
                queue.append(state)

water_jug_problem()
