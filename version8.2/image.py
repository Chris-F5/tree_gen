# round up to next multiple of 4
# e.g. multiple4(9) returns 12
def multiple4(n):
    return ((n + 3) // 4) * 4

def write_bitmap(
    filename: str,
    width: int,
    height: int,
    palette: bytes,
    pixels: bytes
    ):
    # checks
    if len(pixels) != width * height:
        print("writeBitmap : Pixels invalid length. exiting...")
        exit(1)
    if len(palette) % 3 != 0:
        print("writeBitmap : Plaette must contain rgb for each entry. exiting...")
        exit(1)
    if len(palette) // 3 > 256:
        print("writeBitmap : Palette contains more than 256 colors. exiting...")
        exit(1)
    
    bmp_bytes = b""
    # magic bytes 2 bytes
    bmp_bytes += b"BM"
    # file size 4 bytes
    bmp_bytes += (
        26 + (3 * 256) + (multiple4(width) * height)
        ).to_bytes(4, byteorder="little")
    # reserved 4 bytes
    bmp_bytes += b"\x00\x00\x00\x00"
    # offset of image data 4 bytes
    bmp_bytes += (12).to_bytes(4, byteorder="little")
    # size of DIB header 4 bytes
    bmp_bytes += (12).to_bytes(4, byteorder="little")
    # pixel width 2 bytes
    bmp_bytes += width.to_bytes(2, byteorder="little")
    # pixel height 2 bytes
    bmp_bytes += height.to_bytes(2, byteorder="little")
    # color planes 2 bytes
    bmp_bytes += (1).to_bytes(2, byteorder="little")
    # bits per pixel 2 bytes
    bmp_bytes += (8).to_bytes(2, byteorder="little")

    # COLOR TABLE
    while len(palette) // 3 < 256:
        palette += b"\xff\x00\xff"
    bmp_bytes += palette

    # PIXELS
    for row in range(height):
        bmp_bytes += pixels[row * width : row * width + width]
        bmp_bytes += b"\x00" * (multiple4(width) - width)

    try:
        file = open(filename, "wb")
        file.write(bmp_bytes)
        file.close()
    except Exception as error:
        print("ERROR: Failed to write to bitmap file '{}': '{}'".format(filename, error))

def check_rgb(rgb: (int, int, int)) -> bool:
    return rgb[0] < 256 and rgb[0] >= 0 \
       and rgb[1] < 256 and rgb[1] >= 0 \
       and rgb[2] < 256 and rgb[2] >= 0

# Stencil is extra data for each pixel. For example it can be used as a
# depth buffer.
class Image:
    def __init__(self, width: int, height: int, default_stencil: None):
        self.width = width
        self.height = height
        self.default_stencil = default_stencil
        self.pixel_color = [None for i in range(width * height)]
        self.pixel_stencil = [None for i in range(width * height)]

    def set_pixel_color(self, x, y, rgb: (int, int, int)) -> bool:
        if not check_rgb(rgb):
            print("Image->setPixel : Invalid rgb values. exiting...")
            exit(1)
        if x >= self.width or x < 0:
            return False
        if y >= self.height or y < 0:
            return False
        self.pixel_color[int(x) + int(y) * self.width] = rgb
        return True

    def set_pixel_stencil(self, x, y, stencil) -> bool:
        if x >= self.width or x < 0:
            return False
        if y >= self.height or y < 0:
            return False
        self.pixel_stencil[int(x) + int(y) * self.width] = stencil
        return True

    def get_pixel_stencil(self, x, y) -> any:
        if x >= self.width or x < 0:
            return self.default_stencil
        if y >= self.height or y < 0:
            return self.default_stencil
        stencil = self.pixel_stencil[int(x) + int(y) * self.width]
        if stencil == None:
            return self.default_stencil
        return stencil

    def clear_pixel(self, x, y) -> bool:
        if x >= self.width or x < 0:
            return False
        if y >= self.height or y < 0:
            return False
        self.pixel_color[int(x) + int(y) * self.width] = None
        self.pixel_stencil[int(x) + int(y) * self.width] = None
        return True

    def clear(self):
        for i in range(self.width * self.height):
            self.pixel_color[i] = None
            self.pixel_stencil[i] = None

    def write_to_bitmap(
        self,
        file_name: str,
        background_color: (int, int, int) = (255, 255, 255)
        ) -> bool:
        palette = [None for i in range(256)]
        pixel_bytes = b""
        # for every pixel
        for i in range(self.width * self.height):
            rgb = self.pixel_color[i]
            if rgb == None:
                rgb = background_color
            # find or add this color in the color palette
            color_index = 0
            while palette[color_index] != rgb:
                if palette[color_index] == None:
                    palette[color_index] = rgb
                    break
                color_index += 1
                if color_index == len(palette):
                    print("Image->writeToBitmap : Too many colors to fit in palette. abort bitmap write.")
                    return False
            # write the palette index into the bitmap
            pixel_bytes += color_index.to_bytes(1, byteorder="little")
        # convert palette to bytes
        palette_bytes = b""
        for i in range(len(palette)):
            rgb = palette[i]
            if rgb == None:
                rgb = (255, 0, 255)
            palette_bytes += rgb[2].to_bytes(1, byteorder="little")
            palette_bytes += rgb[1].to_bytes(1, byteorder="little")
            palette_bytes += rgb[0].to_bytes(1, byteorder="little")
        # write the bitmap
        write_bitmap(file_name, self.width, self.height, palette_bytes, pixel_bytes)
        return True
