"""
ComfyUI Node Registration
Auto-imports and registers all variation nodes
"""

from .lighting_node import PromptLightingModifierNode
from .seasonal_node import PromptSeasonalModifierNode
from .location_node import PromptLocationModifierNode
from .weather_node import PromptWeatherModifierNode
from .mood_node import PromptMoodModifierNode
from .camera_node import PromptCameraModifierNode
from .color_grading_node import PromptColorGradingNode
from .action_node import PromptActionModifierNode
from .era_node import PromptEraModifierNode
from .detail_node import PromptDetailModifierNode
from .composition_node import PromptCompositionNode
from .distance_node import PromptDistanceModifierNode
from .style_node import PromptStyleTransformNode, PromptMultiStyleNode
from .batch_node import PromptBatchVariationNode, PromptPresetCollectionNode
from .utility_nodes import (
    PromptModifierInfoNode,
    PromptCombinerNode,
    PromptRandomModifierNode,
    PromptSmartVariationNode
)


# Node class mappings for ComfyUI
NODE_CLASS_MAPPINGS = {
    # Single modifier nodes
    "PromptLightingModifier": PromptLightingModifierNode,
    "PromptSeasonalModifier": PromptSeasonalModifierNode,
    "PromptLocationModifier": PromptLocationModifierNode,
    "PromptWeatherModifier": PromptWeatherModifierNode,
    "PromptMoodModifier": PromptMoodModifierNode,
    "PromptCameraModifier": PromptCameraModifierNode,
    "PromptColorGrading": PromptColorGradingNode,
    "PromptActionModifier": PromptActionModifierNode,
    "PromptEraModifier": PromptEraModifierNode,
    "PromptDetailModifier": PromptDetailModifierNode,
    "PromptComposition": PromptCompositionNode,
    "PromptDistanceModifier": PromptDistanceModifierNode,
    
    # Style nodes
    "PromptStyleTransform": PromptStyleTransformNode,
    "PromptMultiStyle": PromptMultiStyleNode,
    
    # Batch and collection nodes
    "PromptBatchVariation": PromptBatchVariationNode,
    "PromptPresetCollection": PromptPresetCollectionNode,
    
    # Utility nodes
    "PromptModifierInfo": PromptModifierInfoNode,
    "PromptCombiner": PromptCombinerNode,
    "PromptRandomModifier": PromptRandomModifierNode,
    "PromptSmartVariation": PromptSmartVariationNode,
}

# Display name mappings
NODE_DISPLAY_NAME_MAPPINGS = {
    # Single modifier nodes
    "PromptLightingModifier": "Lighting Modifier (Single)",
    "PromptSeasonalModifier": "Seasonal Modifier (Single)",
    "PromptLocationModifier": "Location Modifier (Single)",
    "PromptWeatherModifier": "Weather Modifier (Single)",
    "PromptMoodModifier": "Mood Modifier (Single)",
    "PromptCameraModifier": "Camera Modifier (Single)",
    "PromptColorGrading": "Color Grading (Single)",
    "PromptActionModifier": "Action Modifier (Single)",
    "PromptEraModifier": "Era Modifier (Single)",
    "PromptDetailModifier": "Detail Modifier (Single)",
    "PromptComposition": "Composition (Single)",
    "PromptDistanceModifier": "Distance Modifier (Single)",
    
    # Style nodes
    "PromptStyleTransform": "Style Transform",
    "PromptMultiStyle": "Multi-Style Layer",
    
    # Batch and collection nodes
    "PromptBatchVariation": "Batch Variation Generator",
    "PromptPresetCollection": "Preset Collection",
    
    # Utility nodes
    "PromptModifierInfo": "Modifier Info",
    "PromptCombiner": "Prompt Combiner",
    "PromptRandomModifier": "Random Modifier",
    "PromptSmartVariation": "Smart Variation (NLP)",
}
