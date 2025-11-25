"""
Era/time period modifiers for temporal and historical context
20 modifiers covering historical, modern, futuristic, and alternate eras
"""

from typing import List
from core.modifiers import EraModifier


def get_era_modifiers() -> List[EraModifier]:
    """Return the list of 20 era modifiers"""
    return [
        # HISTORICAL PERIODS (1-6)
        EraModifier(1, "1920s Art Deco era, jazz age aesthetic, roaring twenties style",
                   ["1920s", "art-deco", "jazz-age", "twenties"]),
        EraModifier(2, "1950s post-war, mid-century modern, classic era",
                   ["1950s", "post-war", "mid-century", "classic"]),
        EraModifier(3, "1960s mod era, space age design, revolutionary period",
                   ["1960s", "mod", "space-age", "revolutionary"]),
        EraModifier(4, "1970s aesthetic, disco era, vintage charm",
                   ["1970s", "disco", "vintage"]),
        EraModifier(5, "1980s style, neon decade, retro-futuristic look",
                   ["1980s", "neon", "retro-futuristic"]),
        EraModifier(6, "1990s aesthetic, late 20th century, pre-digital era",
                   ["1990s", "late-century", "pre-digital"]),
        
        # MODERN PERIODS (7-11)
        EraModifier(7, "early 2000s, Y2K aesthetic, millennium style",
                   ["2000s", "y2k", "millennium"]),
        EraModifier(8, "2010s contemporary, modern classic, recent past",
                   ["2010s", "contemporary", "modern"]),
        EraModifier(9, "current/present day, contemporary cutting edge, now",
                   ["current", "present", "contemporary", "now"]),
        EraModifier(10, "near future, next-gen design, tomorrow's aesthetic",
                    ["near-future", "next-gen", "tomorrow"]),
        EraModifier(11, "timeless design, era-transcendent, eternal style",
                    ["timeless", "transcendent", "eternal"]),
        
        # FUTURISTIC VISIONS (12-16)
        EraModifier(12, "near future, 2030s vision, next decade aesthetic",
                    ["2030s", "near-future", "next-decade"]),
        EraModifier(13, "mid-future, 2050s concept, advanced technology",
                    ["2050s", "mid-future", "advanced"]),
        EraModifier(14, "far future, 2100s vision, distant tomorrow",
                    ["2100s", "far-future", "distant"]),
        EraModifier(15, "cyberpunk future, dystopian high-tech, dark tomorrow",
                    ["cyberpunk", "dystopian", "high-tech"]),
        EraModifier(16, "utopian future, idealized tomorrow, optimistic vision",
                    ["utopian", "idealized", "optimistic"]),
        
        # FANTASY/ALTERNATE (17-20)
        EraModifier(17, "steampunk alternate, Victorian machinery, brass and steam",
                    ["steampunk", "victorian", "brass", "steam"]),
        EraModifier(18, "dieselpunk aesthetic, 1940s alternate, retro-future",
                    ["dieselpunk", "1940s", "retro-future"]),
        EraModifier(19, "retrofuturism, 1950s vision of future, atomic age dreams",
                    ["retrofuturism", "atomic-age", "retro"]),
        EraModifier(20, "anachronistic fusion, time-blended, temporal collision",
                    ["anachronistic", "fusion", "time-blended"]),
    ]
