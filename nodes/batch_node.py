"""
Batch Variation Nodes
Generate multiple prompt variations for batch processing
"""

from core.orchestrator import PromptOrchestrator
from core.modifiers import ModifierCategory
from batch_processor import BatchProcessor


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
