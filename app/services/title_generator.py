import re
from collections import Counter
import random

# ---------------- THEME EXTRACTION ----------------

def extract_album_theme(captions):
    stop_words = {
        'person','people','woman','man','girl','boy',
        'walking','standing','sitting','wearing','holding','riding','rides','playing',
        'near','with','through','beside','next','front',
        'there','some','lots','group','doing','action',
        'the','and','are','this','that','from','into',
        'onto','over','under','background','foreground',
        'photo','image','picture','camera','view',
        'green', 'blue', 'red', 'yellow', 'white', 'black', 'brown',
        'beautiful', 'large', 'small', 'tall', 'short', 'bright', 'dark',
        'young', 'old', 'little', 'big', 'many', 'much', 'very'
    }
    
    all_words = []
    for caption in captions:
        if not caption:
            continue
        clean = re.sub(r'[^a-zA-Z\s]', '', caption.lower())
        words = [w for w in clean.split() if len(w) > 3 and w not in stop_words]
        all_words.extend(words)

    if not all_words:
        return "Moments"

    # Get the two most frequent words
    word_counts = Counter(all_words)
    top_words = word_counts.most_common(2)
    
    if len(top_words) == 1:
        return top_words[0][0].title()
        
    word1, count1 = top_words[0]
    word2, count2 = top_words[1]
    pair1 = f"{word1} {word2}"
    pair2 = f"{word2} {word1}"
    
    for caption in captions:
        clean = re.sub(r'[^a-zA-Z\s]', '', caption.lower())
        if pair1 in clean:
            return pair1.title()
        if pair2 in clean:
            return pair2.title()
    return word1.title()


# ---------------- NORMALIZE ----------------

def normalize_theme(theme: str) -> str:
    if not theme:
        return "Moments"

    theme = theme.strip()
    for article in ["A ", "An ", "The "]:
        if theme.lower().startswith(article.lower()):
            theme = theme[len(article):]

    return theme.strip().title()


# ---------------- TITLE GENERATION ----------------

def generate_aesthetic_titles(captions: list, theme: str = "Standard") -> list:
    core_theme_title = normalize_theme(extract_album_theme(captions))
    theme_choice = theme.lower()

    time_of_day = random.choice(["evening", "morning", "afternoon", "twilight", "golden hour", "night"])

    # ---------------- GEN Z ----------------
    if "genz" in theme_choice or "gen z" in theme_choice:
        core_theme = core_theme_title.lower()
        adjectives = ["unreal", "dreamy", "quiet", "nostalgic", "ethereal"]
        adj = random.choice(adjectives)
        templates = [
            f"pov: lost in the {core_theme}",
            f"romanticizing the {core_theme}",
            f"this {adj} {core_theme} moment",
            f"the {core_theme} era",
            f"{core_theme} thoughts",
            f"the  {core_theme} files ੈ✩‧₊˚",
            f"a very {adj} {core_theme} moment"
        ]

    # ---------------- GEN ALPHA ----------------
    elif "alpha" in theme_choice or "gen alpha" in theme_choice:
        core_theme = core_theme_title.lower()
        adjectives = ["insane", "OP", "peak", "hype","w","fire"]
        adj = random.choice(adjectives)
        
        templates = [
            f"absolute {adj} {core_theme} energy",
            f"the {core_theme} was actually {adj}",
            f"OG {core_theme} stuff",
            f"top tier {core_theme} vibes",
            f"Locked in: {core_theme} time edition"
        ]

    # ---------------- MILLENNIAL ----------------
    elif "millennial" in theme_choice:
        core_theme = core_theme_title
        adjectives = ["beautiful", "cozy", "dreamy", "peaceful", "little", "sweet","lovely",""]
        adj = random.choice(adjectives)
        
        templates = [
            f"Enjoying The {adj.title()} {core_theme}",
            f"Loving The {adj.title()} {core_theme}",
            f"Just A {adj.title()} {core_theme} Core Memory",
            f"Soaking Up The {core_theme} Magic",
            f"Grateful For This {adj.title()} {core_theme}",
            f"Dreaming the {core_theme} Views again"
        ]

    # ---------------- STANDARD ----------------
    else:
        core_theme = core_theme_title
        adjectives = ["Misty", "Beautiful", "Serene", "Whispering", "Fading", "Tranquil", "lovely", "Quiet"]
        adj = random.choice(adjectives)
        
        templates = [
            f"The {adj} Beauty Of The {core_theme}",
            f"A {adj} {core_theme} {time_of_day.title()}",
            f"Echoes Of A {adj} {core_theme}",
            f"Embracing The {adj} {core_theme}",
            f"The Quiet Beauty Of The {core_theme}",
            f"Lost In The {adj} {core_theme} Moment",
            f"The {core_theme} Story"
        ]

    random.shuffle(templates)
    raw_titles = templates[:3]

    clean_titles = []
    for t in raw_titles:
        t = t.replace("The The", "The").replace("A A", "A").replace("the the", "the").replace("a a", "a")
        clean_titles.append(t)

    return clean_titles