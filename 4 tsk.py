def build_reverse_dict(n):
    """
    Build a dictionary that maps each object to its shape.
    
    This function reads n lines from input, where each line contains
    a shape name followed by objects of that shape. It creates a
    reverse mapping where each object becomes a key and its shape
    becomes the value.
    
    Args:
        n (int): Number of shape lines to read
        
    Returns:
        dict: A dictionary with objects as keys and shapes as values
              Example: {'дыня': 'овальный', 'яблоко': 'круглый'}
    """
    object_to_shape = {}
    for _ in range(n):
        words = input().split()
        
        shape = words[0]
        
        objects = words[1:]
        
        for obj in objects:
            object_to_shape[obj] = shape
    
    return object_to_shape


def main():
    """
    Main function to orchestrate the program flow.
    
    Reads the number of shape lines, builds a reverse dictionary,
    and finds the shape of the target object.
    """
    n = int(input())
    
    object_to_shape = build_reverse_dict(n)
    
    target = input()
    
    print(object_to_shape.get(target, "Не найдено"))


if __name__ == "__main__":
    main()