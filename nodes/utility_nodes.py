"""
Utility Nodes
Helper nodes for prompt manipulation and information
"""

import random
from core.orchestrator import PromptOrchestrator
from core.modifiers import ModifierCategory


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
