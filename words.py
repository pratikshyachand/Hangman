word_bank= [
    "apple", "ball", "cat", "dog", "fish", "book", "chair", "phone", "table", "house",
    "plant", "shirt", "bread", "water", "light", "milk", "cloud", "tree", "train", "music",

    "pencil", "garden", "school", "purple", "yellow", "guitar", "silver", "planet", "mirror", "orange",
    "castle", "friend", "dragon", "bridge", "circus", "pirate", "doctor", "rabbit", "summer", "winter",

    "umbrella", "diamond", "elephant", "kangaroo", "dolphin", "mountain", "volcano", "python", "jungle", "desert",
    "adventure", "treasure", "whisper", "phantom", "mystery", "journey", "freedom", "science", "pyramid", "galaxy",

    "encyclopedia", "astronaut", "laboratory", "electricity", "architecture",
    "hippopotamus", "imagination", "technology", "vocabulary", "university",
    "civilization", "information", "microphone", "television", "revolution",
    "environment", "programming", "mathematics", "experiment", "adrenaline"
]

words = []
for word in word_bank:
  if 0< len(word) <= 5:
    level = int(1)
  elif 5<len(word)<= 8:
    level = int(2)
  elif len(word)>8:
    level = int(3)
  words.append({"word":word, "level":level})

print(words)