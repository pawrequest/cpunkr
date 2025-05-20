"""https://wiki.redmodding.org/wolvenkit/wolvenkit-cli/usage/command-list"""

import os
import shutil
import subprocess
from pathlib import Path
from pawlogger import get_logger

from cpunkr.atlas_gen.generate_inkatlas_og_func import generate_atlas_og


from loguru import logger
from functools import partial

wkit_log = partial(logger.info, category='wkit command')
WKIT_EXE = os.getenv(
    'WKIT', r'C:\Program Files (x86)\WolvenKit.Console-8.16.1\WolvenKit.CLI.exe'
)
HOT_DIR = Path(r'D:\GAMES\Cyberpunk 2077\archive\pc\hot')
MOD_DIR = Path(r'D:\GAMES\Cyberpunk 2077\archive\pc\mod')


def wkit_command(cmd, *args):
    """https://wiki.redmodding.org/wolvenkit/wolvenkit-cli/usage/command-list"""
    args = [str(arg) for arg in args]
    wkit_log(f"{cmd} {' '.join(args)}")
    subprocess.run(
        [
            WKIT_EXE,
            cmd,
            *args,
        ],
        # check=True,
        shell=True,
    )


def wkit_import(in_dir, out_dir):
    """
    Description:
      Import raw files into redengine files.

    Usage:
      WolvenKit.CLI import [<path>...] [options]

    Arguments:
      <path>  Input path for raw files. Can be a file or a folder or a list of files/folders.

    Options:
      -p, --path <path>                                           [Deprecated] Input path for raw files. Can be a file or a
                                                                  folder or a list of files/folders.
      -o, --outpath <outpath>                                     Output directory path.  If used with --keep, this is the
                                                                  folder for the redengine files to rebuild.
      -k, --keep                                                  Keep existing CR2W files intact and only append the
                                                                  buffer.
      -v, --verbosity <Detailed|Diagnostic|Minimal|Normal|Quiet>  Sets the verbosity level of the command. Allowed values
                                                                  are q[uiet], m[inimal], n[ormal], d[etailed], and
                                                                  diag[nostic]. [default: Normal]
      -?, -h, --help                                              Show help and usage information

    """
    wkit_command('import', '-p', in_dir, '-o', out_dir)


def archive_info(archive_path:Path):
    """
         Display information of an .archive file.
    Usage:
      WolvenKit.CLI archive [<path>...] [options]
    Arguments:
      <path>  Input archives path. Can be a file or a folder or a list of files/folders.
    Options:
      -w, --pattern <pattern>                                     Search pattern (e.g. *.ink), if both regex and pattern is
                                                                  defined, pattern will be prioritized.
      -r, --regex <regex>                                         Regex search pattern.
      -d, --diff                                                  Dump archive json for diff.
      -l, --list                                                  List all files in archive.
      -v, --verbosity <Detailed|Diagnostic|Minimal|Normal|Quiet>  Sets the verbosity level of the command. Allowed values
                                                                  are q[uiet], m[inimal], n[ormal], d[etailed], and
                                                                  diag[nostic]. [default: Normal]
      -?, -h, --help                                              Show help and usage information
    """
    wkit_command('archive', archive_path, '-d')


def wkit_pack(*in_files, out_dir=None):
    """
    Description:
      Pack resource files into an .archive file.

    Usage:
      WolvenKit.CLI pack [<path>...] [options]

    Arguments:
      <path>  Input folder or folders.

    Options:
      -p, --path <path>                                           [Deprecated] Input folder or folders.
      -o, --outpath <outpath>                                     Output directory to create all archives.
                                                                  If not specified, will output in the same directory.
      -v, --verbosity <Detailed|Diagnostic|Minimal|Normal|Quiet>  Sets the verbosity level of the command. Allowed values
                                                                  are q[uiet], m[inimal], n[ormal], d[etailed], and
                                                                  diag[nostic]. [default: Normal]
      -?, -h, --help                                              Show help and usage information

    """
    args = [*in_files, '-v', 'diagnostic']
    if out_dir:
        args += ['-o', out_dir]
    wkit_command('pack', *args)


