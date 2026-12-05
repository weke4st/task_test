import sys

numbers_file = sys.argv[1]

nums = []
with open(numbers_file, "r", encoding="utf-8") as f:
    for line in f:
        for word in line.split():
            nums.append(int(word))

if len(nums) == 0:
    print(0)
else:
    nums.sort()
    target = nums[len(nums) // 2]

    moves = 0
    for x in nums:
        moves = moves + abs(x - target)

    if moves <= 20:
        print(moves)
    else:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
