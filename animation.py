
import pygame
import math


def draw_animated_swing(surface, time):

    w, h = surface.get_size()

    left = int(w * 0.48)
    right = int(w * 0.70)

    top = int(h * 0.17)
    bottom = int(h * 0.72)

    # Gentle pendulum motion
    angle = math.sin(
        time * 2 * math.pi / 6
    ) * 0.045

    rope_length = bottom - top

    offset_x = math.sin(angle) * rope_length

    offset_y = rope_length * (
        math.cos(angle) - 1
    )

    seat_left = int(left + offset_x)
    seat_right = int(right + offset_x)

    seat_y = int(bottom + offset_y)

    # Animated ropes
    for start_x, end_x in [
        (left, seat_left),
        (right, seat_right)
    ]:

        pygame.draw.line(
            surface,
            (51, 43, 28),
            (start_x, top),
            (end_x, seat_y),
            3
        )

        pygame.draw.line(
            surface,
            (170, 151, 99),
            (start_x, top),
            (end_x, seat_y),
            1
        )

    # Wooden seat shadow
    pygame.draw.polygon(
        surface,
        (61, 40, 24),
        [
            (seat_left - 8, seat_y),
            (seat_right + 8, seat_y),
            (seat_right + 13, seat_y + 10),
            (seat_left - 13, seat_y + 10)
        ]
    )

    # Golden wooden seat
    pygame.draw.polygon(
        surface,
        (145, 105, 58),
        [
            (seat_left - 8, seat_y - 2),
            (seat_right + 8, seat_y - 2),
            (seat_right + 13, seat_y + 5),
            (seat_left - 13, seat_y + 5)
        ]
    )

    # Fine wooden grain
    for i in range(3):

        pygame.draw.line(
            surface,
            (103, 72, 39),
            (seat_left - 5, seat_y + i),
            (seat_right + 5, seat_y + i)
        )
