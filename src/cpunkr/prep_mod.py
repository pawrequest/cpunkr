from pathlib import Path

from cpunkr.atlas_gen.generate_inkatlas_og_func import generate_atlas_og
from cpunkr.wkit import wkit_import_convert, wkit_pack, wkit_archive_info
from cpunkr.config import HOT_DIR, wkit_log


def import_replace_archive_images(
    mod_name: str,
    img_in: Path,
    atlas_name: str,
    raw_images: Path = None,
    atlas_images: Path = None,
    pack_to: Path = HOT_DIR,
    generate_inkatlas: bool = True,
    convert_cr2w: bool = True,
    pack:bool = True,
    archive_info:bool = True

):
    raw_images = raw_images or img_in.parent / f'{mod_name}-raw'
    atlas_images = atlas_images or img_in.parent / mod_name / mod_name / 'images'
    inkatlas_json = raw_images / rf'{atlas_name}.inkatlas.json'
    [_.mkdir(parents=True, exist_ok=True) for _ in [raw_images, atlas_images]]

    if generate_inkatlas:
        wkit_log(f'Combining {mod_name} images from {img_in} to {raw_images}')
        generate_atlas_og(icon_folder=str(img_in), output_folder=str(raw_images), atlas_name=atlas_name)
    if convert_cr2w:
        wkit_log(f'Importing and converting {mod_name} images from {raw_images} to {atlas_images}')
        wkit_import_convert(raw_images=raw_images, atlas_images=atlas_images, atlas_json=inkatlas_json)
    if pack:
        pack_src = atlas_images.parent.parent
        wkit_log(f'Packing {mod_name} from {pack_src} to {pack_to}')
        wkit_pack(pack_src, out_dir=pack_to)
    if archive_info:
        wkit_archive_info(pack_to / f'{mod_name}.archive')




