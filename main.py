
import pygame
import os
import config as C
from particles import ParticleAnimation
from lighting import apply_lighting
from landscape import create_landscape
from tree import create_tree
from vegetation import add_vegetation
from ascii_renderer import render_ascii
from bark import enhance_bark
from animation import draw_animated_swing
from water_animation import WaterAnimation
from foliage_animation import FoliageAnimation

# Initialize Pygame
pygame.init()

screen = pygame.display.set_mode(
    (C.WIDTH, C.HEIGHT)
)

pygame.display.set_caption(C.TITLE)

clock = pygame.time.Clock()

os.makedirs("output", exist_ok=True)

# Generate landscape
print("Generating landscape...")

landscape = create_landscape()

landscape = add_vegetation(landscape)

# Generate willow tree
print("Generating willow tree...")

tree = enhance_bark(create_tree())

# Initialize water animation
print("Initializing water animation...")

water = WaterAnimation(
    C.WIDTH, C.HEIGHT
)

# Initialize foliage animation
print("Initializing foliage animation...")

foliage = FoliageAnimation(tree)
particles = ParticleAnimation(
    C.WIDTH, C.HEIGHT
)

# Combine animated artwork layers
def create_frame(time):

    frame = landscape.copy()

    # Animated lake reflections
    water.draw(frame, time)

    # Animated wooden swing
    draw_animated_swing(frame, time)

    # Animated willow foliage
    foliage.draw(frame, time)

    # Cinematic lighting
    frame = apply_lighting(frame)

    # Floating golden particles
    particles.draw(frame, time)

    return frame


# Generate initial artwork
scene = create_frame(0)

print("Generating hybrid ASCII artwork...")

ascii_cache = render_ascii(
    scene, font_size=6
)

# Animation settings
ascii_mode = True
animation_enabled = True

elapsed_time = 0.0
last_ascii_update = -1.0

screen.blit(ascii_cache, (0, 0))
pygame.display.flip()

print("Animation engine ready!")
print("Swing animation active!")
print("Water animation active!")
print("Foliage animation active!")

print("Press SPACE to pause or resume.")
print("Press A to switch visual modes.")
print("Press S to save the current frame.")
print("Press ESC or Q to exit.")

# Main animation loop
running = True

while running:

    dt = clock.tick(C.FPS) / 1000.0

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key in (
                pygame.K_ESCAPE,
                pygame.K_q
            ):
                running = False

            elif event.key == pygame.K_SPACE:

                animation_enabled = (
                    not animation_enabled
                )

                print(
                    "Animation resumed"
                    if animation_enabled
                    else "Animation paused"
                )

            elif event.key == pygame.K_a:

                ascii_mode = not ascii_mode

                last_ascii_update = -1.0

                print(
                    "Hybrid ASCII mode"
                    if ascii_mode
                    else "Original mode"
                )

            elif event.key == pygame.K_s:

                pygame.image.save(
                    screen,
                    "output/summer_foliage_animation.png"
                )

                print("Animation frame saved!")

    if not running:
        break

    # Update animation time
    if animation_enabled:
        elapsed_time += dt

    # Generate animated artwork
    if ascii_mode:

        if elapsed_time - last_ascii_update >= 0.1:

            frame = create_frame(elapsed_time)

            ascii_cache = render_ascii(
                frame, font_size=6
            )

            last_ascii_update = elapsed_time

        screen.blit(ascii_cache, (0, 0))

    else:

        frame = create_frame(elapsed_time)

        screen.blit(frame, (0, 0))

    pygame.display.flip()

pygame.quit()








