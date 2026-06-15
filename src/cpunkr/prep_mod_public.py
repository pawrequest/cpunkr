from pathlib import Path

from cpunkr.atlas_gen.generate_inkatlas_og_func import generate_atlas_og
from cpunkr.wkit import wkit_archive_info, wkit_import_convert, wkit_pack
from cpunkr.config import MOD_DIR, HOT_DIR


def import_replace_archive_images(
    *,
    mod_name: str,
    img_in: Path,
    pack_to: Path = None, # If None, we do not pack the images into an archive.
    atlas_name: str = None,
    generate_inkatlas: bool = True,
    convert_cr2w: bool = True,
    archive_info: bool = True,
):
    """
    Import images from a directory, generate an atlas, convert to CR2W format, and pack into an archive.
    :param mod_name: Name of the mod.
    :param img_in: Path to the input image directory.
    :param pack_to: Path to the output archive directory - if None we do not pack.
    :param atlas_name: Name of the atlas to be generated. Defaults to mod_name.
    :param generate_inkatlas: Whether to generate the atlas using inkatlas. Defaults to True.
    :param convert_cr2w: Whether to convert images to CR2W format. Defaults to True.
    :param archive_info: Whether to dump archive info after packing. Defaults to True.
    """

    atlas_name = atlas_name or mod_name
    root = img_in.parent
    combined_images = root / f'raw/{mod_name}/images'
    atlas_images = root / f'atlas/{mod_name}/{mod_name}/images'
    inkatlas_json = combined_images / rf'{atlas_name}.inkatlas.json'
    [_.mkdir(parents=True, exist_ok=True) for _ in [combined_images, atlas_images]]
    if generate_inkatlas:
        generate_atlas_og(
            icon_folder=str(img_in),
            output_folder=str(combined_images),
            atlas_name=atlas_name,
        )
    if convert_cr2w:
        wkit_import_convert(raw_images=combined_images, atlas_images=atlas_images, atlas_json=inkatlas_json)
    if pack_to:
        wkit_pack(atlas_images.parent.parent, out_dir=pack_to)  # .archive to game dir hot reload
    if archive_info:
        archive_ = pack_to / f'{mod_name}.archive'
        if pack_to == HOT_DIR and not archive_.exists() :
            mod_dir_arch = MOD_DIR / f'{mod_name}.archive'
            if mod_dir_arch.exists():
                archive_ = MOD_DIR / f'{mod_name}.archive'
        wkit_archive_info(archive_)


if __name__ == '__main__':
    # archive = r"D:\GAMES\Cyberpunk 2077\archive\pc\hot\Alberta.archive"
    # archive = r"D:\GAMES\Cyberpunk 2077\archive\pc\mod\source.archive"
    # wkit_archive_info(Path(archive))
    # img_path = r"C:\prdev\mod\RedSwarm\data\characters\img\panam"
    img_path = r"C:\prdev\mod\RedSwarm\data\swarm\images"

    import_replace_archive_images(
        img_in=Path(img_path), mod_name='Alberta', pack_to=MOD_DIR
    )
