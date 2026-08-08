# -*- coding: utf-8 -*-
import sys
from pathlib import Path


def asset_root():
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent


def image_path(name):
    return str(asset_root() / "images" / name)


def font_path(name="PressStart2P-Regular.ttf"):
    return str(asset_root() / "fonts" / name)
