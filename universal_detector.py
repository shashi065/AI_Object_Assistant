"""
Universal Object Detection System
Detects ANY object type (living and non-living) in the world
"""

# Comprehensive object database organized by category
UNIVERSAL_OBJECT_DATABASE = {
    # LIVING THINGS - PEOPLE
    "people": ["person", "people", "human", "man", "woman", "child", "baby", "boy", "girl"],
    
    # LIVING THINGS - ANIMALS - MAMMALS
    "dogs": ["dog", "puppy", "canine", "pet dog", "boxer", "labrador", "poodle"],
    "cats": ["cat", "kitten", "feline", "pet cat", "tom cat", "tabby"],
    "wild_mammals": ["lion", "tiger", "elephant", "bear", "deer", "horse", "cow", "sheep", "pig", 
                     "monkey", "gorilla", "zebra", "giraffe", "rhino", "wolf", "fox", "rabbit"],
    
    # LIVING THINGS - ANIMALS - BIRDS
    "birds": ["bird", "pigeon", "dove", "parrot", "eagle", "owl", "sparrow", "chicken", 
              "duck", "swan", "peacock", "crow", "raven", "hummingbird"],
    
    # LIVING THINGS - ANIMALS - REPTILES & AMPHIBIANS
    "reptiles": ["snake", "lizard", "turtle", "crocodile", "alligator", "frog", "toad"],
    
    # LIVING THINGS - ANIMALS - FISH & MARINE
    "marine": ["fish", "whale", "dolphin", "shark", "octopus", "jellyfish", "starfish", "seal"],
    
    # LIVING THINGS - INSECTS & BUGS
    "insects": ["insect", "butterfly", "bee", "ant", "spider", "beetle", "dragonfly", 
                "grasshopper", "mosquito", "ladybug", "caterpillar"],
    
    # PLANTS & NATURE
    "plants": ["plant", "tree", "bush", "flower", "rose", "tulip", "sunflower", "daisy",
               "cactus", "fern", "vine", "grass", "herb", "weed"],
    
    # FOOD & BEVERAGES
    "fruits": ["apple", "banana", "orange", "strawberry", "grape", "watermelon", "mango",
               "pineapple", "lemon", "lime", "peach", "pear", "kiwi", "coconut", "avocado"],
    
    "vegetables": ["carrot", "broccoli", "spinach", "lettuce", "tomato", "cucumber", "pepper",
                   "onion", "garlic", "potato", "corn", "peas", "celery", "cauliflower", "cabbage"],
    
    "prepared_food": ["pizza", "sandwich", "burger", "hot dog", "taco", "pasta", "rice",
                      "soup", "salad", "bread", "cake", "donut", "cookie", "ice cream"],
    
    "beverages": ["cup", "glass", "bottle", "water bottle", "coffee mug", "tea cup", "beer glass",
                  "wine glass", "juice bottle", "milk carton", "can", "beverage"],
    
    # FURNITURE & HOME OBJECTS
    "seating": ["chair", "bench", "stool", "sofa", "couch", "armchair", "recliner", "seat"],
    
    "tables": ["table", "desk", "workbench", "dining table", "coffee table", "bedside table"],
    
    "sleeping": ["bed", "mattress", "pillow", "blanket", "sheet", "comforter", "cot"],
    
    "storage": ["cabinet", "drawer", "shelf", "closet", "wardrobe", "cupboard", "bookshelf"],
    
    "other_furniture": ["lamp", "light", "clock", "mirror", "picture frame", "door", "window",
                        "curtain", "blind", "rug", "carpet", "mat", "pot", "pan"],
    
    # CLOTHING & ACCESSORIES
    "clothing": ["shirt", "pants", "dress", "jacket", "coat", "sweater", "shirt", "blouse",
                 "skirt", "shorts", "jeans", "suit", "tie", "scarf"],
    
    "footwear": ["shoe", "boot", "sandal", "slipper", "sneaker", "heels", "flip flop"],
    
    "accessories": ["hat", "cap", "helmet", "glasses", "sunglasses", "spectacles", "goggles",
                    "watch", "bracelet", "necklace", "ring", "earring", "bag", "backpack",
                    "purse", "wallet", "belt", "gloves"],
    
    # ELECTRONICS & DEVICES
    "phones": ["phone", "mobile phone", "cell phone", "smartphone", "iphone", "android"],
    
    "computers": ["laptop", "computer", "desktop", "pc", "notebook", "tablet", "ipad"],
    
    "displays": ["monitor", "screen", "tv", "television", "display", "projector"],
    
    "input_devices": ["keyboard", "mouse", "trackpad", "joystick", "game controller", "touchpad"],
    
    "audio": ["headphones", "earphones", "speaker", "microphone", "earbuds", "headset"],
    
    "other_electronics": ["camera", "remote", "charger", "cable", "plug", "outlet", "power bank",
                         "router", "modem", "printer", "scanner", "clock", "alarm"],
    
    # VEHICLES & TRANSPORTATION
    "cars": ["car", "automobile", "sedan", "coupe", "suv", "van", "minivan", "truck"],
    
    "bikes": ["bicycle", "bike", "motorcycle", "scooter", "tricycle"],
    
    "vehicles": ["bus", "coach", "taxi", "ambulance", "police car", "fire truck"],
    
    "heavy_vehicles": ["truck", "lorry", "tractor", "bulldozer", "excavator"],
    
    "transport": ["airplane", "plane", "helicopter", "boat", "ship", "train", "subway"],
    
    # SPORTS & RECREATION
    "sports": ["ball", "basketball", "football", "soccer ball", "tennis ball", "baseball",
               "cricket ball", "rugby ball", "volley ball"],
    
    "sports_equipment": ["tennis racket", "baseball bat", "golf club", "hockey stick",
                         "skateboard", "surfboard", "snowboard", "skis", "ice skates",
                         "roller skates", "bowling pin", "bow", "arrow", "dart"],
    
    # TOOLS & UTILITIES
    "tools": ["hammer", "wrench", "screwdriver", "saw", "axe", "knife", "scissors",
              "pliers", "drill", "measuring tape", "level", "chisel"],
    
    "kitchen_tools": ["fork", "knife", "spoon", "plate", "bowl", "cup", "glass", "pan",
                      "pot", "utensil", "spatula", "ladle", "wooden spoon"],
    
    # OFFICE & SCHOOL
    "writing": ["pen", "pencil", "marker", "crayon", "paintbrush"],
    
    "paper": ["paper", "notebook", "journal", "book", "magazine", "newspaper", "document"],
    
    "office": ["desk", "chair", "filing cabinet", "lamp", "computer", "printer", "phone"],
    
    # OUTDOOR & NATURE
    "outdoor": ["tree", "plant", "flower", "rock", "water", "lake", "river", "ocean",
                "mountain", "hill", "cliff", "valley", "forest", "beach", "desert"],
    
    "structures": ["building", "house", "skyscraper", "church", "monument", "bridge",
                   "wall", "fence", "gate", "tower", "tent", "hut"],
    
    # MISCELLANEOUS
    "bags": ["bag", "purse", "backpack", "suitcase", "briefcase", "duffel bag", "tote bag"],
    
    "toys": ["toy", "doll", "action figure", "puzzle", "board game", "video game", "console"],
    
    "pet_supplies": ["dog bed", "food bowl", "leash", "collar", "toy"],
    
    "body_parts": ["hand", "foot", "face", "head", "arm", "leg", "eye", "nose", "mouth"],
}

