movies = {
    "Action": [
        "Avengers Endgame",
        "The Dark Knight",
        "John Wick",
        "Mission Impossible"
    ],
    "Sci-Fi": [
        "Interstellar",
        "Inception",
        "The Martian",
        "Gravity"
    ],
    "Romance": [
        "Titanic",
        "La La Land",
        "The Notebook",
        "Me Before You"
    ],
    "Horror": [
        "The Conjuring",
        "Insidious",
        "Annabelle",
        "It"
    ],
    "Comedy": [
        "3 Idiots",
        "Jumanji",
        "Free Guy",
        "The Mask"
    ]
}

history = []

print("=" * 60)
print("      ADVANCED MOVIE RECOMMENDATION SYSTEM")
print("=" * 60)

name = input("Enter your name: ")

while True:

    print("\nHello", name)
    print("\n1. Get Recommendations")
    print("2. View Genres")
    print("3. Recommendation History")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        ratings = {}

        print("\nRate each genre from 1 to 5")

        for genre in movies:
            while True:
                try:
                    rating = int(input(f"{genre}: "))

                    if 1 <= rating <= 5:
                        ratings[genre] = rating
                        break
                    else:
                        print("Enter rating between 1 and 5")

                except ValueError:
                    print("Enter valid number")

        sorted_genres = sorted(
            ratings.items(),
            key=lambda x: x[1],
            reverse=True
        )

        print("\nTop Recommended Genres:")

        for genre, score in sorted_genres[:3]:
            print(f"\n{genre} (Rating: {score})")

            for movie in movies[genre]:
                print(" ★", movie)

        history.append(sorted_genres[0][0])

    elif choice == "2":

        print("\nAvailable Genres:")
        for genre in movies:
            print("-", genre)

    elif choice == "3":

        if len(history) == 0:
            print("\nNo history available.")

        else:
            print("\nRecommendation History:")
            for item in history:
                print("★", item)

    elif choice == "4":

        print("\nThank you for using the system,", name)
        break

    else:
        print("\nInvalid Choice!")
