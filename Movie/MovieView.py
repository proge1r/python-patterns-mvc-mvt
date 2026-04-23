from MovieTemplates import MovieTemplates

class MovieView:
    def __init__(self, model):
        self.model = model
        self.templates = MovieTemplates()

    def run(self):
        while True:
            print("\n--- Movie Catalog (MVT) ---")
            print("1. Brief info (All movies)")
            print("2. Full movie details")
            print("3. Actor details")
            print("4. Exit")
            
            choice = input("Select option: ")

            if choice == "1":
                for mid, movie in self.model.get_all_movies().items():
                    print(f"ID: {mid}")
                    self.templates.brief_template(movie)

            elif choice == "2":
                mid = input("Enter Movie ID: ")
                movie = self.model.get_movie(mid)
                if movie:
                    self.templates.full_template(movie)
                else:
                    print("Movie not found.")

            elif choice == "3":
                mid = input("Enter Movie ID: ")
                movie = self.model.get_movie(mid)
                if movie:
                    print("\nSelect actor:")
                    for i, actor in enumerate(movie['actors']):
                        print(f"{i}. {actor['name']}")
                    idx = int(input("Enter index: "))
                    self.templates.actor_template(movie['actors'][idx])
                else:
                    print("Movie not found.")

            elif choice == "4":
                break