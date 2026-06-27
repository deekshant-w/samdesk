def solve(data: list[int], dampnerAvailable: bool = True) -> bool:
    direction = (data[1]-data[0])>0
    for i in range(len(data)-1):
        check1 = ((data[i+1] - data[i]) > 0) != direction
        check2 = not (1 <= abs(data[i+1] - data[i]) <= 3)
        if check1 or check2:
            if dampnerAvailable:
                dampnerAvailable = False
                subset = data[:]
                del subset[i]
                if solve(subset, dampnerAvailable):
                    return True
                
                subset = data[:]
                del subset[i+1]
                if solve(subset, dampnerAvailable):
                    return True
                
                if i > 0:
                    subset = data[:]
                    del subset[i-1]
                    if solve(subset, dampnerAvailable):
                        return True
                return False
            else:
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