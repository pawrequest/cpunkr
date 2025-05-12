from typing import Literal

from PIL import Image, ImageOps


def make_square(image: Image) -> Image:
    if image.width != image.height:
        size = max(image.width, image.height)
        new_image = Image.new(image.mode, (size, size), (0, 0, 0, 0))
        x_offset = (size - image.width) // 2
        y_offset = (size - image.height) // 2
        new_image.paste(image, (x_offset, y_offset))
        print('WARNING: Image not square, padding with transparency')
        return new_image
    return image


def make_both_dims_power_of_two(
    image: Image, threshold=10, resize: Literal['up', 'down'] = 'up'
) -> Image:
    if not image.width == image.height:
        raise ValueError('Image dimensions are not equal')
    dim_size = image.width

    def next_power_of_two(n: int) -> int:
        return n if (n & (n - 1)) == 0 else 2 ** n.bit_length()

    def previous_power_of_two(n: int) -> int:
        # Find the previous power of two
        return 2 ** (n.bit_length() - 1)

    next_po2 = next_power_of_two(dim_size)
    prev_po2 = previous_power_of_two(dim_size)
    if not any([dim_size == next_po2, dim_size == prev_po2]):
        print('WARNING: Image dimensions are not powers of two')

    dist_prev_po2 = dim_size - prev_po2
    dist_next_po2 = next_po2 - dim_size
    print(
        f'image_dim: {dim_size}, prev_po2: {prev_po2}, next_po2: {next_po2}, dist_prev_po2: {dist_prev_po2}, dist_next_po2: {dist_next_po2}'
    )
    if dist_prev_po2 <= threshold:
        print(
            f'image is {dist_prev_po2} above previous power of two ({prev_po2}) - cropping'
        )
        return image.crop(
            (0, 0, prev_po2, prev_po2),
        )
    elif dist_next_po2 <= threshold:
        print(f'image is {dist_next_po2} below next power of two ({next_po2} - padding')
        return ImageOps.pad(
            image, (next_po2, next_po2), color=(0, 0, 0), centering=(0.5, 0.5)
        )

    else:
        print(
            f"image is not close to next or previous power of two, resizing {resize} to {next_po2 if resize == 'up' else prev_po2}"
        )
        if resize == 'up':
            return image.resize((next_po2, next_po2))
        elif resize == 'down':
            return image.resize((prev_po2, prev_po2))

    return image

