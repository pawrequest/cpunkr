from pathlib import Path

from inkatlas_generator_brk import generate_inkatlas


OUTPUT_FOLDER = Path(__file__).parent.parent.parent.parent / 'output'
INPUT_FOLDER = r'D:\data\cp77\1024'
ATLAS_NAME = 'randy'
OUTPUT_FOLDER = Path(OUTPUT_FOLDER)
INPUT_FOLDER = Path(INPUT_FOLDER)

if __name__ == '__main__':
    generate_inkatlas(out_dir=OUTPUT_FOLDER, in_dir=INPUT_FOLDER, atlas_name=ATLAS_NAME)
