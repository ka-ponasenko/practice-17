def main():
    n = int(input())
    
    antonym_dict = {}
    for _ in range(n):
        w1, w2 = input().split()
        antonym_dict[w1] = w2
        antonym_dict[w2] = w1
    
    target = input().split()
    translated_words = [] 
    for word in target:
        translated_words.append(antonym_dict.get(word, word))  
    
    result = ' '.join(translated_words) 
    print(result)

if __name__ == "__main__":
    main()