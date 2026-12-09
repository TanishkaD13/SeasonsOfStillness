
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
from cinematic import apply_cinematic
from painterly import PainterlyTexture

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

# Initialize painterly texture
print("Generating painterly textures...")

painterly = PainterlyTexture(
    C.WIDTH, C.HEIGHT
)

# Animation settings
current_season = "summer"

auto_cycle = True
ascii_mode = True
animation_enabled = True
cinematic_enabled = True
painterly_enabled = True

elapsed_time = 0.0
cycle_time = 0.0

last_render_time = -1.0
last_title = ""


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

        frame = create_season_frame(
            base,
            current_season,
            time
        )

    else:

        first, second, progress = (
            transition.get_state(cycle_time)
        )

        first_frame = create_season_frame(
            base,
            first,
            time
        )

        if progress <= 0:

            frame = first_frame

        else:

            second_frame = create_season_frame(
                base,
                second,
                time
            )

            frame = transition.blend(
                first_frame,
                second_frame,
                progress
            )

    # Cinematic colour grading
    if cinematic_enabled:

        frame = apply_cinematic(frame)

    # Hybrid ASCII rendering
    if ascii_mode:

        frame = render_ascii(
            frame,
            font_size=6
        )

    # Apply final painted texture
    if painterly_enabled:

        frame = painterly.apply(frame)

    return frame


# Generate initial artwork
print("Generating final artwork...")

frame_cache = create_frame(0)

screen.blit(frame_cache, (0, 0))

pygame.display.flip()

print("\nAnimation engine ready!")
print("All four seasons available!")
print("Automatic seasonal transitions active!")
print("Cinematic colour grading active!")
print("Painterly textures active!")
print("Full seasonal cycle: 40 seconds")

print("\nCONTROLS")
print("1 - Summer")
print("2 - Autumn")
print("3 - Winter")
print("4 - Spring")
print("T - Toggle automatic seasonal cycle")
print("C - Toggle cinematic colour grading")
print("P - Toggle painterly texture")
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
save_requested = False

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

                last_render_time = -1.0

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

                last_render_time = -1.0

                print(
                    "Automatic cycle ON"
                    if auto_cycle
                    else "Automatic cycle OFF"
                )

            elif event.key == pygame.K_c:

                cinematic_enabled = (
                    not cinematic_enabled
                )

                last_render_time = -1.0

                print(
                    "Cinematic grading ON"
                    if cinematic_enabled
                    else "Cinematic grading OFF"
                )

            elif event.key == pygame.K_p:

                painterly_enabled = (
                    not painterly_enabled
                )

                last_render_time = -1.0

                print(
                    "Painterly texture ON"
                    if painterly_enabled
                    else "Painterly texture OFF"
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

                last_render_time = -1.0

                print(
                    "Hybrid ASCII mode"
                    if ascii_mode
                    else "Original mode"
                )

            elif event.key == pygame.K_s:

                save_requested = True

    if not running:

        break

    # Update animation clocks
    if animation_enabled:

        elapsed_time += dt

        if auto_cycle:

            cycle_time = (
                cycle_time + dt
            ) % transition.total_duration

    # Determine current season title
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

    # Update title only when necessary
    if title != last_title:

        pygame.display.set_caption(
            "Seasons of Stillness - " + title
        )

        last_title = title

    # Render interval
    render_interval = (
        0.1 if ascii_mode
        else 1.0 / C.FPS
    )

    # Reuse cached frames when possible
    if (
        last_render_time < 0
        or (
            animation_enabled
            and elapsed_time - last_render_time
            >= render_interval
        )
    ):

        frame_cache = create_frame(
            elapsed_time
        )

        last_render_time = elapsed_time

    screen.blit(frame_cache, (0, 0))

    pygame.display.flip()

    # Save the displayed artwork
    if save_requested:

        mode = (
            "ascii"
            if ascii_mode
            else "original"
        )

        style = (
            "cinematic"
            if cinematic_enabled
            else "standard"
        )

        texture = (
            "painted"
            if painterly_enabled
            else "smooth"
        )

        if auto_cycle:

            name = f"cycle_{cycle_time:.2f}"

        else:

            name = current_season

        filename = (
            f"output/{name}_"
            f"{mode}_{style}_{texture}.png"
        )

        pygame.image.save(
            frame_cache,
            filename
        )

        print(f"Saved: {filename}")

        save_requested = False

pygame.quit()
















