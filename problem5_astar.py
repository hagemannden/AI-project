import heapq
import sys

def solve(initial_grid):
    # Convert grid to a flat tuple for state representation
    # 0 = Void, 1 = On, 2 = Off, 3 = On+Remote, 4 = Off+Remote
    start_state = tuple(cell for row in initial_grid for cell in row)
    
    def h(state):
        return sum(1 for x in state if x == 2 or x == 4)
    
    def is_goal(state):
        return h(state) == 0
    
    def get_neighbors(state):
        neighbors = []
        for i in range(25):
            if state[i] == 3 or state[i] == 4:
                r, c = i // 5, i % 5
                
                for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 5 and 0 <= nc < 5:
                        ni = nr * 5 + nc
                        
                        if state[ni] in (1, 2):
                            new_state = list(state)
                            
                            if new_state[i] == 3: new_state[i] = 1
                            elif new_state[i] == 4: new_state[i] = 2
                            
                            if new_state[ni] == 1: new_state[ni] = 4
                            elif new_state[ni] == 2: new_state[ni] = 3
                            
                            move = (r+1, c+1, nr+1, nc+1) 
                            neighbors.append((tuple(new_state), move))
        return neighbors

    pq = []
    state_id = 0
    heapq.heappush(pq, (h(start_state), 0, state_id, start_state))
    
    came_from = {start_state: None}
    g_score = {start_state: 0}
    
    while pq:
        f, g, _, current = heapq.heappop(pq)
        
        if is_goal(current):
            path = []
            curr = current
            while came_from[curr] is not None:
                prev_state, move = came_from[curr]
                path.append(move)
                curr = prev_state
            return path[::-1]
            
        if g > g_score.get(current, float('inf')):
            continue
            
        for next_state, move in get_neighbors(current):
            tentative_g = g + 1
            if tentative_g < g_score.get(next_state, float('inf')):
                g_score[next_state] = tentative_g
                came_from[next_state] = (current, move)
                f_score = tentative_g + h(next_state)
                state_id += 1
                heapq.heappush(pq, (f_score, tentative_g, state_id, next_state))
                
    return None

def main():
    lines = sys.stdin.read().splitlines()
    if not lines:
        return
    grid = []
    for line in lines[:5]:
        row = list(map(int, line.strip().split()))
        grid.append(row)
        
    path = solve(grid)
    if path:
        for m in path:
            print(f"{m[0]} {m[1]} {m[2]} {m[3]}")

if __name__ == "__main__":
    main()