def count_tree_squares(grid):
    # Count the number of squares formed by trees in the grid
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0 # Determine the number of columns in the grid, handling the case where the grid may be empty
    count = 0

    # Iterate through each cell in the grid to find the top-left corner of potential squares
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                # Determine the maximum possible size of the square based on the current position
                max_d = min(rows - 1 - r, cols - 1 - c)
                for d in range(1, max_d + 1):
                    # Check if the other three corners of the square are also trees
                    if (grid[r][c + d] == '#' and
                        grid[r + d][c] == '#' and
                        grid[r + d][c + d] == '#'):
                        count += 1
    return count

with open("Day 3/dataset.txt", "r") as f:
    # Read the grid from the dataset file, stripping whitespace and ignoring empty lines
    grid = [line.strip() for line in f if line.strip()]

print("Total squares:", count_tree_squares(grid))