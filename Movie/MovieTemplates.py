class MovieTemplates:
    @staticmethod
    def brief_template(movie):
        print(f"\n--- Brief Info ---")
        print(f"Title: {movie['title']}")
        print(f"Year: {movie['year']}")
        print(f"Genre: {movie['genre']}")

    @staticmethod
    def full_template(movie):
        print(f"\n" + "="*40)
        print(f"MOVIE: {movie['title'].upper()}")
        print(f"Director: {movie['director']}")
        print(f"Studio: {movie['studio']}")
        print(f"Duration: {movie['duration']}")
        print(f"Genre: {movie['genre']}")
        print("-" * 20)
        print("ACTORS:")
        for actor in movie['actors']:
            print(f"- {actor['name']} as {actor['role']}")
        print("="*40)

    @staticmethod
    def actor_template(actor):
        print(f"\n[Actor Details]")
        print(f"Full Name: {actor['name']}")
        print(f"Role played: {actor['role']}")