"""
Style Transform Nodes
Apply artistic and aesthetic style transformations
"""

from core.orchestrator import PromptOrchestrator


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
