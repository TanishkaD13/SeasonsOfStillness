
import pygame
import os
import config as C

from lighting import apply_lighting
from landscape import create_landscape
from tree import create_tree
from vegetation import add_vegetation
from ascii_renderer import render_ascii
from bark import enhance_bark
from animation import draw_animated_swing
from water_animation import WaterAnimation
from foliage_animation import FoliageAnimation
from particles import ParticleAnimation
from autumn import apply_autumn
from autumn_leaves import AutumnLeaves
from winter import apply_winter
from snowfall import Snowfall
from spring import apply_spring
from spring_petals import SpringPetals
from transitions import SeasonalTransition

# Initialize Pygame
pygame.init()

screen = pygame.display.set_mode(
    (C.WIDTH, C.HEIGHT)
)

pygame.display.set_caption(
    "Seasons of Stillness"
)

clock = pygame.time.Clock()

os.makedirs("output", exist_ok=True)

# Generate landscape
print("Generating landscape...")

landscape = create_landscape()
landscape = add_vegetation(landscape)

# Generate willow tree
print("Generating willow tree...")

tree = enhance_bark(create_tree())

# Initialize animation engines
water = WaterAnimation(C.WIDTH, C.HEIGHT)

foliage = FoliageAnimation(tree)

particles = ParticleAnimation(
    C.WIDTH, C.HEIGHT
)

autumn_leaves = AutumnLeaves(
    C.WIDTH, C.HEIGHT
)

snowfall = Snowfall(
    C.WIDTH, C.HEIGHT
)

spring_petals = SpringPetals(
    C.WIDTH, C.HEIGHT
)

transition = SeasonalTransition()

# Animation settings
current_season = "summer"

auto_cycle = True

ascii_mode = True

animation_enabled = True

elapsed_time = 0.0

cycle_time = 0.0

last_ascii_update = -1.0


# Generate common landscape
def create_base_frame(time):

    frame = landscape.copy()

    water.draw(frame, time)

    draw_animated_swing(frame, time)

    foliage.draw(frame, time)

    frame = apply_lighting(frame)

    return frame


# Apply individual seasonal effects
def create_season_frame(base, season, time):

    frame = base.copy()

    if season == "autumn":

        frame = apply_autumn(frame)

        autumn_leaves.draw(frame, time)

    elif season == "winter":

        frame = apply_winter(frame)

        snowfall.draw(frame, time)

    elif season == "spring":

        frame = apply_spring(frame)

        spring_petals.draw(frame, time)

    if season != "winter":

        particles.draw(frame, time)

    return frame


# Generate complete animated frame
def create_frame(time):

    base = create_base_frame(time)

    if not auto_cycle:

        return create_season_frame(
            base,
            current_season,
            time
        )

    first, second, progress = (
        transition.get_state(cycle_time)
    )

    first_frame = create_season_frame(
        base,
        first,
        time
    )

    if progress <= 0:

        return first_frame

    second_frame = create_season_frame(
        base,
        second,
        time
    )

    return transition.blend(
        first_frame,
        second_frame,
        progress
    )


# Generate initial artwork
scene = create_frame(0)

print("Generating hybrid ASCII artwork...")

ascii_cache = render_ascii(
    scene, font_size=6
)

screen.blit(ascii_cache, (0, 0))
pygame.display.flip()

print("\nAnimation engine ready!")
print("All four seasons available!")
print("Automatic seasonal transitions active!")
print("Full seasonal cycle: 40 seconds")

print("\nCONTROLS")
print("1 - Summer")
print("2 - Autumn")
print("3 - Winter")
print("4 - Spring")
print("T - Toggle automatic seasonal cycle")
print("SPACE - Pause or resume")
print("A - Switch visual modes")
print("S - Save artwork")
print("ESC or Q - Exit")

season_keys = {
    pygame.K_1: "summer",
    pygame.K_2: "autumn",
    pygame.K_3: "winter",
    pygame.K_4: "spring"
}

running = True

# Main animation loop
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

            elif event.key in season_keys:

                current_season = season_keys[
                    event.key
                ]

                auto_cycle = False

                last_ascii_update = -1.0

                print(
                    "Manual season:",
                    current_season.capitalize()
                )

            elif event.key == pygame.K_t:

                if auto_cycle:

                    first, second, progress = (
                        transition.get_state(
                            cycle_time
                        )
                    )

                    current_season = (
                        second
                        if progress >= 0.5
                        else first
                    )

                    auto_cycle = False

                else:

                    auto_cycle = True

                    cycle_time = (
                        transition.seasons.index(
                            current_season
                        )
                        * transition.season_duration
                    )

                last_ascii_update = -1.0

                print(
                    "Automatic seasonal cycle ON"
                    if auto_cycle
                    else "Automatic seasonal cycle OFF"
                )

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

                mode = (
                    "ascii"
                    if ascii_mode
                    else "original"
                )

                if auto_cycle:

                    filename = (
                        f"output/cycle_"
                        f"{cycle_time:.2f}_{mode}.png"
                    )

                else:

                    filename = (
                        f"output/"
                        f"{current_season}_{mode}.png"
                    )

                pygame.image.save(
                    screen, filename
                )

                print(f"Saved: {filename}")

    if not running:

        break

    # Update animation clocks
    if animation_enabled:

        elapsed_time += dt

        if auto_cycle:

            cycle_time = (
                cycle_time + dt
            ) % transition.total_duration

    # Update window title
    if auto_cycle:

        first, second, progress = (
            transition.get_state(cycle_time)
        )

        if progress > 0:

            title = (
                f"{first.capitalize()} "
                f"to {second.capitalize()}"
            )

        else:

            title = first.capitalize()

    else:

        title = current_season.capitalize()

    pygame.display.set_caption(
        "Seasons of Stillness - " + title
    )

    # Render artwork
    if ascii_mode:

        if (
            last_ascii_update < 0
            or elapsed_time - last_ascii_update >= 0.1
        ):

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














