def read_graph():
    """
    Read input data and build the graph.

    Returns:
        tuple: (graph, start_city, end_city)
            - graph: dictionary representing undirected weighted graph
            - start_city: starting point for path finding
            - end_city: destination point for path finding
    """
    n = int(input())
    m = int(input())

    graph = {}

    for _ in range(m - 1):
        city1, city2, distance = input().split()
        distance = int(distance)

        if city1 not in graph:
            graph[city1] = {}
        if city2 not in graph:
            graph[city2] = {}

        graph[city1][city2] = distance
        graph[city2][city1] = distance

    start, end = input().split()

    return graph, start, end


def find_shortest_path(graph, start, end):
    """
    Find shortest distance between start and end cities using Dijkstra's algorithm.

    Args:
        graph (dict): Adjacency list representation of the graph
        start (str): Starting city name
        end (str): Destination city name

    Returns:
        float: Shortest distance between start and end cities
    """
    distances = {city: float('inf') for city in graph}
    distances[start] = 0 
    visited = set()

    while len(visited) < len(graph):
        current_city = None
        min_distance = float('inf')

        for city in graph:
            if city not in visited and distances[city] < min_distance:
                min_distance = distances[city]
                current_city = city

        if current_city is None:
            break

        visited.add(current_city)

        for neighbor, road_distance in graph[current_city].items():
            if neighbor not in visited:
                new_distance = distances[current_city] + road_distance
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance

    return distances[end]


def main():
    """
    Main function to orchestrate the program flow.
    """
    graph, start, end = read_graph()

    shortest_distance = find_shortest_path(graph, start, end)

    print(shortest_distance)


if __name__ == "__main__":
    main()