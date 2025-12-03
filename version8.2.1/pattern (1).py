from image import Image

# get_depth and set_depth define how the stencil buffer is related to pixel depth.
# At the moment, the stencil is only used for depth.
def get_depth(image: Image, x: int, y: int) -> float:
    return image.get_pixel_stencil(x, y)
def set_depth(image: Image, x: int, y: int, depth: float):
    image.set_pixel_stencil(x, y, depth)

# Write a pixel to this co-ordinate if the new pixels depth is greater
def depth_write(
    image: Image,
    color: (int, int, int),
    x: int,
    y: int,
    depth: float
    ):
    if get_depth(image, x, y) < depth:
        image.set_pixel_color(x, y, color)
        image.set_pixel_stencil(x, y, depth)


# A pattern can be INVOKED at a point and depth on an image.
# When invoked, the pattern will modify the image. Often by drawing a pattern
# onto the image at the point is was invoked.
# When invoked, a pattern can invoke other patterns.

class Pattern:
    def invoke(self, image: Image, x: float, y: float, depth: float):
        image.set_pixel_color(int(x), int(y), (255, 0, 255))
        image.set_pixel_stencil(int(x), int(y), depth)

class RectPattern(Pattern):
    def __init__(self, color: (int, int, int), width: int, height: int):
        self.color = color
        self.width = width
        self.height = height
    def invoke(self, image: Image, x: float, y: float, depth: float):
        for x1 in range(int(x), int(x) + self.width):
            for y1 in range(int(y), int(y) + self.height):
                depth_write(image, self.color, x1, y1, depth)
