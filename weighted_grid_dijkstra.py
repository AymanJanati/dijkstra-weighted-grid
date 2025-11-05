import numpy as np

# Step 1: Grid Modeling (Numpy)
# Create the cost grid using numpy.array 2D
grid_costs = np.array([[1, 1, 1, 1, 1, 1, 1],
                       [1, 3, 1, 2, 1, 1, 1],
                       [1, 1, 2, 1, 1, 3, 1],
                       [1, 2, 1, 1, 1, 1, 1],
                       [1, 1, 1, 3, 1, 2, 1],
                       [1, 1, 2, 1, 1, 1, 1],
                       [1, 3, 1, 1, 2, 1, 1],
                       [1, 1, 1, 1, 1, 3, 1],
                       [1, 1, 1, 1, 1, 1, 1]])

# Define START and END coordinates
START = (0, 0)
END = (8, 6)

# Step 2: Algorithm Initialization (Data Structures)
# Create a distances matrix (np.array of same size as grid) initialized to +inf everywhere
distances = np.full(grid_costs.shape, float('inf'))
# Except at START cell (initialized to 0)
distances[START] = 0

# Create visited set to store coordinates of already processed nodes
visited = set()

# Create priority_queue list initially containing (0, START)
priority_queue = [(0, START[0], START[1])]

# Bonus: Create predecessors dict to store the path
predecessors = {}

# Step 3: Main Dijkstra Loop (while, for, if)
# Create while loop that runs as long as priority_queue is not empty
while priority_queue:
    # In the loop:
    # 1. Sort priority_queue and extract node with lowest cost (current node)
    priority_queue.sort()
    current_cost, x, y = priority_queue.pop(0)
    current = (x, y)

    # 2. If current is in visited, continue (skip iteration)
    if current in visited:
        continue

    # 3. Add current to visited
    visited.add(current)

    # 4. If current is END, stop loop (break)
    if current == END:
        break

    # 5. Neighbor traversal: For each valid neighbor of current:
    # Directions: up, down, left, right
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nx, ny = x + dx, y + dy

        # Check if neighbor is within grid bounds
        if 0 <= nx < grid_costs.shape[0] and 0 <= ny < grid_costs.shape[1]:
            neighbor = (nx, ny)

            # Calculate new_cost = distances[current] + grid_costs[neighbor]
            new_cost = distances[current] + grid_costs[neighbor]

            # If new_cost < distances[neighbor]:
            if new_cost < distances[neighbor]:
                # Update distances[neighbor] = new_cost
                distances[neighbor] = new_cost
                # Add (new_cost, neighbor) to priority_queue
                priority_queue.append((new_cost, nx, ny))
                # Update predecessors[neighbor] = current
                predecessors[neighbor] = current

# Step 4: Path Reconstruction and Display (while, list, print)
# Display total cost, which is distances[END]
print(f"Total cost: {distances[END]}")

# Starting from END, reconstruct path using predecessors dict until reaching START
path = []
current = END

while current != START:
    path.append(current)
    current = predecessors[current]

path.append(START)
path.reverse()

# Store this path in a list and display it
print(f"Optimal path: {path}")
