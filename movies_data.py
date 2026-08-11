"""
movies_data.py - Movie Dataset and Helper Metadata Functions
Contains curated movies with genres, tags, ratings, release years, directors, and descriptions.
"""

MOVIES = [
    {
        "id": 1,
        "title": "Inception",
        "genres": {"Sci-Fi", "Action", "Thriller"},
        "tags": {"mind-bending", "dreams", "heist", "futuristic", "action", "psychological"},
        "rating": 8.8,
        "year": 2010,
        "director": "Christopher Nolan",
        "description": "A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O."
    },
    {
        "id": 2,
        "title": "Interstellar",
        "genres": {"Sci-Fi", "Drama", "Adventure"},
        "tags": {"space", "time-travel", "futuristic", "emotional", "mind-bending", "physics"},
        "rating": 8.6,
        "year": 2014,
        "director": "Christopher Nolan",
        "description": "When Earth becomes uninhabitable in the future, a farmer and ex-NASA pilot is asked to pilot a spacecraft along with a team of researchers to find a new planet."
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "genres": {"Action", "Crime", "Drama"},
        "tags": {"superhero", "gritty", "action", "crime", "dark", "vigilante"},
        "rating": 9.0,
        "year": 2008,
        "director": "Christopher Nolan",
        "description": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests."
    },
    {
        "id": 4,
        "title": "Pulp Fiction",
        "genres": {"Crime", "Drama"},
        "tags": {"nonlinear", "crime", "cult-classic", "dialogue-driven", "dark", "gangster"},
        "rating": 8.9,
        "year": 1994,
        "director": "Quentin Tarantino",
        "description": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption."
    },
    {
        "id": 5,
        "title": "La La Land",
        "genres": {"Comedy", "Drama", "Music", "Romance"},
        "tags": {"musical", "romance", "artistic", "hollywood", "emotional", "jazz"},
        "rating": 8.0,
        "year": 2016,
        "director": "Damien Chazelle",
        "description": "While navigating their careers in Los Angeles, a pianist and an actress fall in love while attempting to reconcile their aspirations for their future."
    },
    {
        "id": 6,
        "title": "Spider-Man: Into the Spider-Verse",
        "genres": {"Animation", "Action", "Adventure"},
        "tags": {"superhero", "multiverse", "action", "artistic", "family-friendly", "coming-of-age"},
        "rating": 8.4,
        "year": 2018,
        "director": "Bob Persichetti, Peter Ramsey, Rodney Rothman",
        "description": "Teen Miles Morales becomes the Spider-Man of his universe and must join with five spider-powered individuals from other dimensions to stop a threat."
    },
    {
        "id": 7,
        "title": "The Matrix",
        "genres": {"Sci-Fi", "Action"},
        "tags": {"cyberpunk", "mind-bending", "action", "futuristic", "cult-classic", "dystopian"},
        "rating": 8.7,
        "year": 1999,
        "director": "Lana Wachowski, Lilly Wachowski",
        "description": "When a beautiful stranger leads computer hacker Neo to a forbidding underworld, he discovers the shocking truth--the life he knows is the elaborate deception of an evil cyber-intelligence."
    },
    {
        "id": 8,
        "title": "Parasite",
        "genres": {"Drama", "Thriller", "Comedy"},
        "tags": {"social-commentary", "dark-comedy", "suspense", "twists", "psychological", "class-struggle"},
        "rating": 8.5,
        "year": 2019,
        "director": "Bong Joon Ho",
        "description": "Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan."
    },
    {
        "id": 9,
        "title": "Whiplash",
        "genres": {"Drama", "Music"},
        "tags": {"intense", "obsession", "jazz", "psychological", "artistic", "mentorship"},
        "rating": 8.5,
        "year": 2014,
        "director": "Damien Chazelle",
        "description": "A promising young drummer enlists at a cut-throat music conservatory where his dreams of greatness are mentored by an instructor who will stop at nothing."
    },
    {
        "id": 10,
        "title": "Spirited Away",
        "genres": {"Animation", "Adventure", "Family", "Fantasy"},
        "tags": {"anime", "magical", "coming-of-age", "spirit-world", "artistic", "family-friendly"},
        "rating": 8.6,
        "year": 2001,
        "director": "Hayao Miyazaki",
        "description": "During her family's move to the suburbs, a sullen 10-year-old girl wanders into a world ruled by gods, witches, and spirits, where humans are changed into beasts."
    },
    {
        "id": 11,
        "title": "The Shawshank Redemption",
        "genres": {"Drama"},
        "tags": {"hope", "prison", "friendship", "injustice", "emotional", "classic"},
        "rating": 9.3,
        "year": 1994,
        "director": "Frank Darabont",
        "description": "Over the course of several years, two convicts form a friendship, seeking consolation and eventual redemption through basic compassion."
    },
    {
        "id": 12,
        "title": "Blade Runner 2049",
        "genres": {"Sci-Fi", "Mystery", "Drama"},
        "tags": {"cyberpunk", "futuristic", "dystopian", "mind-bending", "artistic", "philosophical"},
        "rating": 8.0,
        "year": 2017,
        "director": "Denis Villeneuve",
        "description": "Young Blade Runner K's discovery of a long-buried secret leads him to track down former Blade Runner Rick Deckard, who's been missing for thirty years."
    },
    {
        "id": 13,
        "title": "Get Out",
        "genres": {"Horror", "Mystery", "Thriller"},
        "tags": {"social-commentary", "psychological", "suspense", "twists", "dark"},
        "rating": 7.8,
        "year": 2017,
        "director": "Jordan Peele",
        "description": "A young African-American visits his white girlfriend's parents for the weekend, where his simmering uneasiness about their reception reaches a boiling point."
    },
    {
        "id": 14,
        "title": "Grand Budapest Hotel",
        "genres": {"Comedy", "Adventure"},
        "tags": {"quirky", "artistic", "stylized", "heist", "witty", "friendship"},
        "rating": 8.1,
        "year": 2014,
        "director": "Wes Anderson",
        "description": "A writer encounters the owner of a high-class European hotel who tells him of his early years serving as a lobby boy in the hotel's glorious years."
    },
    {
        "id": 15,
        "title": "Everything Everywhere All at Once",
        "genres": {"Action", "Adventure", "Comedy", "Sci-Fi"},
        "tags": {"multiverse", "absurdist", "mind-bending", "family-friendly", "emotional", "action"},
        "rating": 7.8,
        "year": 2022,
        "director": "Daniel Kwan, Daniel Scheinert",
        "description": "A middle-aged Chinese immigrant is swept up into an insane adventure in which she alone can save existence by exploring other universes."
    },
    {
        "id": 16,
        "title": "Alien",
        "genres": {"Horror", "Sci-Fi"},
        "tags": {"space", "survival", "monster", "suspense", "dystopian", "classic"},
        "rating": 8.5,
        "year": 1979,
        "director": "Ridley Scott",
        "description": "The crew of a commercial spacecraft encounter a deadly lifeform after investigating an unknown transmission."
    },
    {
        "id": 17,
        "title": "The Silence of the Lambs",
        "genres": {"Crime", "Drama", "Thriller"},
        "tags": {"serial-killer", "psychological", "suspense", "investigation", "dark"},
        "rating": 8.6,
        "year": 1991,
        "director": "Jonathan Demme",
        "description": "A young FBI cadet must receive the help of an incarcerated and manipulative cannibal killer to help catch another serial killer."
    },
    {
        "id": 18,
        "title": "WALL-E",
        "genres": {"Animation", "Adventure", "Family", "Sci-Fi"},
        "tags": {"space", "robot", "futuristic", "dystopian", "emotional", "family-friendly"},
        "rating": 8.4,
        "year": 2008,
        "director": "Andrew Stanton",
        "description": "In the distant future, a small waste-collecting robot inadvertently embarks on a space journey that will ultimately decide the fate of mankind."
    },
    {
        "id": 19,
        "title": "Knives Out",
        "genres": {"Comedy", "Crime", "Drama", "Mystery"},
        "tags": {"whodunit", "witty", "detective", "twists", "family-drama"},
        "rating": 7.9,
        "year": 2019,
        "director": "Rian Johnson",
        "description": "A detective investigates the death of a patriarch of an eccentric, combative family."
    },
    {
        "id": 20,
        "title": "Dune: Part Two",
        "genres": {"Action", "Adventure", "Sci-Fi"},
        "tags": {"epic", "sci-fi", "desert", "chosen-one", "futuristic", "action"},
        "rating": 8.6,
        "year": 2024,
        "director": "Denis Villeneuve",
        "description": "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family."
    }
]


def get_all_genres():
    """Extract a sorted list of unique genres across the dataset."""
    genres = set()
    for movie in MOVIES:
        genres.update(movie["genres"])
    return sorted(list(genres))


def get_all_tags():
    """Extract a sorted list of unique interest tags across the dataset."""
    tags = set()
    for movie in MOVIES:
        tags.update(movie["tags"])
    return sorted(list(tags))