def get_all_detectable_objects():
    """Get flat list of all detectable objects"""
    objects = []
    for category, items in UNIVERSAL_OBJECT_DATABASE.items():
        objects.extend(items)
    return objects

def categorize_object(obj_name):
    """Find category of an object"""
    obj_lower = obj_name.lower()
    for category, items in UNIVERSAL_OBJECT_DATABASE.items():
        if obj_lower in [item.lower() for item in items]:
            return category
    return "unknown"

def get_related_objects(obj_name):
    """Get related objects from same category"""
    category = categorize_object(obj_name)
    if category != "unknown":
        return UNIVERSAL_OBJECT_DATABASE[category]
    return [obj_name]

def create_dynamic_prompt(detected_objects):
    """Create comprehensive prompt from detected objects"""
    prompt = "Detect: " + ", ".join(detected_objects[:40])  # Limit to 40 objects for YOLO-World
    return prompt

if __name__ == "__main__":
    all_objects = get_all_detectable_objects()
    print(f"Total detectable objects: {len(all_objects)}")
    print(f"Categories: {len(UNIVERSAL_OBJECT_DATABASE)}")
    print(f"\nSample objects: {all_objects[:20]}")
    print(f"\nExample - Category of 'dog': {categorize_object('dog')}")
    print(f"Related to 'dog': {get_related_objects('dog')}")
