"""
server.py - Lightweight REST API & Static Web Server
Built with Python standard library http.server (no external dependencies needed).
"""

import http.server
import json
import socketserver
import sys
import os
from movies_data import get_all_genres, get_all_tags, MOVIES
from recommender import RecommendationEngine

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
engine = RecommendationEngine()


class RecommenderRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP Request Handler serving static frontend files and API endpoints."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def _send_json_response(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        """Handle CORS pre-flight requests."""
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()

    def do_GET(self):
        """Handle GET endpoints."""
        if self.path == "/api/options":
            response_data = {
                "genres": get_all_genres(),
                "tags": get_all_tags(),
                "total_movies": len(MOVIES)
            }
            self._send_json_response(response_data)
        elif self.path == "/api/movies":
            movies_copy = []
            for m in MOVIES:
                item = dict(m)
                item["genres"] = sorted(list(m["genres"]))
                item["tags"] = sorted(list(m["tags"]))
                movies_copy.append(item)
            self._send_json_response({"movies": movies_copy})
        else:
            # Fallback to standard static file serving
            super().do_GET()

    def do_POST(self):
        """Handle POST recommendation calculation requests."""
        if self.path == "/api/recommend":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            
            try:
                payload = json.loads(post_data.decode("utf-8")) if post_data else {}
            except json.JSONDecodeError:
                self._send_json_response({"error": "Invalid JSON format"}, status=400)
                return

            user_genres = payload.get("user_genres", [])
            user_tags = payload.get("user_tags", [])
            search_query = payload.get("search_query", "")
            min_rating = float(payload.get("min_rating", 0.0))
            min_year = int(payload.get("min_year", 1900))
            max_year = int(payload.get("max_year", 2030))
            algorithm = payload.get("algorithm", "hybrid")
            top_n = int(payload.get("top_n", 6))

            recommendations = engine.recommend(
                user_genres=user_genres,
                user_tags=user_tags,
                search_query=search_query,
                min_rating=min_rating,
                min_year=min_year,
                max_year=max_year,
                algorithm=algorithm,
                top_n=top_n
            )

            self._send_json_response({
                "status": "success",
                "count": len(recommendations),
                "algorithm": algorithm,
                "recommendations": recommendations
            })
        else:
            self.send_error(404, "Endpoint not found")


def run_server():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), RecommenderRequestHandler) as httpd:
        print("=" * 60)
        print(f" AI Movie Recommender Server running at:")
        print(f" http://localhost:{PORT}")
        print("=" * 60)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server gracefully...")
            httpd.server_close()


if __name__ == "__main__":
    run_server()
