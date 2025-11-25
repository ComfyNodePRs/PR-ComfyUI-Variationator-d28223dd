"""
Debug script to test if imports work correctly
"""

import sys
from pathlib import Path

# Add current directory to path (same as __init__.py)
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

print("Testing imports...")
print(f"Current dir: {current_dir}")
print(f"Sys path includes: {str(current_dir) in sys.path}")

try:
    print("\n1. Testing core.modifiers import...")
    from core.modifiers import ModifierCategory, LightingModifier
    print("   ✓ core.modifiers OK")
except Exception as e:
    print(f"   ✗ core.modifiers FAILED: {e}")

try:
    print("\n2. Testing core.orchestrator import...")
    from core.orchestrator import PromptOrchestrator
    print("   ✓ core.orchestrator OK")
except Exception as e:
    print(f"   ✗ core.orchestrator FAILED: {e}")

try:
    print("\n3. Testing modifiers.lighting_modifiers import...")
    from modifiers.lighting_modifiers import get_lighting_modifiers
    mods = get_lighting_modifiers()
    print(f"   ✓ modifiers.lighting_modifiers OK ({len(mods)} modifiers)")
except Exception as e:
    print(f"   ✗ modifiers.lighting_modifiers FAILED: {e}")

try:
    print("\n4. Testing nodes.lighting_node import...")
    from nodes.lighting_node import PromptLightingModifierNode
    print("   ✓ nodes.lighting_node OK")
except Exception as e:
    print(f"   ✗ nodes.lighting_node FAILED: {e}")

try:
    print("\n5. Testing nodes package import...")
    from nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS
    print(f"   ✓ nodes package OK")
    print(f"   NODE_CLASS_MAPPINGS has {len(NODE_CLASS_MAPPINGS)} nodes")
    print(f"   NODE_DISPLAY_NAME_MAPPINGS has {len(NODE_DISPLAY_NAME_MAPPINGS)} names")
    print(f"\n   Available nodes:")
    for key in sorted(NODE_CLASS_MAPPINGS.keys()):
        print(f"     - {key}")
except Exception as e:
    print(f"   ✗ nodes package FAILED: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*80)
print("Import test complete")
print("="*80)
