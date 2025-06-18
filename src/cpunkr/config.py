import os
from pathlib import Path

try:
    import loguru

    logger = loguru.logger
except ImportError:
    loguru = None
    import logging

    logger = logging.getLogger('cpunkr')
    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(logging.INFO)
    formatter = logging.Formatter(
        '{asctime} - {levelname} - {message}',
        style='{',
        datefmt='%Y-%m-%d %H:%M',
    )
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)
    logger.setLevel(logging.INFO)



WKIT_EXE = Path(os.getenv('WKIT_EXE', r'C:\Program Files (x86)\WolvenKit.Console-8.16.1\WolvenKit.CLI.exe'))
if not WKIT_EXE.exists():
    logger.error(
        f'WolvenKit executable not found at {WKIT_EXE}. Please set the WKIT_EXE environment variable correctly.'
    )
    raise FileNotFoundError(f'WolvenKit executable not found at {WKIT_EXE}.')

GAME_DIR = Path(os.getenv('CYBERPUNK_GAME_DIR', ''))
if not GAME_DIR.exists():
    logger.error(
        'Cyberpunk 2077 game directory not found. Please set the CYBERPUNK_GAME_DIR environment variable correctly.'
    )
    raise FileNotFoundError(
        'Cyberpunk 2077 game directory not found. Please set the CYBERPUNK_GAME_DIR environment variable correctly.'
    )
GAME_EXE = GAME_DIR / 'bin/x64/Cyberpunk2077.exe'

if not GAME_EXE.exists():
    msg = f'Cyberpunk 2077 executable not found at {GAME_EXE}. Please set the CYBERPUNK_DIR environment variable correctly.'
    logger.error(msg)
    raise FileNotFoundError(msg)


HOT_DIR = Path(GAME_DIR / 'archive/pc/hot')
MOD_DIR = Path(GAME_DIR / 'archive/pc/mod')



