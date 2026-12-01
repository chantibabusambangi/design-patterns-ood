class DVDPlayer:
    def on(self) -> None:
        print("DVD Player ON")

    def play(self) -> None:
        print("Playing movie")

    def off(self) -> None:
        print("DVD Player OFF")


class Projector:
    def on(self) -> None:
        print("Projector ON")

    def off(self) -> None:
        print("Projector OFF")


class Amplifier:
    def on(self) -> None:
        print("Amplifier ON")

    def set_volume(self, level: int) -> None:
        print(f"Volume set to {level}")

    def off(self) -> None:
        print("Amplifier OFF")


class Lights:
    def dim(self) -> None:
        print("Lights dimmed")

    def brighten(self) -> None:
        print("Lights restored")


class Screen:
    def down(self) -> None:
        print("Screen lowered")

    def up(self) -> None:
        print("Screen raised")


class HomeTheaterFacade:
    def __init__(
        self,
        dvd: DVDPlayer | None = None, #either dvdplayer obj or None and default value None 
        projector: Projector | None = None,
        amplifier: Amplifier | None = None,
        lights: Lights | None = None,
        screen: Screen | None = None,
    ) -> None:
        self.dvd = dvd or DVDPlayer()
        self.projector = projector or Projector()
        self.amplifier = amplifier or Amplifier()
        self.lights = lights or Lights()
        self.screen = screen or Screen()

    def watch_movie(self) -> None:
        print("Starting movie...\n")
        self.lights.dim()
        self.screen.down()
        self.projector.on()
        self.amplifier.on()
        self.amplifier.set_volume(20)
        self.dvd.on()
        self.dvd.play()

    def end_movie(self) -> None:
        print("\nShutting down theater...\n")
        self.dvd.off()
        self.amplifier.off()
        self.projector.off()
        self.screen.up()
        self.lights.brighten()


if __name__ == "__main__":
    home_theater = HomeTheaterFacade()
    home_theater.watch_movie()
    home_theater.end_movie()