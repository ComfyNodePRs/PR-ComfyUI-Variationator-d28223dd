"""
ComfyUI Custom Nodes - Image Prompt Orchestration System
Integrates the 20-modifier prompt orchestration system into ComfyUI workflows
"""

import sys
import os
from pathlib import Path

# Add parent directory to path to import orchestrator
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from prompt_orchestrator import PromptOrchestrator, ModifierCategory
    from batch_processor import BatchProcessor
except ImportError:
    print("ERROR: Could not import prompt_orchestrator. Make sure it's in the same directory.")
    raise


class PromptLightingModifierNode:
    """
    Apply a single lighting modifier to a text prompt.
    Choose from 20 pre-defined lighting conditions.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "modifier_id": ("INT", {
                    "default": 7,
                    "min": 1,
                    "max": 20,
                    "step": 1,
                    "display": "number"
                }),
                "preserve_base": ("BOOLEAN", {
                    "default": True
                })
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("modified_prompt",)
    FUNCTION = "apply_modifier"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def apply_modifier(self, text, modifier_id, preserve_base):
        """Apply lighting modifier to the input text"""
        result = self.orchestrator.apply_lighting_modifier(
            text, 
            modifier_id, 
            preserve_base=preserve_base
        )
        return (result,)


class PromptBatchVariationNode:
    """
    Generate multiple prompt variations from a base prompt.
    Outputs multiple strings for batch processing.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "category": (["all", "dry", "wet", "custom"],),
            },
            "optional": {
                "custom_ids": ("STRING", {
                    "default": "1,7,18",
                    "multiline": False
                })
            }
        }
    
    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING", "STRING", "STRING",
                    "STRING", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("var_1", "var_2", "var_3", "var_4", "var_5", 
                    "var_6", "var_7", "var_8", "var_9", "var_10")
    FUNCTION = "generate_variations"
    CATEGORY = "Prompt Orchestration"
    OUTPUT_IS_LIST = (True, True, True, True, True, True, True, True, True, True)
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def generate_variations(self, text, category, custom_ids=""):
        """Generate multiple variations based on category"""
        
        # Determine modifier IDs
        if category == "all":
            modifier_ids = list(range(1, 21))
        elif category == "dry":
            dry_mods = self.orchestrator.get_modifiers_by_category(ModifierCategory.DRY)
            modifier_ids = [m.id for m in dry_mods]
        elif category == "wet":
            wet_mods = self.orchestrator.get_modifiers_by_category(ModifierCategory.WET)
            modifier_ids = [m.id for m in wet_mods]
        else:  # custom
            if custom_ids:
                modifier_ids = [int(x.strip()) for x in custom_ids.split(",") if x.strip()]
            else:
                modifier_ids = [7]  # Default to golden hour
        
        # Generate variations
        variations = self.orchestrator.generate_variation_batch(
            text,
            modifier_ids=modifier_ids
        )
        
        # Extract prompts
        prompts = [v['prompt'] for v in variations]
        
        # Pad to 10 outputs (ComfyUI requirement for fixed outputs)
        while len(prompts) < 10:
            prompts.append(text)  # Use original if not enough variations
        
        # Return as lists (OUTPUT_IS_LIST=True)
        return tuple([prompts[i:i+1] for i in range(10)])


class PromptStyleTransformNode:
    """
    Apply a style transformation to a prompt.
    Choose from built-in styles or provide custom description.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        styles = [
            "custom",
            "pop_art_1960s",
            "bauhaus",
            "art_deco",
            "cyberpunk",
            "minimalist",
            "impressionist",
            "noir",
            "futuristic",
            "vintage",
            "brutalist"
        ]
        
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "style": (styles,),
                "maintain_composition": ("BOOLEAN", {
                    "default": True
                })
            },
            "optional": {
                "custom_style": ("STRING", {
                    "default": "",
                    "multiline": False
                })
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("styled_prompt",)
    FUNCTION = "apply_style"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def apply_style(self, text, style, maintain_composition, custom_style=""):
        """Apply style transformation"""
        
        if style == "custom" and custom_style:
            style_to_use = custom_style
        else:
            style_to_use = style
        
        result = self.orchestrator.apply_style_transformation(
            text,
            style_to_use,
            maintain_composition=maintain_composition
        )
        return (result,)


class PromptSmartVariationNode:
    """
    Smart variation using natural language intent.
    Example: "make it golden hour" or "add cyberpunk style"
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "intent": ("STRING", {
                    "multiline": False,
                    "default": "make it golden hour"
                })
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("smart_prompt",)
    FUNCTION = "smart_vary"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def smart_vary(self, text, intent):
        """Apply smart variation based on natural language intent"""
        result = self.orchestrator.smart_variation(text, intent)
        return (result,)