def wkit_unbundle(archive_path: Path, out_dir: Path):
    """unbundle -p "PATH TO ARCHIVE" -o "OUTPUT PATH" -w *.mesh"""
    wkit_command('unbundle', '-p', archive_path, '-o', out_dir)


def wkit_uncook(archive_path: Path, out_path: Path, raw_output: Path = None):
    """
          Target an archive to uncook files from.

    Usage:
      WolvenKit.CLI uncook [<path>...] [options]

    Arguments:
      <path>  Input paths to .archive files or folders.

    Options:
      -p, --path <path>                                           [Deprecated] Input paths to .archive files or folders.
      -o, --outpath <outpath>                                     Output directory to extract main files to.
      -gp, --gamepath <gamepath>                                  Path to the Cyberpunk 2077 directory.
      -or, --raw <raw>                                            Optional seperate directory to extract raw files to.
      -w, --pattern <pattern>                                     Use optional search pattern (e.g. *.ink), if both regex
                                                                  and pattern is defined, pattern will be prioritized.
      -r, --regex <regex>                                         Use optional regex pattern.
      --uext <bmp|cube|dds|jpg|png|tga|tiff>                      Format to uncook to (tga, bmp, jpg, png, dds), TGA by
                                                                  default.
      --hash <hash>                                               Extract single file with a given hash.
      -u, --unbundle                                              Also unbundle files.
      -fb, --forcebuffers <forcebuffers>                          Force uncooking to buffers for given extension. e.g. mesh
      -s, --serialize                                             Serialize to JSON
      --mesh-exporter-type <Default|Experimental|REDmod>          Mesh exporter type (Default, Experimental).
      --mesh-export-type <MeshOnly|Multimesh|WithRig>             Mesh export type (MeshOnly, WithMaterials (Default),
                                                                  WithRig, Multimesh).
      --mesh-export-material-repo <mesh-export-material-repo>     Location of the material repo, if not specified, it uses
                                                                  the outpath.
      --mesh-export-lod-filter                                    Filter out lod models.
      --mesh-export-experimental-merged-export                    [EXPERIMENTAL] Merged mesh export. (Only supports Default
                                                                  or WithMaterials, re-import not supported)
      --opus-hashes <opus-hashes>                                 Comma-separated list of hashes to export from .opusinfo.
      -v, --verbosity <Detailed|Diagnostic|Minimal|Normal|Quiet>  Sets the verbosity level of the command. Allowed values
                                                                  are q[uiet], m[inimal], n[ormal], d[etailed], and
                                                                  diag[nostic]. [default: Normal]
      -?, -h, --help                                              Show help and usage information

    """
    cmd = 'uncook'
    args = [archive_path, '--uext', 'png', '-o', out_path]
    if raw_output:
        args += ['-or', raw_output]
    wkit_command(cmd, *args)


def wkit_convert(in_json: Path, out_dir: Path, serialise=False):
    if serialise:
        cmd_i = 's'
    else:
        cmd_i = 'd'
    wkit_command('convert', cmd_i, in_json)


def move_atlas(atlas_raw, out_dir):
    atlas_archive = out_dir / atlas_raw.name
    if atlas_archive.exists():
        wkit_log(f'Atlas file {atlas_archive} exists, deleting')
        atlas_archive.unlink()
    shutil.move(atlas_raw, atlas_archive)
    wkit_log(f'Moved atlas file {atlas_raw} to {atlas_archive}')


def wkit_import_convert(*, archive_images, atlas_json, raw_images):
    wkit_import(in_dir=raw_images, out_dir=archive_images)  # xmbs to /archive
    wkit_convert(in_json=atlas_json, out_dir=archive_images)  # atlas to /archive
    inkatlas = atlas_json.with_suffix('')  # .atlas
    move_atlas(atlas_raw=inkatlas, out_dir= archive_images)

