import os
import subprocess
import sys
from pathlib import Path

CP_ENV = 'REDCLI_GAME'
WK_ENV = 'WKIT_EXE'

def set_env_var(var_name: str, default_value: str):
    subprocess.run(['setx', var_name, default_value], check=True)

try:
    import loguru

    logger = loguru.logger
except ImportError:
    loguru = None
    import logging

    logger = logging.getLogger('cpunkr')
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setLevel(logging.INFO)
    formatter = logging.Formatter(
        '{asctime} - {levelname} - {message}',
        style='{',
        datefmt='%Y-%m-%d %H:%M',
    )
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)
    logger.setLevel(logging.INFO)
    logger.info("Loguru not available, using standard logging.")


WKIT_EXE = Path(os.getenv(WK_ENV, ''))
while not WKIT_EXE.exists() or not WKIT_EXE.is_file():
    logger.error(
        f'WolvenKit executable not found at {WKIT_EXE}. Please set the WKIT_EXE environment variable correctly.'
    )
    wkt = input('Enter the path to your WolvenKit executable: ')
    WKIT_EXE = Path(wkt).resolve()
    if not WKIT_EXE.exists():
        raise FileNotFoundError(f'WolvenKit executable not found at {WKIT_EXE}.')
    logger.info(f'Setting User Environment Variable {WK_ENV} to {WKIT_EXE}')
    set_env_var(WK_ENV, str(WKIT_EXE))


GAME_DIR = Path(os.getenv(CP_ENV, ''))
GAME_EXE = GAME_DIR / 'bin/x64/Cyberpunk2077.exe'

while not GAME_EXE.exists() and not GAME_EXE.is_file():
    msg = f'Cyberpunk2077.exe not found at {GAME_DIR}/bin/x64/Cyberpunk2077.exe. Please set the CYBERPUNK_DIR environment variable correctly.'
    logger.error(msg)
    punk = input('Enter the path to your Cyberpunk 2077 game directory: ').strip('"')
    GAME_DIR = Path(punk)
    GAME_EXE = GAME_DIR / 'bin/x64/Cyberpunk2077.exe'
    if GAME_EXE.exists():
        logger.info(f'Setting User Environment Variable {CP_ENV} to {GAME_DIR}')
        set_env_var(CP_ENV, str(GAME_DIR))

HOT_DIR = Path(GAME_DIR / 'archive/pc/hot')
MOD_DIR = Path(GAME_DIR / 'archive/pc/mod')



