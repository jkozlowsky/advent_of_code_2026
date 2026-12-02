def main():
    with open("input.txt", "r") as file:
        data = file.read()

    data = data.split("\n")

    data = [x for x in data if x != ""]

    data_dict = {}

    for x in data:
        if x not in data_dict:
            data_dict[x] = data.count(x)
        else:
            continue
    top_3 = sorted(data_dict.items(), key=lambda x: x[1], reverse=False)[:3]
    print(top_3)

    result = 1
    for key, _ in top_3:
        result *= int(key)

    print(result)

if __name__ == "__main__":
    main()