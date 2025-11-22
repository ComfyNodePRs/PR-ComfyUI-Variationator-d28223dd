"""
Image Prompt Orchestration System
Automated text input manipulation for image generation variations
"""

from typing import List, Dict, Optional, Callable
from dataclasses import dataclass
from enum import Enum


class ModifierCategory(Enum):
    """Categories for lighting/environment modifiers"""
    DRY = "dry"
    WET = "wet"


@dataclass
class LightingModifier:
    """Represents a lighting/time-of-day modifier"""
    id: int
    description: str
    category: ModifierCategory
    tags: List[str]


class PromptOrchestrator:
    """
    Main orchestration class for image prompt variation automation.
    Handles text input manipulation and modifier application.
    """
    
    # 20 plug-and-play USER_MODIFIERS (anchor-agnostic)
    MODIFIERS = [
        # DRY (universal, no location assumptions)
        LightingModifier(1, "sunrise, car-friendly side-light, clear sky", ModifierCategory.DRY, 
                        ["sunrise", "morning", "side-light", "clear"]),
        LightingModifier(2, "early morning, subtle back-light along the road axis, clear sky", ModifierCategory.DRY,
                        ["early-morning", "back-light", "clear"]),
        LightingModifier(3, "late morning, high-sun hard light for crisp body lines, clear sky", ModifierCategory.DRY,
                        ["late-morning", "hard-light", "crisp", "clear"]),
        LightingModifier(4, "midday, crisp hard sunlight, clear sky", ModifierCategory.DRY,
                        ["midday", "hard-light", "clear"]),
        LightingModifier(5, "early afternoon, gentle side-light, clear sky", ModifierCategory.DRY,
                        ["afternoon", "side-light", "clear"]),
        LightingModifier(6, "late afternoon, long shadow geometry, clear sky", ModifierCategory.DRY,
                        ["afternoon", "shadows", "clear"]),
        LightingModifier(7, "golden hour, warm low-angle side-light, clear sky", ModifierCategory.DRY,
                        ["golden-hour", "warm", "side-light", "clear"]),
        LightingModifier(8, "sunset, soft rim-lit edges, clear sky", ModifierCategory.DRY,
                        ["sunset", "rim-light", "clear"]),
        LightingModifier(9, "twilight, residual glow, clear sky", ModifierCategory.DRY,
                        ["twilight", "glow", "clear"]),
        LightingModifier(10, "blue hour, deep clear sky", ModifierCategory.DRY,
                        ["blue-hour", "clear"]),
        LightingModifier(11, "night, clear sky with clean highlights", ModifierCategory.DRY,
                        ["night", "clear", "highlights"]),
        LightingModifier(12, "moonlit night, clear sky", ModifierCategory.DRY,
                        ["night", "moonlit", "clear"]),
        LightingModifier(13, "early morning, three-quarter back-light, clear sky", ModifierCategory.DRY,
                        ["morning", "back-light", "clear"]),
        LightingModifier(14, "late afternoon, subtle back-light along the road axis, clear sky", ModifierCategory.DRY,
                        ["afternoon", "back-light", "clear"]),
        LightingModifier(15, "evening, car-friendly side-light, clear sky", ModifierCategory.DRY,
                        ["evening", "side-light", "clear"]),
        LightingModifier(16, "dawn, clean low-haze air, clear sky", ModifierCategory.DRY,
                        ["dawn", "haze", "clear"]),
        
        # WET (low-light only; triggers wet mode)
        LightingModifier(17, "predawn blue hour, wet road, subtle back-light along the road axis", ModifierCategory.WET,
                        ["predawn", "blue-hour", "wet", "back-light"]),
        LightingModifier(18, "blue hour, wet road, car-friendly side-light", ModifierCategory.WET,
                        ["blue-hour", "wet", "side-light"]),
        LightingModifier(19, "twilight, wet road, residual glow, clear sky", ModifierCategory.WET,
                        ["twilight", "wet", "glow"]),
        LightingModifier(20, "night, wet street, clear sky (buildings visible → warm interior lights glowing)", ModifierCategory.WET,
                        ["night", "wet", "interior-lights"]),
    ]
    
    def __init__(self):
        """Initialize the orchestrator with default modifiers"""
        self.modifiers = {m.id: m for m in self.MODIFIERS}
        self.custom_style_templates = self._load_style_templates()
    
    def _load_style_templates(self) -> Dict[str, str]:
        """Load predefined style transformation templates"""
        return {
            "pop_art_1960s": "1960s pop art style with bright colors, bold graphics, and commercial aesthetics",
            "bauhaus": "Bauhaus style with geometric forms, primary colors, and modernist principles",
            "art_deco": "Art Deco style with geometric patterns, luxurious details, and streamlined forms",
            "cyberpunk": "cyberpunk aesthetic with neon lights, high-tech elements, and dystopian atmosphere",
            "minimalist": "minimalist style with clean lines, negative space, and essential elements only",
            "impressionist": "impressionist painting style with visible brushstrokes and emphasis on light",
            "noir": "film noir style with dramatic shadows, high contrast, and moody atmosphere",
            "futuristic": "futuristic design with sleek forms, advanced materials, and sci-fi elements",
            "vintage": "vintage aesthetic with retro colors, grain, and nostalgic atmosphere",
            "brutalist": "brutalist architecture style with raw concrete, geometric forms, and bold structure",
        }
    
    def apply_lighting_modifier(self, base_prompt: str, modifier_id: int, 
                               preserve_base: bool = True) -> str:
        """
        Apply a lighting modifier to a base prompt.
        
        Args:
            base_prompt: The original prompt text
            modifier_id: ID of the modifier to apply (1-20)
            preserve_base: If True, append modifier; if False, replace lighting info
            
        Returns:
            Modified prompt string
        """
        if modifier_id not in self.modifiers:
            raise ValueError(f"Invalid modifier_id: {modifier_id}. Must be 1-20.")
        
        modifier = self.modifiers[modifier_id]
        
        if preserve_base:
            # Append the modifier to maintain original composition
            return f"{base_prompt}, {modifier.description}"
        else:
            # Replace lighting-related content
            cleaned_prompt = self._strip_lighting_keywords(base_prompt)
            return f"{cleaned_prompt}, {modifier.description}"
    
    def _strip_lighting_keywords(self, prompt: str) -> str:
        """Remove common lighting/time-of-day keywords from prompt"""
        lighting_keywords = [
            "sunrise", "sunset", "morning", "afternoon", "evening", "night", "twilight",
            "blue hour", "golden hour", "dawn", "dusk", "midday", "noon",
            "clear sky", "cloudy", "overcast", "back-light", "side-light", "rim-light",
            "wet road", "wet street", "dry", "moonlit", "sunlit"
        ]
        
        cleaned = prompt
        for keyword in lighting_keywords:
            # Case-insensitive removal
            cleaned = cleaned.replace(keyword, "")
            cleaned = cleaned.replace(keyword.title(), "")
            cleaned = cleaned.replace(keyword.upper(), "")
        
        # Clean up extra commas and spaces
        cleaned = " ".join(cleaned.split())
        cleaned = cleaned.replace(" ,", ",").replace(",,", ",")
        cleaned = cleaned.strip(", ")
        
        return cleaned
    
    def apply_style_transformation(self, base_prompt: str, style: str, 
                                   maintain_composition: bool = True) -> str:
        """
        Apply a style transformation to a prompt.
        
        Args:
            base_prompt: The original prompt text
            style: Style name (from templates) or custom style description
            maintain_composition: Whether to explicitly state composition preservation
            
        Returns:
            Style-transformed prompt string
        """
        # Check if it's a predefined style
        if style.lower().replace(" ", "_") in self.custom_style_templates:
            style_desc = self.custom_style_templates[style.lower().replace(" ", "_")]
        else:
            style_desc = style
        
        if maintain_composition:
            return f"Transform to {style_desc} while maintaining the original composition. Base scene: {base_prompt}"
        else:
            return f"{base_prompt}, {style_desc}"
    
    def generate_variation_batch(self, base_prompt: str, 
                                modifier_ids: Optional[List[int]] = None,
                                include_styles: Optional[List[str]] = None) -> List[Dict[str, str]]:
        """
        Generate a batch of prompt variations.
        
        Args:
            base_prompt: The original prompt text
            modifier_ids: List of modifier IDs to apply (None = all 20)
            include_styles: List of style transformations to include (None = none)
            
        Returns:
            List of dictionaries with 'id', 'type', 'description', and 'prompt' keys
        """
        variations = []
        
        # Generate lighting variations
        if modifier_ids is None:
            modifier_ids = list(range(1, 21))
        
        for mod_id in modifier_ids:
            modifier = self.modifiers[mod_id]
            prompt = self.apply_lighting_modifier(base_prompt, mod_id)
            variations.append({
                "id": f"lighting_{mod_id}",
                "type": "lighting",
                "category": modifier.category.value,
                "description": modifier.description,
                "prompt": prompt
            })
        
        # Generate style variations
        if include_styles:
            for idx, style in enumerate(include_styles, 1):
                prompt = self.apply_style_transformation(base_prompt, style)
                variations.append({
                    "id": f"style_{idx}",
                    "type": "style",
                    "category": "transformation",
                    "description": style,
                    "prompt": prompt
                })
        
        return variations
    
    def get_modifiers_by_category(self, category: ModifierCategory) -> List[LightingModifier]:
        """Get all modifiers of a specific category (DRY/WET)"""
        return [m for m in self.modifiers.values() if m.category == category]
    
    def get_modifiers_by_tags(self, tags: List[str]) -> List[LightingModifier]:
        """Get modifiers that match any of the specified tags"""
        return [m for m in self.modifiers.values() 
                if any(tag in m.tags for tag in tags)]
    
    def create_custom_pipeline(self, base_prompt: str, 
                              transformations: List[Callable]) -> str:
        """
        Apply a custom sequence of transformations to a prompt.
        
        Args:
            base_prompt: The original prompt text
            transformations: List of transformation functions to apply in sequence
            
        Returns:
            Final transformed prompt string
        """
        result = base_prompt
        for transform in transformations:
            result = transform(result)
        return result
    
    def export_variations(self, variations: List[Dict[str, str]], 
                         format: str = "txt") -> str:
        """
        Export variations to a formatted string.
        
        Args:
            variations: List of variation dictionaries
            format: Export format ('txt', 'json', 'csv')
            
        Returns:
            Formatted string representation
        """
        if format == "json":
            import json
            return json.dumps(variations, indent=2)
        
        elif format == "csv":
            lines = ["id,type,category,description,prompt"]
            for v in variations:
                # Escape commas in fields
                line = f"{v['id']},{v['type']},{v['category']},\"{v['description']}\",\"{v['prompt']}\""
                lines.append(line)
            return "\n".join(lines)
        
        else:  # txt format
            lines = []
            for v in variations:
                lines.append(f"[{v['id']}] {v['type'].upper()} - {v['category']}")
                lines.append(f"Description: {v['description']}")
                lines.append(f"Prompt: {v['prompt']}")
                lines.append("-" * 80)
            return "\n".join(lines)
    
    def smart_variation(self, base_prompt: str, intent: str) -> str:
        """
        Apply intelligent variation based on natural language intent.
        
        Args:
            base_prompt: The original prompt text
            intent: Natural language description of desired variation
            
        Returns:
            Modified prompt string
        """
        intent_lower = intent.lower()
        
        # Detect time-of-day intents
        time_mappings = {
            "morning": [1, 2, 3],
            "sunrise": [1],
            "afternoon": [5, 6, 14],
            "golden hour": [7],
            "sunset": [8],
            "evening": [15],
            "night": [11, 12],
            "twilight": [9],
            "blue hour": [10, 17, 18],
            "wet": [17, 18, 19, 20]
        }
        
        for keyword, mod_ids in time_mappings.items():
            if keyword in intent_lower:
                # Use first matching modifier
                return self.apply_lighting_modifier(base_prompt, mod_ids[0])
        
        # Detect style intents
        if "style" in intent_lower or "aesthetic" in intent_lower:
            for style_name in self.custom_style_templates.keys():
                if style_name.replace("_", " ") in intent_lower:
                    return self.apply_style_transformation(base_prompt, style_name)
        
        # Default: treat as custom style description
        return self.apply_style_transformation(base_prompt, intent)


