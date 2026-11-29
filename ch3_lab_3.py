def can_depart(n, order):
    if len(order) != n:
        return False

    track = []
    next_car = 1
    for target in order:
        # 目标车厢还未进站时，先让它和它前面的车厢依次入栈。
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
