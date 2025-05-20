import os
from pathlib import Path

from cpunkr.atlas_gen.generate_inkatlas_og_func import generate_atlas_og
from cpunkr.wkit import wkit_import_convert, wkit_pack, wkit_archive_info
from cpunkr.config import HOT_DIR, MOD_DIR
from pawlogger import get_logger, get_loguru

logger = get_loguru()
WKIT_EXE = os.getenv('WKIT', r'C:\Program Files (x86)\WolvenKit.Console-8.16.1\WolvenKit.CLI.exe')


def import_replace_archive_images(
    *,
    atlas_name: str,
    mod_name: str,
    img_in: Path,
    pack_to: Path = HOT_DIR,
    generate_inkatlas: bool = True,
    convert_cr2w: bool = True,
    pack: bool = True,
    archive_info: bool = True,
):
    root = img_in.parent
    combined_images = root / f'raw/{mod_name}/images'
    atlas_images = root / f'atlas/{mod_name}/{mod_name}/images'
    inkatlas_json = combined_images / rf'{atlas_name}.inkatlas.json'
    [_.mkdir(parents=True, exist_ok=True) for _ in [combined_images, atlas_images]]
    #
    if generate_inkatlas:
        generate_atlas_og(
            icon_folder=str(img_in),
            output_folder=str(combined_images),
            atlas_name=atlas_name,
        )
    if convert_cr2w:
        wkit_import_convert(raw_images=combined_images, atlas_images=atlas_images, atlas_json=inkatlas_json)
    if pack:
        wkit_pack(atlas_images.parent.parent, out_dir=pack_to)  # .archive to game dir hot reload
    if archive_info:
        packed = pack_to if pack_to != HOT_DIR else MOD_DIR
        wkit_archive_info(packed / f'{mod_name}.archive')


if __name__ == '__main__':
    import_replace_archive_images(
        img_in=Path(r'C:\prdev\mod\RedSwarm\data\rand\inputs'), atlas_name='randy', mod_name='alberta'
    )
