import sys
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "day3-input.txt"


def parse(text: str) -> list[list[str]]:
    return [[tree for tree in line] for line in text.split()]



# The Plan:
# Step 1. Walk through the forest along a row
# Step 2. when you encounter a tree look for all trees in front of you.
# Step 3. for each tree determine distance
# Step 4. Look down from each node same distance and if there is one Square found.
#
#
#
#
#
#
def square_check(potential_square:tuple[int,int,int],forest:list[list[str]]) -> bool:

    row_number = potential_square[0]
    left_col = potential_square[1]
    right_col = potential_square[2]
    
    side_length = abs(right_col - left_col)

    if row_number + side_length > len(forest)-1:
        return False
    bottom_left_corner = forest[row_number+side_length][left_col]
    bottom_right_corner = forest[row_number+side_length][right_col]

    print(f"checking forest[{row_number+side_length}][{left_col}] = [{bottom_left_corner}]...")
    print(f"checking forest[{row_number+side_length}][{right_col}] = [{bottom_right_corner}]...")


    if bottom_left_corner == "#" and bottom_right_corner == "#p":
        print(f"Square Found:({row_number},{left_col}),({row_number},{right_col}),({row_number+side_length},{left_col}),({row_number+side_length},{right_col})")
        return True
    else:
        return False
# Correct Square in current case is
# 0,0 - 0,3
# 2,0 - 2,3


def part1(forest: list[list[str]]):
    square_options = []
    for row_number,row in enumerate(forest):
        for tree_number, tree in enumerate(row):
            if tree == "#":
                rest_of_row = row[tree_number+1:]
                for corner_number,potential_corner in enumerate(rest_of_row):
                    if potential_corner == "#":
                        square_options.append((row_number,tree_number,tree_number+1+corner_number))
        # Now we have found all potential Squares
    print(square_options)
    square_count = 0
    for option in square_options:
        # print()
        if square_check(option,forest) == True:
            square_count +=1


                    


    return square_count

# Issue with Part 1:
# rotation is possible SO...
# 1. Find all "#"
# 2. for each "#" check vert and horz distance from each other one
# 3. square check those indicies
# 

# Example 1:
# Row,Col
# 0,1 - 1,4
# horz_dist = 3
# Vert_dist = 1
# Bottom left SHOULD BE
# 3,0

def square_check_any_rotation(node1:tuple[int,int],node2:tuple[int,int],forest: list[list[str]]):
    
    
    row_dist = abs(node1[0]-node2[0])
    col_dist = abs(node1[1]-node2[1])

    # print(f"horizontal distance = {row_dist}")
    # print(f"vert distance = {col_dist}")

    bottom_left_row = node1[0]-col_dist
    bottom_left_col = node1[1]+row_dist

    # print(f"bottom_left_col = {bottom_left_col}")
    # print(f"bottom_left_row = {bottom_left_row}")

    if bottom_left_row not in range(0,len(forest)) or bottom_left_col not in range(0,len(forest)):
        return None

    bottom_left_corner = forest[bottom_left_row][bottom_left_col]
    # print(f"bottom_left coordinates: {bottom_left_col},{bottom_left_row} = {bottom_left_corner}")




    bottom_right_row = node2[0]-col_dist
    bottom_right_col = node2[1]+row_dist

    if bottom_right_row not in range(0,len(forest)) or bottom_right_col not in range(0,len(forest)):
        return None

    bottom_right_corner = forest[bottom_right_row][bottom_right_col]
    # print(f"bottom_left coordinates: {bottom_right_row},{bottom_right_col} = {bottom_right_corner}")

    if bottom_left_corner == "#" and bottom_right_corner == "#":
        print(f"Square Found!")
        return (node1,node2,(bottom_left_row,bottom_left_col),(bottom_right_row,bottom_left_col))
    else:
        return None

def part2(forest: list[list[str]]) -> int:

    square_count = 0
    square_options = []
    tree_locations = []
    for row_number,row in enumerate(forest):
        for tree_number, tree in enumerate(row):
            if tree == "#":
                tree_locations.append((row_number,tree_number))

    print(tree_locations)
    square_locations = []
    # Now I have all tree locations
    for tree_loc in tree_locations:
        for other_tree in tree_locations:
            if tree_loc == other_tree:
                continue
            else:
                square = square_check_any_rotation(tree_loc,other_tree,forest)
                print(square)
                if square is not None:
                    if square_locations is []:
                        square_locations.append([square])
                    else:
                        for existing_square in square_locations:
                            print(square_locations)
                            if square[0] in existing_square and square[1] in existing_square and square[2] in existing_square and square[3] in existing_square:
                                print("Matches Existing!")
                            else:
                                square_locations.append([square])

    print(square_locations)
    return len(square_locations)


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else INPUT_FILE
    data = parse(path.read_text())
    # print("Part 1:", part1(data))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