def demo_usage():
    """Demonstration of the orchestrator capabilities"""
    orchestrator = PromptOrchestrator()
    
    # Base prompt example
    base_prompt = "Modern sports car on coastal highway, dramatic ocean backdrop"
    
    print("=" * 80)
    print("IMAGE PROMPT ORCHESTRATION SYSTEM - DEMO")
    print("=" * 80)
    print(f"\nBase Prompt: {base_prompt}\n")
    
    # Example 1: Apply single lighting modifier
    print("EXAMPLE 1: Applying Golden Hour Lighting (Modifier #7)")
    print("-" * 80)
    golden_hour = orchestrator.apply_lighting_modifier(base_prompt, 7)
    print(golden_hour)
    print()
    
    # Example 2: Apply wet condition
    print("EXAMPLE 2: Applying Blue Hour Wet Road (Modifier #18)")
    print("-" * 80)
    wet_night = orchestrator.apply_lighting_modifier(base_prompt, 18)
    print(wet_night)
    print()
    
    # Example 3: Style transformation
    print("EXAMPLE 3: Style Transformation - Cyberpunk")
    print("-" * 80)
    cyberpunk = orchestrator.apply_style_transformation(base_prompt, "cyberpunk")
    print(cyberpunk)
    print()
    
    # Example 4: Generate batch variations
    print("EXAMPLE 4: Batch Generation (First 5 Modifiers)")
    print("-" * 80)
    batch = orchestrator.generate_variation_batch(base_prompt, modifier_ids=[1, 2, 3, 4, 5])
    for variation in batch:
        print(f"[{variation['id']}] {variation['description']}")
        print(f"  → {variation['prompt'][:100]}...")
        print()
    
    # Example 5: Smart variation with natural language
    print("EXAMPLE 5: Smart Variation with Natural Language")
    print("-" * 80)
    smart_result = orchestrator.smart_variation(base_prompt, "make it golden hour with warm lighting")
    print(smart_result)
    print()
    
    # Example 6: Get modifiers by category
    print("EXAMPLE 6: All WET Category Modifiers")
    print("-" * 80)
    wet_mods = orchestrator.get_modifiers_by_category(ModifierCategory.WET)
    for mod in wet_mods:
        print(f"#{mod.id}: {mod.description}")
    print()


if __name__ == "__main__":
    demo_usage()
