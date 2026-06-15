"""Python wrapper for Wkit commands. Docstrings are from the underlying native funcs - not all params are implemented in python yet"""

import shutil
import subprocess
from enum import StrEnum
from pathlib import Path

from cpunkr.config import logger, WKIT_EXE


def wkit_command(cmd, *args):
    """https://wiki.redmodding.org/wolvenkit/wolvenkit-cli/usage/command-list"""
    args = [str(arg) for arg in args]
    logger.info(f'WKit Command Called: {cmd} {" ".join(args)}')
    return subprocess.run(
        [
            WKIT_EXE,
            cmd,
            *args,
        ],
        # check=True,
        shell=True,
    )


def wkit_import(path: Path, out_path: Path):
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
    wkit_command('import', '-p', str(path), '-o', str(out_path))


class Verbosity(StrEnum):
    QUIET = 'q'
    MINIMAL = 'm'
    NORMAL = 'n'
    DETAILED = 'd'
    DIAGNOSTIC = 'diag'


def wkit_archive_info(
    archive_path: Path,
    *,
    diff: bool = False,
    pattern: str = None,
    regex: str = None,
    list_files: bool = False,
    verbosity: Verbosity = Verbosity.NORMAL,
):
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
    args = [str(archive_path)]
    if diff:
        args.append('-d')
    if pattern:
        args += ['-w', pattern]
    if regex:
        args += ['-r', regex]
    if list_files:
        args.append('-l')
    args += ['-v', verbosity]

    return wkit_command('archive', archive_path, '-d')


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


def replace_inkatlas(atlas_json, out_dir):
    atlas_inkatlas = out_dir / atlas_json.name
    if atlas_inkatlas.exists():
        logger.info(f'Atlas file {atlas_inkatlas} exists, deleting')
        atlas_inkatlas.unlink()
    shutil.move(atlas_json, atlas_inkatlas)
    logger.info(f'Moved atlas file {atlas_json} to {atlas_inkatlas}')


def wkit_import_convert(*, atlas_images, atlas_json, raw_images):
    wkit_import(path=raw_images, out_path=atlas_images)  # xmbs to /archive
    wkit_convert(in_json=atlas_json, out_dir=atlas_images)  # atlas to /archive
    inkatlas = atlas_json.with_suffix('')  # .atlas
    replace_inkatlas(atlas_json=inkatlas, out_dir=atlas_images)
