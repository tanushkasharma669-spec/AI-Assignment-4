# Telangana Map Coloring using CSP (Backtracking)

# Telangana districts (33)
districts = [
    "Adilabad","Bhadradri","Hyderabad","Jagtial","Jangaon","Jayashankar",
    "Jogulamba","Kamareddy","Karimnagar","Khammam","KomaramBheem",
    "Mahabubabad","Mahabubnagar","Mancherial","Medak","Medchal",
    "Mulugu","Nagarkurnool","Nalgonda","Narayanpet","Nirmal",
    "Nizamabad","Peddapalli","Rajanna","Rangareddy","Sangareddy",
    "Siddipet","Suryapet","Vikarabad","Wanaparthy","WarangalRural",
    "WarangalUrban","Yadadri"
]

# Aesthetic colors
colors = ["Lavender","Mint","Peach","SkyBlue","SoftPurple"]

# Simplified neighbor relationships
neighbors = {
    "Hyderabad": ["Rangareddy","Medchal"],
    "Rangareddy": ["Hyderabad","Medchal","Vikarabad","Mahabubnagar"],
    "Medchal": ["Hyderabad","Rangareddy","Sangareddy"],
    "Sangareddy": ["Medchal","Medak","Vikarabad"],
    "Medak": ["Sangareddy","Siddipet"],
    "Siddipet": ["Medak","Karimnagar","WarangalUrban"],
    "Karimnagar": ["Siddipet","Peddapalli","Jagtial"],
    "Jagtial": ["Karimnagar","Nizamabad"],
    "Nizamabad": ["Jagtial","Kamareddy","Nirmal"],
    "Kamareddy": ["Nizamabad","Medak"],
    "Nirmal": ["Nizamabad","Adilabad"],
    "Adilabad": ["Nirmal","KomaramBheem"],
    "KomaramBheem": ["Adilabad","Mancherial"],
    "Mancherial": ["KomaramBheem","Peddapalli"],
    "Peddapalli": ["Karimnagar","Mancherial"],
    "WarangalUrban": ["Siddipet","WarangalRural"],
    "WarangalRural": ["WarangalUrban","Mahabubabad"],
    "Mahabubabad": ["WarangalRural","Khammam"],
    "Khammam": ["Mahabubabad","Bhadradri"],
    "Bhadradri": ["Khammam"],
    "Mahabubnagar": ["Rangareddy","Jogulamba"],
    "Jogulamba": ["Mahabubnagar","Wanaparthy"],
    "Wanaparthy": ["Jogulamba","Nagarkurnool"],
    "Nagarkurnool": ["Wanaparthy","Nalgonda"],
    "Nalgonda": ["Nagarkurnool","Suryapet","Yadadri"],
    "Suryapet": ["Nalgonda","Yadadri"],
    "Yadadri": ["Suryapet","Nalgonda"],
    "Vikarabad": ["Rangareddy","Sangareddy"],
    "Narayanpet": [],
    "Rajanna": [],
    "Mulugu": [],
    "Jangaon": [],
    "Jayashankar": []
}

# Ensure every district exists in dictionary
for d in districts:
    if d not in neighbors:
        neighbors[d] = []

color_map = {}

def is_valid(district, color):
    for neighbor in neighbors[district]:
        if neighbor in color_map and color_map[neighbor] == color:
            return False
    return True


def backtrack(index):
    if index == len(districts):
        return True

    district = districts[index]

    for color in colors:
        if is_valid(district, color):
            color_map[district] = color

            if backtrack(index + 1):
                return True

            del color_map[district]

    return False


if backtrack(0):
    print("\nTelangana Map Coloring Solution\n")
    print("----------------------------------")

    for i, d in enumerate(districts, 1):
        print(f"{i:2}. {d:15} -> {color_map[d]}")
else:
    print("No solution found")