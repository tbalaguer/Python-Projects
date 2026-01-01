import os

# Define and create the target directory
target_dir = r'C:\username\Documents'
os.makedirs(target_dir, exist_ok=True)  # Force create directory
os.chdir(target_dir)
print(f"Working directory:   {os.getcwd()}\n")

''' Create the tree structure as Dictionary'''
title = 'My Beautiful ASCII Tree Chart:'
dictionary = {'Equinox': {'Copper': 'Sphinx', 'Mu': 'Zenith', 'Parrot': {'Marble': 'Anchor', 'Gamma': 'Mast', 'Leopard': 'Cardinal', 'Sail': 'Pegasus', 'Canyon': 'Amber', 'Hydra': 'Nova', 'Dragon': 'Zeta', 'Lotus': 'Pearl'}, 'Cosmos': 'Violet', 'Rain': {'Boulder': 'Cyclone', 'Pulsar': 'Stern', 'Nu': 'Seal', 'Gneiss': 'Redwood', 'Brook': 'Psi'}, 'Quartz': 'Tornado', 'Island': {'Creek': 'Deer', 'Lightning': 'Raven', 'Buffalo': 'Celestial', 'Upsilon': 'Zebra', 'Alpha': 'Giraffe', 'Lead': 'Desert'}, 'Chi': 'Deck'}, 'Rho': {'Dove': {'Cascade': 'Kappa', 'Rose': 'Crane', 'Iron': 'Moose', 'Orion': 'Reef', 'Ivory': 'Aluminum', 'Phi': 'Beta', 'Plateau': 'Solstice'}, 'Cheetah': {'Flint': 'Eclipse', 'Sequoia': 'Orca', 'Bear': 'Cyclops'}, 'Storm': 'Flamingo', 'Granite': {'Azure': 'Comet', 'Tundra': 'Onyx', 'Mercury': 'Pi', 'Dolphin': 'Narwhal', 'Nickel': 'Cliff', 'Griffin': 'Sapphire', 'Sandstone': 'Glacier'}, 'Bay': 'Helm', 'Minotaur': {'Flame': 'Birch', 'Dawn': 'Panther', 'Jaguar': 'Thunder', 'Platypus': 'Tide', 'Cerberus': 'Silver'}}, 'Peninsula': {'Grotto': {'Fog': 'Swan', 'Cloud': 'Aspen', 'Inferno': 'Theta'}, 'Moss': {'Crystal': 'Cavern', 'Nadir': 'Valley', 'Emerald': 'Blizzard'}, 'Gazelle': 'Eddy', 'Mountain': {'Robin': 'Cove', 'Orchid': 'Steel', 'Pine': 'Spruce', 'Lambda': 'Current'}, 'Peacock': {'Tiger': 'Beaver', 'Jade': 'Otter', 'Phoenix': 'Supernova', 'Ember': 'Waterfall', 'Gale': 'Fox', 'Kelp': 'Chalk', 'Lily': 'Volcano', 'Dusk': 'Antelope'}, 'Hawk': {'Wolf': 'Penguin', 'Magma': 'Atlas', 'Prairie': 'River'}, 'Tau': 'Topaz', 'Keel': {'Titanium': 'Obsidian', 'Ridge': 'Compass', 'Zinc': 'Cougar', 'Estuary': 'Omega', 'Slate': 'Ripple', 'Harpy': 'Frost', 'Ruby': 'Pyre', 'Nebula': 'Rudder'}}, 'Fern': 'Smoke', 'Ash': 'Bamboo', 'Shale': 'Platinum', 'Bronze': 'Coral', 'Stream': 'Sparrow'}

class TreeNode: 
    def __init__(self, name, value=None):
        self.name = name
        self.value = value
        self. children = []

    def as_ascii(self, prefix="", is_last=True, strip_first=False):
        connector = "└── " if is_last else "├── "
        
        # Display the leaf node name and value
        if self.value is not None and not self.children:
            extension = "    " if is_last else "│   "
            display_text = f"{self.name}\n{prefix}{extension}└── {self.value}"
        else:
            display_text = self.name
            
            
        result = f"{prefix}{connector}{display_text}\n"
        
        for i, child in enumerate(self. children):
            extension = "    " if is_last else "│   "
            is_child_last = i == len(self. children) - 1
            result += child.as_ascii(prefix + extension, is_child_last)
        
        if strip_first:
            lines = result.split('\n')
            if lines and (lines[0].startswith("└── ") or lines[0].startswith("├── ")):
                lines[0] = lines[0][4:]
            return '\n'. join(lines)
        return result

    @staticmethod
    def from_dict(dictionary, name="x", value=None):
        if not isinstance(dictionary, dict):
            # This is a leaf node - store the value
            return TreeNode(name, dictionary)
        
        # This is a branch node
        node = TreeNode(name, value)
        for key, val in dictionary.items():
            node.children.append(TreeNode.from_dict(val, key))
        return node

''' EXPORT & PREVIEW as File'''
# Preview File
print("=" * 50)
Dict_To_TreeNode = TreeNode.from_dict(dictionary, name=title)
string_preview = Dict_To_TreeNode. as_ascii(strip_first=True)
print(string_preview)
print("=" * 50)

# Export as File
def save_tree_to_file(tree_node, filepath, filename):
    # Combine path and filename
    if filepath and filepath.strip():
        # Create directory if it doesn't exist
        os.makedirs(filepath, exist_ok=True)
        full_path = os.path.join(filepath, filename)
    else:
        full_path = filename

    # Use the tree's as_ascii method with strip_first=True to remove the leading connector
    tree_string = tree_node.as_ascii(strip_first=True)
    with open(full_path, 'w', encoding='utf-8') as file:
        file.write(tree_string)
    print(f"The file was saved to: {os.path.abspath(full_path)}")

# Get user input for file path and name
print("\n" + "=" * 50)
file_path = input("Enter the directory path (press Enter for current directory): ").strip()
file_name = input("Enter the filename (e.g., tree_chart.txt): ").strip()

# Use default if no filename provided
if not file_name:
    file_name = "tree_chart-From_Dictionary.txt"
    print(f"Using default filename: {file_name}")

save_tree_to_file(Dict_To_TreeNode, file_path, file_name)

# Keep the window open until user presses Enter
input("\nPress Enter to exit...")
