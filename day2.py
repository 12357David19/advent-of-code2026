import sys
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "day2-input.txt"

PATH_PATTERN = "roygbv"




def parse(text: str) -> str:
    return text.strip()


def compute_furthest(current_char:str,remaining_input:str) -> tuple[str,int]:

    distances = []

    double_pattern = PATH_PATTERN + PATH_PATTERN

    # Step 1: Find where we are in the pattern
    index = 0
    for current_location in double_pattern:
        index +=1
        if current_location == current_char:
            break
    # Now index is properly set to first iteration of letters


    # Step 2: Create Dictionary of distances
    for letter in PATH_PATTERN:
        distance = 1
        for current_location in double_pattern[index:]:
            if current_location == letter:
                distances.append((letter, distance))
                break
            else:
                distance +=1

    # Step 3: Determine furthest away remaining character
    distances_sorted = sorted(distances,key=lambda x: x[1],reverse=True)
    # if max_dist_char not in remaining_input:
    for letter,distance in distances_sorted:
        if letter in remaining_input:
            return letter,distance
    raise ValueError("Not found")


def part2(data: str):
    # TODO
    index = 0
    working_data = data
    
    # for i,x in enumerate(working_data):
    #     if x == 'r':
    #         index = i
    #         break
    
    current_location = 'r' # "r"
    print(index)
    final_distance = 0
    while working_data != "":
        print(f"{current_location},{working_data}")
        letter,distance = compute_furthest(current_location,working_data)
        current_location = letter
        final_distance += distance
        for i,x in enumerate(working_data):
            if x == letter:
                index = i
                break
        working_data = working_data[:index] + working_data[index + 1:] 

    return final_distance

def part1(data: str):

    index = 0
    stop_condition = len(data) -1
    current_waypoint = data[index]
    distance_traveled = 1
    full_distance = 0


    while True:
        if index > stop_condition:
            print("Robot taking a break.")
            break
        
        current_waypoint = data[index]

        if distance_traveled == 1 and index == 0:
            path_pattern = PATH_PATTERN[1:]
        else:
            path_pattern = PATH_PATTERN

        for x in path_pattern:
            print(f"Current letter = {x},current_waypoint={current_waypoint},current_distance_traveled={distance_traveled}")
            
            
            if index > stop_condition:
                break
            if x == current_waypoint:
                full_distance += distance_traveled
                print(f"Waypoint reached. walked {distance_traveled} to find {x}")
                distance_traveled = 1
                index +=1
                if index > stop_condition:
                    break
                current_waypoint = data[index]
            else:
                distance_traveled += 1
    return full_distance


# 3270 RIGHT answer

# def part1(data: str):
#     index = 0
#     pos = 1
#     stop_condition = len(data) -1
#     distance_traveled = 1
#     full_distance = 0

#     while index < stop_condition:
#         current_waypoint = data[index]
#         current_location = PATH_PATTERN[pos% len(PATH_PATTERN)]
#         print(f"Current letter = {current_location},current_waypoint={current_waypoint},current_distance_traveled={distance_traveled}")
#         if current_location == current_waypoint:
#             print(f"Waypoint reached. walked {distance_traveled} to find {current_location}")
#             full_distance += distance_traveled
#             distance_traveled  = 1
#             index +=1

#         else:
#             distance_traveled +=1
#         pos +=1



#     return full_distance







def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else INPUT_FILE
    data = parse(path.read_text())
    print("Part 1:", part1(data))
    # print("compute_furthest r dict:", compute_furthest("r","ooooyyygv"))
    print("Part 2:", part2(data))


if __name__ == "__main__":
    main()
