student_names = ["영희", "현준", "딩코", "코딩"]
print(student_names)
student_heights = [166, 198, 188, 175]
print(student_heights)
def get_180_over_idexes(heights):
    result = []
    for i in range(len(heights)):
        height = heights[i]
        print(i, result, height)
        if height > 180:
            print("is over 180", i, result, height)
            result.append(i)
            print("is over 180", i, result, height)

    return result

over_indexes = get_180_over_idexes(student_heights)
print("over_indexes is", over_indexes)

for i in over_indexes:
    print("i is", i)
    print(student_names[i])