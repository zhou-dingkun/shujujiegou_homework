def can_depart(n, order):
    if len(order) != n:
        return False
    track = []
    next_car = 1
    for target in order:
        while next_car <= n and next_car <= target:
            track.append(next_car)
            next_car += 1

        if not track or track[-1] != target:
            return False
        track.pop()
    return True
def main():
    n = int(input())
    order = list(map(int, input().split()))
    print("YES" if can_depart(n, order) else "NO")
if __name__ == "__main__":
    main()
