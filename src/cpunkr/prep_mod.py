import os
from pathlib import Path

from cpunkr.atlas_gen.generate_inkatlas_og_func import generate_atlas_og
from cpunkr.wkit import wkit_import_convert, wkit_pack, HOT_DIR
from pawlogger import get_logger


def import_replace_archive_images(
    mod_name: str,
    img_in: Path,
    atlas_name: str,
    raw_images: Path = None,
    archive_images: Path = None,
    pack_to: Path = HOT_DIR,
):
    raw_images = raw_images or img_in.parent / 'raw' / mod_name / 'images'
    archive_images = archive_images or img_in.parent / 'archive' / mod_name / mod_name / 'images'
    raw_inkatlas = raw_images / rf'{atlas_name}.inkatlas.json'
    [
        _.mkdir(parents=True, exist_ok=True)
        for _ in [
            raw_images,
            archive_images,
        ]
    ]
    generate_atlas_og(
        icon_folder=str(img_in),
        output_folder=str(raw_images),
        atlas_name=atlas_name,
    )
    wkit_import_convert(
        raw_images=raw_images, archive_images=archive_images, atlas_json=raw_inkatlas
    )
    wkit_pack(
        archive_images.parent.parent, out_dir=pack_to
    )



if __name__ == '__main__':
    import_replace_archive_images(
        mod_name='alberta',
        img_in=Path(r'C:\prdev\mod\alberta\data\rand\inputs'),
        atlas_name='randy',
        # pack_to=Path(r'C:\prdev\mod\alberta\data\dogs\packed')
    )

