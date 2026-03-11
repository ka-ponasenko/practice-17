def main():
    n = int(input())
    
    antonym_dict = {}
    for _ in range(n):
        w1, w2 = input().split()
        antonym_dict[w1] = w2
        antonym_dict[w2] = w1
    
    target = input()
    print(antonym_dict.get(target, target))


if __name__ == "__main__":
    main()