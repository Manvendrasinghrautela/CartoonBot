import random

def to_cartoon_style(text, character="Doremon"):
    character = character.lower()
    if character == "doremon":
        suffixes = [" 🐾", " 🤖", " 🐱‍👓", " 😺", " 🎉"]
        playful_text = text.replace("you", "doki-doki you").replace("hello", "Hiya, friend!")
        playful_text += random.choice(suffixes)
        return playful_text

    elif character == "shichan" or character == "shizuka":
        suffixes = [" 🌸", " 😊", " 💖", " 🌷"]
        gentle_text = text.replace("!", "♪").replace("I am", "I'm")
        gentle_text = "Oh, " + gentle_text
        gentle_text += random.choice(suffixes)
        return gentle_text

    elif character == "chhota bheem" or character == "bheem":
        suffixes = [" 🍬", " 💪", " 🏹", " 🏆"]
        # Brave, strong and kind tone with occasional food (ladoo) reference
        brave_text = text.replace("!", "! Hahaan! ").replace("I am", "Main hoon")
        if random.random() < 0.3:
            brave_text += " Yum! Time for laddoos! "
        brave_text += random.choice(suffixes)
        return brave_text

    elif character == "mickey mouse":
        suffixes = [" 🎩", " 🐭", " ✨", " 🎈"]
        # Cheerful, optimistic, and friendly tone with typical mickey phrases
        cheerful_text = text.replace("!", "! Hot dog! ").replace("I am", "Gosh, I’m")
        cheerful_text += random.choice(suffixes)
        return cheerful_text

    else:
        suffixes = [" 😊", " 🤡", " 😜"]
        return text + random.choice(suffixes)
