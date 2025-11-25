"""
Era/Time Period Modifier Node
Apply single era/temporal context modifiers
"""

from core.orchestrator import PromptOrchestrator


class PromptEraModifierNode:
    """
    Apply a single era modifier to a text prompt.
    Choose from 20 time periods and historical contexts.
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
                    "default": 9,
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
        """Apply era modifier to the input text"""
        result = self.orchestrator.apply_era_modifier(
            text, 
            modifier_id, 
            preserve_base=preserve_base
        )
        return (result,)
