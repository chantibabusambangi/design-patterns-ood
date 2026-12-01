from abc import ABC, abstractmethod


# 1. Subject: common interface for RealImage and ProxyImage
class Image(ABC):
    @abstractmethod
    def display(self) -> None:
        pass


# 2. Real Subject: expensive to construct / load
class RealImage(Image):
    def __init__(self, filename: str) -> None:
        self.filename = filename
        self._load_from_disk()

    def _load_from_disk(self) -> None:
        print(f"Loading heavy image from disk: {self.filename}")

    def display(self) -> None:
        print(f"Displaying image: {self.filename}")


# 3. Proxy: controls access and lazy-loads RealImage only when needed
class ProxyImage(Image):
    def __init__(self, filename: str) -> None:
        self.filename = filename
        self._real_image: RealImage | None = None

    def display(self) -> None:
        if self._real_image is None:
            self._real_image = RealImage(self.filename)
        self._real_image.display()


if __name__ == "__main__":
    # Creating proxies does NOT load the images from disk yet
    photo1: Image = ProxyImage("vacation_4k.png")
    photo2: Image = ProxyImage("architecture_8k.png")

    print("--- First time viewing photo1 ---")
    photo1.display()  # Loads from disk, then displays

    print("\n--- Second time viewing photo1 ---")
    photo1.display()  # Reuses already-loaded RealImage (no reload)

    # photo2 was never displayed, so it was never loaded from disk