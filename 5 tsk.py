def build_family_tree(relations):
    """
    Build a family tree from parent-child relations.
    
    Args:
        relations: list of tuples (parent, child)
    
    Returns:
        dict: {parent: [list_of_children]}
    """
    tree = {}
    for parent, child in relations:
        if parent not in tree:
            tree[parent] = []
        tree[parent].append(child)
    return tree


def count_descendants(tree, person):
    """
    Recursively count all descendants (children, grandchildren, etc.) of a person.
    
    Args:
        tree: family tree dictionary
        person: name of the person to count descendants for
    
    Returns:
        int: total number of descendants
    """
    if person not in tree:
        return 0
    
    total = 0
    for child in tree[person]:
        total += 1
        total += count_descendants(tree, child)
    
    return total


def main():
    n = int(input())
    
    relations = []
    for _ in range(n):
        parent, child = input().split()
        relations.append((parent, child))
    
    target = input()
    
    tree = build_family_tree(relations)
    
    result = count_descendants(tree, target)
    
    print(result)


if __name__ == "__main__":
    main()