"""Exporta os sprites usados pelo HUD da versão web."""
from build_assets import (
    OUT_CLIENT,
    convert_ozj_to_jpg,
    convert_ozt_to_png,
    find_ci_multi,
    s22_dirs,
)


def main() -> None:
    sources = {
        "newui_menu_red.OZJ": "life.jpg",
        "newui_menu_blue.OZJ": "mana.jpg",
        "newui_menu01.OZJ": "quick-slots.jpg",
        "newui_menu_Bt01.OZT": "button-states.png",
        "m_main.OZT": "panel.png",
        "newui_menu_AG.OZJ": "ag.jpg",
        "newui_menu_SD.OZJ": "sd.jpg",
    }
    output = OUT_CLIENT / "ui" / "hud"
    for source_name, output_name in sources.items():
        source = find_ci_multi(s22_dirs("Interface"), source_name)
        if source is None:
            raise FileNotFoundError(f"Sprite do HUD ausente em Interface: {source_name}")
        converter = convert_ozt_to_png if source.suffix.lower() == ".ozt" else convert_ozj_to_jpg
        converter(source, output / output_name)


if __name__ == "__main__":
    main()
