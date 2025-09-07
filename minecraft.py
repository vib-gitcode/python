from Ursina import *
from Ursina.prefabs.first_person_controller import FirstPersonController
import random

# Initialize Ursina application
app = Ursina()

# --- Game Configuration ---
WORLD_SIZE_X = 32
WORLD_SIZE_Z = 32
GROUND_LEVEL = 0 # Y-coordinate for the base of the world

# --- Block Types and Textures ---
# Ursina comes with some basic textures. You can add your own later.
# To add custom textures:
# 1. Place .png or .jpg files in a folder named 'textures' next to your script.
# 2. Refer to them by filename without the extension (e.g., 'my_grass_texture').
BLOCK_TEXTURES = {
    'grass': 'grass', # Default Ursina grass texture
    'dirt': 'dirt', # Default Ursina dirt texture
    'stone': 'stone', # Default Ursina stone texture
    'brick': 'brick', # Default Ursina brick texture
    'wood': 'wood', # Default Ursina wood texture
    'air': None # Air blocks are invisible
}

# The block type currently held by the player for placing
current_block_to_place = 'brick'

# --- Block Class ---
class Voxel(Entity):
    def __init__(self, position=(0, 0, 0), texture='grass', block_type='grass'):
        super().__init__(
            parent=scene,
            position=position,
            model='cube', # A simple cube model for our blocks
            origin_y=-.5, # Pivot point at the bottom center for easier placement
            texture=texture,
            color=color.color(0, 0, random.uniform(.9, 1.0)), # Slight color variation
            collider='box' # Enables collision detection
        )
        self.block_type = block_type # Store the type for logic

# --- World Generation ---
def generate_world():
    print("Generating world...")
    for z in range(WORLD_SIZE_Z):
        for x in range(WORLD_SIZE_X):
            # Generate a base layer of grass
            Voxel(position=(x, GROUND_LEVEL, z), texture=BLOCK_TEXTURES['grass'], block_type='grass')
            # Add some dirt beneath
            Voxel(position=(x, GROUND_LEVEL - 1, z), texture=BLOCK_TEXTURES['dirt'], block_type='dirt')
            Voxel(position=(x, GROUND_LEVEL - 2, z), texture=BLOCK_TEXTURES['dirt'], block_type='dirt')

    # Example: Add some random stone deposits
    for _ in range(50): # Place 50 random stone blocks
        x = random.randint(0, WORLD_SIZE_X - 1)
        z = random.randint(0, WORLD_SIZE_Z - 1)
        y = random.randint(GROUND_LEVEL - 2, GROUND_LEVEL - 1) # Just below ground
        Voxel(position=(x, y, z), texture=BLOCK_TEXTURES['stone'], block_type='stone')

    # Example: Add a simple "tree"
    tree_x = random.randint(5, WORLD_SIZE_X - 5)
    tree_z = random.randint(5, WORLD_SIZE_Z - 5)
    tree_base_y = GROUND_LEVEL + 1 # Place it above the ground

    # Trunk
    for i in range(3): # 3 blocks high trunk
        Voxel(position=(tree_x, tree_base_y + i, tree_z), texture=BLOCK_TEXTURES['wood'], block_type='wood')

    # Leaves (simple cube of leaves around the top of the trunk)
    for dz in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if not (dx == 0 and dz == 0): # Don't place leaves directly on the trunk
                Voxel(position=(tree_x + dx, tree_base_y + 2, tree_z + dz), texture='leaf', block_type='leaves') # 'leaf' is another Ursina texture
                Voxel(position=(tree_x + dx, tree_base_y + 3, tree_z + dz), texture='leaf', block_type='leaves')


    print("World generation complete.")

# --- Player and Input Handling ---
player = FirstPersonController()
# Set player's starting position slightly above the ground
player.position = (WORLD_SIZE_X // 2, GROUND_LEVEL + 2, WORLD_SIZE_Z // 2)

# Input function to handle mouse clicks for breaking/placing blocks
def input(key):
    global current_block_to_place

    # Breaking blocks (Left Mouse Button)
    if key == 'left mouse down':
        # Cast a ray from the camera forward to detect what we're looking at
        hit_info = raycast(camera.world_position, camera.forward, distance=8)
        if hit_info.hit:
            if hit_info.entity != player: # Don't break the player itself
                destroy(hit_info.entity)
                print(f"Broke a {hit_info.entity.block_type} block at {hit_info.entity.position}")

    # Placing blocks (Right Mouse Button)
    if key == 'right mouse down':
        hit_info = raycast(camera.world_position, camera.forward, distance=8)
        if hit_info.hit:
            if hit_info.entity != player: # Don't place on the player itself
                # Calculate the position to place the new block: next to the hit entity
                new_block_pos = hit_info.entity.position + hit_info.normal
                # Check if the space is already occupied or if it's the player's position
                if not (abs(new_block_pos.x - player.x) < 0.5 and
                        abs(new_block_pos.y - player.y) < 1.0 and # Player is 2 units tall
                        abs(new_block_pos.z - player.z) < 0.5):
                    Voxel(position=new_block_pos, texture=BLOCK_TEXTURES[current_block_to_place], block_type=current_block_to_place)
                    print(f"Placed a {current_block_to_place} block at {new_block_pos}")
                else:
                    print("Cannot place block there, space occupied or too close to player.")

    # Cycle through block types to place (using number keys)
    if key == '1': current_block_to_place = 'brick'
    if key == '2': current_block_to_place = 'grass'
    if key == '3': current_block_to_place = 'dirt'
    if key == '4': current_block_to_place = 'stone'
    if key == '5': current_block_to_place = 'wood'
    if key in ['1', '2', '3', '4', '5']:
        print(f"Now placing: {current_block_to_place} blocks")


# --- Environment Setup ---
Sky() # Add a simple skybox
EditorCamera() # Allows you to move the camera freely for debugging/viewing (toggle with F4)
# You might want to remove EditorCamera() once you're comfortable with player controls.

# Initial world generation
generate_world()

# Run the Ursina application
app.run()
