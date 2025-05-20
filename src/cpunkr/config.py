import os
from functools import partial
from pathlib import Path

from loguru import logger

wkit_log = partial(logger.info, category='wkit command')
WKIT_EXE = os.getenv(
    'WKIT', r'C:\Program Files (x86)\WolvenKit.Console-8.16.1\WolvenKit.CLI.exe'
)
HOT_DIR = Path(r'D:\GAMES\Cyberpunk 2077\archive\pc\hot')
MOD_DIR = Path(r'D:\GAMES\Cyberpunk 2077\archive\pc\mod')
