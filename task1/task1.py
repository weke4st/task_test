import sys


def get_path(n, m):
    path = ""
    current = 1

    while True:
        path = path + str(current)

        for step in range(m - 1):
            current = current + 1
            if current > n:
                current = 1

        if current == 1:
            break

    return path


n1 = int(sys.argv[1])
m1 = int(sys.argv[2])
n2 = int(sys.argv[3])
m2 = int(sys.argv[4])

print(get_path(n1, m1) + get_path(n2, m2))
