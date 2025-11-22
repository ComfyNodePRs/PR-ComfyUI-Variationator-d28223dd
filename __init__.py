"""
Prompt Orchestration System - ComfyUI Custom Nodes
Integration package for advanced prompt manipulation in ComfyUI workflows
"""

from .prompt_orchestration_nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

# Version info
__version__ = "1.0.0"
__author__ = "Prompt Orchestration System"
__description__ = "Advanced prompt manipulation with 20 lighting modifiers and unlimited style transformations"

# Print loading confirmation
print(f"\n{'='*80}")
print(f"Prompt Orchestration Nodes v{__version__} loaded successfully!")
print(f"  - 9 custom nodes available")
print(f"  - 20 lighting modifiers (DRY/WET categories)")
print(f"  - 10+ built-in style templates")
print(f"  - Category: 'Prompt Orchestration'")
print(f"{'='*80}\n")