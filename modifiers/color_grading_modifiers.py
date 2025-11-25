"""
Color grading modifiers for color palette and tonal adjustments
20 modifiers covering warm, cool, desaturated, vibrant, and cinematic grades
"""

from typing import List
from core.modifiers import ColorGradingModifier


def get_color_grading_modifiers() -> List[ColorGradingModifier]:
    """Return the list of 20 color grading modifiers"""
    return [
        # WARM TONES (1-4)
        ColorGradingModifier(1, "warm golden tones, amber highlights, sunset palette",
                            ["warm", "golden", "amber", "sunset"]),
        ColorGradingModifier(2, "rich orange glow, copper accents, autumn warmth",
                            ["orange", "copper", "warm", "autumn"]),
        ColorGradingModifier(3, "subtle warmth, honey tones, gentle golden cast",
                            ["subtle", "honey", "golden", "gentle"]),
        ColorGradingModifier(4, "intense heat palette, vibrant warm colors, fiery tones",
                            ["intense", "heat", "vibrant", "fiery"]),
        
        # COOL TONES (5-8)
        ColorGradingModifier(5, "cool blue tones, cyan shadows, winter palette",
                            ["cool", "blue", "cyan", "winter"]),
        ColorGradingModifier(6, "teal and turquoise, aquatic colors, oceanic mood",
                            ["teal", "turquoise", "aquatic", "oceanic"]),
        ColorGradingModifier(7, "steel blue grading, metallic cool, modern palette",
                            ["steel", "blue", "metallic", "modern"]),
        ColorGradingModifier(8, "deep cool shadows, indigo depths, night palette",
                            ["deep", "cool", "indigo", "night"]),
        
        # DESATURATED/MUTED (9-12)
        ColorGradingModifier(9, "desaturated palette, muted colors, subtle tones",
                            ["desaturated", "muted", "subtle"]),
        ColorGradingModifier(10, "near monochrome, minimal color, almost black and white",
                             ["monochrome", "minimal", "black-white"]),
        ColorGradingModifier(11, "bleach bypass look, reduced saturation, contrasty muted",
                             ["bleach-bypass", "reduced-saturation", "contrast"]),
        ColorGradingModifier(12, "faded vintage colors, washed tones, nostalgic palette",
                             ["faded", "vintage", "washed", "nostalgic"]),
        
        # VIBRANT/SATURATED (13-16)
        ColorGradingModifier(13, "highly saturated, vibrant colors, intense palette",
                             ["saturated", "vibrant", "intense"]),
        ColorGradingModifier(14, "neon-infused, electric colors, punchy saturation",
                             ["neon", "electric", "punchy"]),
        ColorGradingModifier(15, "technicolor richness, maximum color, bold palette",
                             ["technicolor", "rich", "maximum", "bold"]),
        ColorGradingModifier(16, "HDR toning, enhanced colors, vivid detail",
                             ["hdr", "enhanced", "vivid"]),
        
        # CINEMATIC GRADES (17-20)
        ColorGradingModifier(17, "teal and orange, cinematic standard, Hollywood grade",
                             ["teal-orange", "cinematic", "hollywood"]),
        ColorGradingModifier(18, "film noir contrast, dramatic blacks, high contrast grade",
                             ["noir", "contrast", "dramatic", "blacks"]),
        ColorGradingModifier(19, "sepia toning, classic warmth, vintage film look",
                             ["sepia", "classic", "vintage", "film"]),
        ColorGradingModifier(20, "cross-processed look, shifted colors, analog aesthetic",
                             ["cross-processed", "shifted", "analog"]),
    ]
