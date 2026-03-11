def main():
    """
    Count word frequencies and display in descending order.
    """
    text = input()
    
    freq_dict = {}
    
    for word in text.split():
        if word in freq_dict:
            freq_dict[word] += 1
        else:
            freq_dict[word] = 1
    
    items = []
    for word, count in freq_dict.items():
        items.append((word, count))
    
    items = sorted(freq_dict.items(), key=lambda item: item[1], reverse=True)
    
    for word, count in items:
        print(f"{word} - {count}")


if __name__ == "__main__":
    main()