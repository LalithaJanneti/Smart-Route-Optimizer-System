from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import heapq

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html')

# Graph with coordinates (lat, lon)
graph = {
    "Hyderabad": {"Secunderabad": 4, "Gachibowli": 8},
    "Secunderabad": {"Hyderabad": 4, "Begumpet": 3},
    "Gachibowli": {"Hyderabad": 8, "Hitech City": 2},
    "Begumpet": {"Secunderabad": 3, "Hitech City": 5},
    "Hitech City": {"Gachibowli": 2, "Begumpet": 5}
}

coordinates = {
    "Hyderabad": [17.3850, 78.4867],
    "Secunderabad": [17.4399, 78.4983],
    "Gachibowli": [17.4401, 78.3489],
    "Begumpet": [17.4448, 78.4620],
    "Hitech City": [17.4483, 78.3915]
}


def dijkstra(start, end):
    pq = [(0, start, [])]
    visited = set()

    while pq:
        dist, node, path = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        path = path + [node]

        if node == end:
            return dist, path

        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(pq, (dist + weight, neighbor, path))

    return float("inf"), []


@app.route('/route', methods=['POST'])
def get_route():
    data = request.json
    source = data.get('source')
    destination = data.get('destination')

    if source not in graph or destination not in graph:
        return jsonify({"error": "Invalid city name"}), 400

    distance, path = dijkstra(source, destination)
    route_coords = [coordinates[node] for node in path]

    return jsonify({
        "distance": distance,
        "path": path,
        "coordinates": route_coords
    })


if __name__ == '__main__':
    app.run()