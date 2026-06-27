def solve(data: list[int]) -> bool:
    direction = (data[1]-data[0])>0
    for i in range(len(data)-1):
        if ((data[i+1] - data[i]) > 0) != direction:
            return False
        if not (1 <= abs(data[i+1] - data[i]) <= 3):
            return False
    return True

def main():
    # filename = "sample.txt"
    filename = "input.txt"
    count = 0
    with open(filename, "r") as file:
        for line in file:
            data = list(map(int, line.strip().split()))
            count += solve(data)
    print(count)

if __name__ == "__main__":
    main()