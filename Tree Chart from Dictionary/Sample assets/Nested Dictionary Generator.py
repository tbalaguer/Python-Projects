import random

# List of unique words
words = ['Alpha', 'Beta', 'Gamma', 'Delta', 'Epsilon', 'Zeta', 'Eta', 'Theta', 'Iota', 'Kappa', 'Lambda', 'Mu', 'Nu', 'Xi', 'Omicron', 'Pi', 'Rho', 'Sigma', 'Tau', 'Upsilon', 'Phi', 'Chi', 'Psi', 'Omega', 'Atlas', 'Titan', 'Orion', 'Phoenix', 'Dragon', 'Griffin', 'Sphinx', 'Hydra', 'Pegasus', 'Cerberus', 'Chimera', 'Minotaur', 'Cyclops', 'Medusa', 'Siren', 'Harpy', 'Amber', 'Azure', 'Crimson', 'Emerald', 'Ivory', 'Jade', 'Onyx', 'Pearl', 'Ruby', 'Sapphire', 'Topaz', 'Violet', 'Copper', 'Silver', 'Platinum', 'Bronze', 'Crystal', 'Diamond', 'Obsidian', 'Quartz', 'Mountain', 'Valley', 'River', 'Ocean', 'Forest', 'Desert', 'Tundra', 'Prairie', 'Canyon', 'Glacier', 'Volcano', 'Island', 'Peninsula', 'Plateau', 'Summit', 'Ridge', 'Cliff', 'Boulder', 'Cavern', 'Grotto', 'Thunder', 'Lightning', 'Storm', 'Breeze', 'Gale', 'Tempest', 'Cyclone', 'Tornado', 'Hurricane', 'Blizzard', 'Frost', 'Rain', 'Snow', 'Hail', 'Mist', 'Fog', 'Cloud', 'Sunshine', 'Dawn', 'Dusk', 'Horizon', 'Eclipse', 'Comet', 'Meteor', 'Galaxy', 'Nebula', 'Pulsar', 'Quasar', 'Nova', 'Supernova', 'Cosmos', 'Celestial', 'Stellar', 'Lunar', 'Solar', 'Astral', 'Zenith', 'Nadir', 'Equinox', 'Solstice', 'Maple', 'Oak', 'Pine', 'Cedar', 'Birch', 'Willow', 'Aspen', 'Spruce', 'Redwood', 'Sequoia', 'Bamboo', 'Palm', 'Fern', 'Moss', 'Ivy', 'Rose', 'Lily', 'Orchid', 'Lotus', 'Jasmine', 'Falcon', 'Eagle', 'Hawk', 'Raven', 'Sparrow', 'Robin', 'Cardinal', 'Crane', 'Heron', 'Swan', 'Dove', 'Owl', 'Peacock', 'Parrot', 'Toucan', 'Penguin', 'Albatross', 'Flamingo', 'Pelican', 'Wolf', 'Bear', 'Lion', 'Tiger', 'Leopard', 'Panther', 'Cheetah', 'Jaguar', 'Lynx', 'Cougar', 'Fox', 'Deer', 'Elk', 'Moose', 'Buffalo', 'Bison', 'Antelope', 'Gazelle', 'Zebra', 'Giraffe', 'Whale', 'Dolphin', 'Shark', 'Orca', 'Seal', 'Walrus', 'Otter', 'Beaver', 'Platypus', 'Narwhal', 'Coral', 'Kelp', 'Reef', 'Tide', 'Wave', 'Current', 'Eddy', 'Ripple', 'Cascade', 'Waterfall', 'Spring', 'Brook', 'Creek', 'Stream', 'Tributary', 'Estuary', 'Lagoon', 'Bay', 'Cove', 'Anchor', 'Compass', 'Helm', 'Mast', 'Sail', 'Rudder', 'Keel', 'Bow', 'Stern', 'Deck', 'Marble', 'Granite', 'Slate', 'Limestone', 'Sandstone', 'Flint', 'Chalk', 'Shale', 'Basalt', 'Gneiss', 'Cobalt', 'Nickel', 'Zinc', 'Iron', 'Steel', 'Titanium', 'Aluminum', 'Mercury', 'Lead', 'Tin', 'Magma', 'Lava', 'Ash', 'Smoke', 'Ember', 'Flame', 'Spark', 'Inferno', 'Pyre', 'Bonfire']
random.shuffle(words) # Shuffle to randomize

# Iterator to ensure each word is used only once
word_iter = iter(words)

def get_next_word():
    """Get the next unique word from the list"""
    try: 
        return next(word_iter)
    except StopIteration:
        raise ValueError("Ran out of unique words!  Add more to the list.")

'''
Creates a nested dictionary 
depth: how many levels deep to nest
min_nested:  minimum number of nested dictionaries per level
max_nested: maximum number of nested dictionaries per level
'''
def create_nested_dict(depth=3, min_nested=1, max_nested=3):
    if depth == 0:
        return get_next_word()
    
    result = {}
    # Randomly determine how many nested dictionaries to create at this level
    num_nested = random.randint(min_nested, max_nested)
    
    for _ in range(num_nested):
        key = get_next_word()
        # Randomly decide if this should be a leaf node or branch further
        if depth == 1 or random.random() < 0.3:  # 30% chance to end early
            result[key] = get_next_word()
        else:
            result[key] = create_nested_dict(depth - 1, min_nested, max_nested)
    
    return result

''' Generate dictionary '''
# Configure the range of nested dictionaries per level
MIN_NESTED = 3   # Minimum number of nested dictionaries at each level
MAX_NESTED = 8  # Maximum number of nested dictionaries at each level

dictionary = create_nested_dict(depth=3, min_nested=MIN_NESTED, max_nested=MAX_NESTED)

# Print the dictionary
print(dictionary)

# Pretty print
import json
print("\n\nPretty Printed:")
print(json.dumps(dictionary, indent=2))