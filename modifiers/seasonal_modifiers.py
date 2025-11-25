"""
Seasonal modifiers covering all four seasons
20 modifiers with DRY/WET categorization
"""

from typing import List
from core.modifiers import SeasonalModifier, ModifierCategory


def get_seasonal_modifiers() -> List[SeasonalModifier]:
    """Return the list of 20 seasonal modifiers"""
    return [
        # SPRING - Fresh, renewal, mixed conditions (DRY: 1-4, WET: 5)
        SeasonalModifier(1, "early spring, fresh green foliage emerging, mild temperature, clear atmosphere", ModifierCategory.DRY,
                        ["spring", "early", "fresh", "green", "clear"]),
        SeasonalModifier(2, "mid spring, blooming flowers, vibrant colors, crisp air", ModifierCategory.DRY,
                        ["spring", "blooming", "flowers", "vibrant"]),
        SeasonalModifier(3, "late spring, lush vegetation, warm days, clear skies", ModifierCategory.DRY,
                        ["spring", "lush", "warm", "clear"]),
        SeasonalModifier(4, "spring morning, dew-laden grass, soft diffused light", ModifierCategory.DRY,
                        ["spring", "morning", "dew", "soft-light"]),
        SeasonalModifier(5, "spring rain aftermath, wet surfaces, fresh clean air, glistening foliage", ModifierCategory.WET,
                        ["spring", "rain", "wet", "fresh", "glistening"]),
        
        # SUMMER - Bright, warm, energetic (DRY: 6-10)
        SeasonalModifier(6, "early summer, bright sunlight, vivid colors, warm atmosphere", ModifierCategory.DRY,
                        ["summer", "bright", "sunlight", "warm", "vivid"]),
        SeasonalModifier(7, "midsummer, intense heat haze, strong contrast, clear sky", ModifierCategory.DRY,
                        ["summer", "heat-haze", "intense", "contrast"]),
        SeasonalModifier(8, "late summer, golden afternoon light, dry atmosphere, rich tones", ModifierCategory.DRY,
                        ["summer", "golden", "afternoon", "dry", "rich"]),
        SeasonalModifier(9, "summer evening, warm glow, long shadows, balmy air", ModifierCategory.DRY,
                        ["summer", "evening", "glow", "shadows", "balmy"]),
        SeasonalModifier(10, "summer twilight, lingering warmth, soft atmospheric haze", ModifierCategory.DRY,
                        ["summer", "twilight", "warm", "haze"]),
        
        # AUTUMN/FALL - Rich colors, changing conditions (DRY: 11-14, WET: 15)
        SeasonalModifier(11, "early autumn, first color changes, crisp air, golden tones", ModifierCategory.DRY,
                        ["autumn", "fall", "golden", "crisp"]),
        SeasonalModifier(12, "mid autumn, peak foliage colors, amber lighting, clear atmosphere", ModifierCategory.DRY,
                        ["autumn", "fall", "foliage", "amber", "clear"]),
        SeasonalModifier(13, "late autumn, bare branches emerging, muted colors, cool air", ModifierCategory.DRY,
                        ["autumn", "fall", "bare", "muted", "cool"]),
        SeasonalModifier(14, "autumn sunset, warm backlighting through falling leaves", ModifierCategory.DRY,
                        ["autumn", "fall", "sunset", "backlight", "leaves"]),
        SeasonalModifier(15, "autumn rain, wet fallen leaves, reflective surfaces, moody atmosphere", ModifierCategory.WET,
                        ["autumn", "fall", "rain", "wet", "leaves", "moody"]),
        
        # WINTER - Cold, stark, dramatic (DRY: 16-17, WET: 18-20)
        SeasonalModifier(16, "early winter, frost-touched surfaces, cold crisp air, pale light", ModifierCategory.DRY,
                        ["winter", "frost", "cold", "crisp", "pale"]),
        SeasonalModifier(17, "clear winter day, bright snow reflections, sharp shadows, cold atmosphere", ModifierCategory.DRY,
                        ["winter", "snow", "bright", "sharp", "cold"]),
        SeasonalModifier(18, "winter evening, fresh snowfall, wet streets, muted ambient light", ModifierCategory.WET,
                        ["winter", "snow", "evening", "wet", "muted"]),
        SeasonalModifier(19, "winter storm aftermath, ice-covered surfaces, wet reflections, dramatic clouds", ModifierCategory.WET,
                        ["winter", "ice", "storm", "wet", "dramatic"]),
        SeasonalModifier(20, "winter night, snow-covered ground, wet roads, cold blue tones", ModifierCategory.WET,
                        ["winter", "night", "snow", "wet", "blue"]),
    ]
