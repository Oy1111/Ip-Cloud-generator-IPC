import random

CITIES = ["Oakhaven", "Brambleton", "Silvercreek", "Dusty Gulch", "Mistford"]
WEATHER = [
    ("sunny", "Grab sunglasses"),
    ("drizzly", "Take a light jacket"),
    ("breezy", "Hold onto your hat"),
    ("foggy", "Watch your step"),
    ("starry", "Look up tonight"),
]
MOODS = ["curious", "energetic", "cozy", "adventurous", "daydreamy"]


def generate_forecast() -> str:
    city = random.choice(CITIES)
    condition, tip = random.choice(WEATHER)
    temp_c = random.randint(-5, 32)
    mood = random.choice(MOODS)
    return f"{city}: {temp_c}°C and {condition} — feeling {mood}. Tip: {tip}."


if __name__ == "__main__":
    for _ in range(3):
        print(generate_forecast())