
def main():
    with open("input.txt", "r") as file:
        data = file.read().strip()

    data_list = list(data)

    result = 0
    last_position = "r"
    order = ["r", "o", "y", "g", "b", "v"]
    counts = [data.count(char) for char in order]
    for _ in data_list:
        last = order.index(last_position)
        for step in range(len(order)):
            candidate = (last - step) % len(order)
            if counts[candidate] > 0:
                break
        counts[candidate] -= 1
        position = order[candidate]
        if order.index(last_position) >= order.index(position):
            result += len(order) - order.index(last_position) + order.index(position)
        else:
            result += order.index(position) - order.index(last_position)
        last_position = position

    print(result)
if __name__ == "__main__":
    main()