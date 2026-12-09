
import pygame


class SeasonalTransition:

    def __init__(self):

        self.seasons = [
            "summer",
            "autumn",
            "winter",
            "spring"
        ]

        self.hold_duration = 7.0
        self.transition_duration = 3.0

        self.season_duration = (
            self.hold_duration
            + self.transition_duration
        )

        self.total_duration = (
            self.season_duration
            * len(self.seasons)
        )

    def get_state(self, time):

        cycle_time = (
            time % self.total_duration
        )

        index = int(
            cycle_time / self.season_duration
        )

        local_time = (
            cycle_time % self.season_duration
        )

        current = self.seasons[index]

        upcoming = self.seasons[
            (index + 1) % len(self.seasons)
        ]

        # Display current season
        if local_time < self.hold_duration:

            return current, upcoming, 0.0

        # Calculate transition progress
        progress = (
            local_time - self.hold_duration
        ) / self.transition_duration

        progress = max(
            0.0, min(1.0, progress)
        )

        # Smoothstep easing
        progress = (
            progress * progress
            * (3 - 2 * progress)
        )

        return current, upcoming, progress

    def blend(self, first, second, progress):

        if progress <= 0:

            return first.copy()

        if progress >= 1:

            return second.copy()

        result = first.copy()

        overlay = second.copy()

        overlay.set_alpha(
            round(progress * 255)
        )

        result.blit(
            overlay, (0, 0)
        )

        return result
