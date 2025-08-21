import random

def get_random_joke():
    """
    Return a random joke from the collection
    """
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!",
        "Why don't eggs tell jokes? They'd crack each other up!",
        "What do you call a fake noodle? An impasta!",
        "Why did the math book look so sad? Because it was full of problems!",
        "What do you call a sleeping bull? A bulldozer!",
        "Why don't skeletons fight each other? They don't have the guts!",
        "What do you call a bear with no teeth? A gummy bear!",
        "Why did the bicycle fall over? Because it was two tired!",
        "What do you call a fish wearing a bowtie? Sofishticated!",
        "Why don't programmers like nature? It has too many bugs!",
        "What did the ocean say to the beach? Nothing, it just waved!",
        "Why don't scientists trust stairs? Because they're always up to something!",
        "What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks!",
        "Why did the coffee file a police report? It got mugged!",
        "What do you call a cow with no legs? Ground beef!",
        "Why did the cookie go to the doctor? Because it felt crumbly!",
        "What do you call a group of disorganized cats? A cat-astrophe!",
        "Why don't oysters share? Because they're shellfish!",
        "What do you call a penguin in the desert? Lost!",
        "Why did the banana go to the doctor? It wasn't peeling well!",
        "What do you call a lazy kangaroo? A pouch potato!",
        "Why don't elephants use computers? They're afraid of the mouse!",
        "What do you call a dog magician? A labracadabrador!",
        "Why did the tomato turn red? Because it saw the salad dressing!"
    ]
    
    return random.choice(jokes)

def get_programming_joke():
    """
    Return a programming-related joke
    """
    programming_jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
        "Why do Java developers wear glasses? Because they don't C sharp!",
        "A SQL query goes into a bar, walks up to two tables and asks: 'Can I join you?'",
        "Why don't programmers like to go outside? The sunlight causes too many warnings!",
        "There are only 10 types of people in the world: those who understand binary and those who don't!",
        "Why do programmers always mix up Halloween and Christmas? Because Oct 31 == Dec 25!",
        "A programmer is told to go to hell, he finds the worst part of that statement is the 'go to'!",
        "Why did the programmer quit his job? He didn't get arrays!",
        "How do you comfort a JavaScript bug? You console it!"
    ]
    
    return random.choice(programming_jokes)

def get_dad_joke():
    """
    Return a classic dad joke
    """
    dad_jokes = [
        "I'm afraid for the calendar. Its days are numbered!",
        "My wife said I should do lunges to stay in shape. That would be a big step forward!",
        "Why do fathers take an extra pair of socks when they go golfing? In case they get a hole in one!",
        "Singing in the shower is fun until you get soap in your mouth. Then it's a soap opera!",
        "What do a tick and the Eiffel Tower have in common? They're both Paris sites!",
        "What do you call a poor Santa Claus? St. Nickel-less!",
        "I thought the dryer was shrinking my clothes. Turns out it was the refrigerator all along!",
        "What's the best thing about Switzerland? I don't know, but the flag is a big plus!",
        "Where do boats go when they're sick? To the dock!",
        "I used to hate facial hair, but then it grew on me!"
    ]
    
    return random.choice(dad_jokes)

def get_joke_by_category(category="random"):
    """
    Get a joke by category
    Categories: random, programming, dad
    """
    category = category.lower()
    
    if category == "programming" or category == "coding":
        return get_programming_joke()
    elif category == "dad":
        return get_dad_joke()
    else:
        return get_random_joke()
