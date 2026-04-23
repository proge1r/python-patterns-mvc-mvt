class MovieModel:
    def __init__(self):
        self.movies = {
            "1": {
                "title": "Inception",
                "genre": "Sci-Fi",
                "director": "Christopher Nolan",
                "year": 2010,
                "duration": "148 min",
                "studio": "Warner Bros.",
                "actors": [
                    {"name": "Leonardo DiCaprio", "role": "Cobb"},
                    {"name": "Joseph Gordon-Levitt", "role": "Arthur"}
                ]
            }
        }

    def get_all_movies(self):
        return self.movies

    def get_movie(self, mid):
        return self.movies.get(mid)