class PromptPresetCollectionNode:
    """
    Apply a preset collection of modifiers.
    Optimized sets for common use cases.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        presets = [
            "key_moments",
            "commercial",
            "artistic",
            "full_day_cycle",
            "wet_night"
        ]
        
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "preset": (presets,)
            }
        }
    
    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING", "STRING", 
                    "STRING", "STRING", "STRING")
    RETURN_NAMES = ("var_1", "var_2", "var_3", "var_4", 
                    "var_5", "var_6", "var_7", "var_8")
    FUNCTION = "apply_preset"
    CATEGORY = "Prompt Orchestration"
    OUTPUT_IS_LIST = (True, True, True, True, True, True, True, True)
    
    def __init__(self):
        self.processor = BatchProcessor()
    
    def apply_preset(self, text, preset):
        """Apply preset collection"""
        
        variations = self.processor.create_preset_collection(text, preset)
        prompts = [v['prompt'] for v in variations]
        
        # Pad to 8 outputs
        while len(prompts) < 8:
            prompts.append(text)
        
        # Return as lists
        return tuple([prompts[i:i+1] for i in range(8)])


class PromptModifierInfoNode:
    """
    Display information about a specific modifier.
    Useful for understanding what each modifier does.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "modifier_id": ("INT", {
                    "default": 7,
                    "min": 1,
                    "max": 20,
                    "step": 1,
                    "display": "number"
                })
            }
        }
    
    RETURN_TYPES = ("STRING", "STRING", "STRING")
    RETURN_NAMES = ("description", "category", "tags")
    FUNCTION = "get_info"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def get_info(self, modifier_id):
        """Get information about a modifier"""
        
        if modifier_id in self.orchestrator.modifiers:
            modifier = self.orchestrator.modifiers[modifier_id]
            description = modifier.description
            category = modifier.category.value
            tags = ", ".join(modifier.tags)
        else:
            description = "Invalid modifier ID"
            category = "unknown"
            tags = ""
        
        return (description, category, tags)


class PromptCombinerNode:
    """
    Combine multiple text inputs with optional separator.
    Useful for building complex prompts from parts.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text_1": ("STRING", {
                    "multiline": True,
                    "default": ""
                })
            },
            "optional": {
                "text_2": ("STRING", {
                    "multiline": True,
                    "default": ""
                }),
                "text_3": ("STRING", {
                    "multiline": True,
                    "default": ""
                }),
                "text_4": ("STRING", {
                    "multiline": True,
                    "default": ""
                }),
                "separator": ("STRING", {
                    "default": ", ",
                    "multiline": False
                })
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("combined_text",)
    FUNCTION = "combine"
    CATEGORY = "Prompt Orchestration"
    
    def combine(self, text_1, text_2="", text_3="", text_4="", separator=", "):
        """Combine multiple text inputs"""
        
        texts = [t for t in [text_1, text_2, text_3, text_4] if t]
        result = separator.join(texts)
        return (result,)


class PromptRandomModifierNode:
    """
    Apply a random modifier from a category.
    Useful for generating diverse variations.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "category": (["all", "dry", "wet"],),
                "seed": ("INT", {
                    "default": 0,
                    "min": 0,
                    "max": 0xffffffffffffffff
                })
            }
        }
    
    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("modified_prompt", "used_modifier_id")
    FUNCTION = "apply_random"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def apply_random(self, text, category, seed):
        """Apply a random modifier from the selected category"""
        
        import random
        random.seed(seed)
        
        # Get modifiers from category
        if category == "all":
            modifier_ids = list(range(1, 21))
        elif category == "dry":
            dry_mods = self.orchestrator.get_modifiers_by_category(ModifierCategory.DRY)
            modifier_ids = [m.id for m in dry_mods]
        else:  # wet
            wet_mods = self.orchestrator.get_modifiers_by_category(ModifierCategory.WET)
            modifier_ids = [m.id for m in wet_mods]
        
        # Select random modifier
        selected_id = random.choice(modifier_ids)
        
        # Apply it
        result = self.orchestrator.apply_lighting_modifier(text, selected_id)
        
        return (result, selected_id)


class PromptMultiStyleNode:
    """
    Apply multiple styles sequentially.
    Creates layered style transformations.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        styles = [
            "none",
            "pop_art_1960s",
            "bauhaus",
            "art_deco",
            "cyberpunk",
            "minimalist",
            "impressionist",
            "noir",
            "futuristic",
            "vintage",
            "brutalist"
        ]
        
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "style_1": (styles,),
            },
            "optional": {
                "style_2": (styles,),
                "style_3": (styles,),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("multi_styled_prompt",)
    FUNCTION = "apply_multi_style"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def apply_multi_style(self, text, style_1, style_2="none", style_3="none"):
        """Apply multiple styles sequentially"""
        
        result = text
        
        for style in [style_1, style_2, style_3]:
            if style != "none":
                result = self.orchestrator.apply_style_transformation(
                    result, 
                    style, 
                    maintain_composition=False
                )
        
        return (result,)


class PromptSeasonalModifierNode:
    """
    Apply a single seasonal modifier to a text prompt.
    Choose from 20 pre-defined seasonal variations covering all four seasons.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "modifier_id": ("INT", {
                    "default": 7,
                    "min": 1,
                    "max": 20,
                    "step": 1,
                    "display": "number"
                }),
                "preserve_base": ("BOOLEAN", {
                    "default": True
                })
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("modified_prompt",)
    FUNCTION = "apply_modifier"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def apply_modifier(self, text, modifier_id, preserve_base):
        """Apply seasonal modifier to the input text"""
        result = self.orchestrator.apply_seasonal_modifier(
            text, 
            modifier_id, 
            preserve_base=preserve_base
        )
        return (result,)


class PromptLocationModifierNode:
    """
    Apply a single location modifier to a text prompt.
    Choose from 20 generic location categories (urban, rural, interior, natural).
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "multiline": True,
                    "default": "Subject description here"
                }),
                "modifier_id": ("INT", {
                    "default": 7,
                    "min": 1,
                    "max": 20,
                    "step": 1,
                    "display": "number"
                }),
                "preserve_base": ("BOOLEAN", {
                    "default": True
                })
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("modified_prompt",)
    FUNCTION = "apply_modifier"
    CATEGORY = "Prompt Orchestration"
    
    def __init__(self):
        self.orchestrator = PromptOrchestrator()
    
    def apply_modifier(self, text, modifier_id, preserve_base):
        """Apply location modifier to the input text"""
        result = self.orchestrator.apply_location_modifier(
            text, 
            modifier_id, 
            preserve_base=preserve_base
        )
        return (result,)


# Node class mappings for ComfyUI
NODE_CLASS_MAPPINGS = {
    "PromptLightingModifier": PromptLightingModifierNode,
    "PromptBatchVariation": PromptBatchVariationNode,
    "PromptStyleTransform": PromptStyleTransformNode,
    "PromptSmartVariation": PromptSmartVariationNode,
    "PromptPresetCollection": PromptPresetCollectionNode,
    "PromptModifierInfo": PromptModifierInfoNode,
    "PromptCombiner": PromptCombinerNode,
    "PromptRandomModifier": PromptRandomModifierNode,
    "PromptMultiStyle": PromptMultiStyleNode,
    "PromptSeasonalModifier": PromptSeasonalModifierNode,
    "PromptLocationModifier": PromptLocationModifierNode,
}

# Display name mappings
NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptLightingModifier": "Lighting Modifier (Single)",
    "PromptBatchVariation": "Batch Variation Generator",
    "PromptStyleTransform": "Style Transform",
    "PromptSmartVariation": "Smart Variation (NLP)",
    "PromptPresetCollection": "Preset Collection",
    "PromptModifierInfo": "Modifier Info",
    "PromptCombiner": "Prompt Combiner",
    "PromptRandomModifier": "Random Modifier",
    "PromptMultiStyle": "Multi-Style Layer",
    "PromptSeasonalModifier": "Seasonal Modifier (Single)",
    "PromptLocationModifier": "Location Modifier (Single)",
}
