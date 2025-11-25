# Variationator Node Reference

**Complete guide to all 19 ComfyUI nodes**

Version 2.0.0

---

## Overview

The Variationator system provides 19 custom nodes for ComfyUI, organized into four categories:

- **12 Single Modifier Nodes** - One for each variation dimension
- **2 Style Nodes** - Style transformation and multi-style layering
- **2 Batch Nodes** - Generate multiple variations for batch processing
- **4 Utility Nodes** - Helper nodes for workflows

All nodes appear in ComfyUI under the **"Prompt Orchestration"** category.

---

## Table of Contents

### Single Modifier Nodes
1. [Lighting Modifier](#1-lighting-modifier-single)
2. [Seasonal Modifier](#2-seasonal-modifier-single)
3. [Location Modifier](#3-location-modifier-single)
4. [Weather Modifier](#4-weather-modifier-single)
5. [Mood Modifier](#5-mood-modifier-single)
6. [Camera Modifier](#6-camera-modifier-single)
7. [Color Grading](#7-color-grading-single)
8. [Action Modifier](#8-action-modifier-single)
9. [Era Modifier](#9-era-modifier-single)
10. [Detail Modifier](#10-detail-modifier-single)
11. [Composition](#11-composition-single)
12. [Distance Modifier](#12-distance-modifier-single)

### Style Nodes
13. [Style Transform](#13-style-transform)
14. [Multi-Style Layer](#14-multi-style-layer)

### Batch Nodes
15. [Batch Variation Generator](#15-batch-variation-generator)
16. [Preset Collection](#16-preset-collection)

### Utility Nodes
17. [Modifier Info](#17-modifier-info)
18. [Prompt Combiner](#18-prompt-combiner)
19. [Random Modifier](#19-random-modifier)
20. [Smart Variation (NLP)](#20-smart-variation-nlp)

---

## Single Modifier Nodes

### 1. Lighting Modifier (Single)

Apply a single lighting modifier from 20 time-of-day and lighting conditions.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Lighting modifier ID
- `preserve_base` (BOOLEAN) - Append modifier to base prompt (true) or replace (false)

**Outputs:**
- `modified_prompt` (STRING) - Prompt with lighting modifier applied

**Example:**
```
Input: "Sports car on mountain road"
Modifier ID: 7 (Golden hour)
Output: "Sports car on mountain road, golden hour, warm low-angle side-light, clear sky"
```

**Modifier Categories:**
- DRY (1-16): Clear conditions, universal use
- WET (17-20): Low-light with wet surfaces

---

### 2. Seasonal Modifier (Single)

Apply seasonal modifiers covering Spring, Summer, Autumn, and Winter.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Seasonal modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with seasonal modifier

**Example:**
```
Input: "Forest landscape"
Modifier ID: 12 (Mid autumn)
Output: "Forest landscape, mid autumn, peak foliage colors, amber lighting, clear atmosphere"
```

**Seasonal Ranges:**
- Spring: 1-5
- Summer: 6-10
- Autumn: 11-15
- Winter: 16-20

---

### 3. Location Modifier (Single)

Apply environmental setting modifiers (Urban, Rural, Interior, Special).

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Location modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with location context

**Example:**
```
Input: "Vintage motorcycle"
Modifier ID: 13 (Private garage)
Output: "Vintage motorcycle, private garage setting, enclosed space, workshop atmosphere, personal storage"
```

**Location Categories:**
- Urban: 1-6
- Rural/Country: 7-11
- Interior: 12-15
- Other Environments: 16-20

---

### 4. Weather Modifier (Single)

Apply atmospheric and weather condition modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Weather modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with weather conditions

**Example:**
```
Input: "City street scene"
Modifier ID: 15 (Dense fog)
Output: "City street scene, dense fog, limited visibility, mysterious ambiance"
```

**Weather Types:**
- Clear: 1-4
- Cloudy: 5-8
- Precipitation: 9-13
- Atmospheric Effects: 14-20

---

### 5. Mood Modifier (Single)

Apply emotional and atmospheric tone modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Mood modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with mood applied

**Example:**
```
Input: "Product photography"
Modifier ID: 13 (Luxurious elegance)
Output: "Product photography, luxurious elegance, premium quality, sophisticated presence"
```

**Mood Categories:**
- Energetic/Dynamic: 1-4
- Calm/Serene: 5-8
- Mysterious: 9-12
- Luxurious: 13-16
- Epic/Heroic: 17-20

---

### 6. Camera Modifier (Single)

Apply photography and camera technique modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Camera modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with camera technique

**Example:**
```
Input: "Architectural detail"
Modifier ID: 7 (Low angle shot)
Output: "Architectural detail, low angle shot, dramatic upward perspective, heroic view"
```

**Camera Categories:**
- Lens/Focal Length: 1-5
- Shooting Angles: 6-10
- Shot Types: 11-15
- Camera Movement/Style: 16-20

---

### 7. Color Grading (Single)

Apply color palette and tonal adjustment modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Color grading modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with color grading

**Example:**
```
Input: "Portrait photography"
Modifier ID: 17 (Teal and orange)
Output: "Portrait photography, teal and orange, cinematic standard, Hollywood grade"
```

**Grading Categories:**
- Warm Tones: 1-4
- Cool Tones: 5-8
- Desaturated: 9-12
- Vibrant: 13-16
- Cinematic: 17-20

---

### 8. Action Modifier (Single)

Apply dynamic states and narrative context modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Action modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with action context

**Example:**
```
Input: "Racing car"
Modifier ID: 7 (Racing/competing)
Output: "Racing car, racing/competing, high speed action, competitive scene"
```

**Action Categories:**
- Motion States: 1-5
- Active Scenarios: 6-10
- Environmental Interaction: 11-15
- Presentation Contexts: 16-20

---

### 9. Era Modifier (Single)

Apply time period and historical context modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Era modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with era context

**Example:**
```
Input: "City street scene"
Modifier ID: 5 (1980s style)
Output: "City street scene, 1980s style, neon decade, retro-futuristic look"
```

**Era Categories:**
- Historical: 1-6
- Modern: 7-11
- Futuristic: 12-16
- Fantasy/Alternate: 17-20

---

### 10. Detail Modifier (Single)

Apply detail level and focus control modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Detail modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with detail control

**Example:**
```
Input: "Macro photography"
Modifier ID: 1 (Ultra-detailed)
Output: "Macro photography, ultra-detailed, maximum resolution, every nuance visible"
```

**Detail Categories:**
- Detail Level: 1-5
- Focus Distribution: 6-10
- Emphasis Techniques: 11-15
- Rendering Style: 16-20

---

### 11. Composition (Single)

Apply compositional and framing technique modifiers.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Composition modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with composition

**Example:**
```
Input: "Product shot"
Modifier ID: 1 (Rule of thirds)
Output: "Product shot, rule of thirds, balanced placement, classic composition"
```

**Composition Categories:**
- Classical Rules: 1-5
- Dynamic Compositions: 6-10
- Negative Space: 11-15
- Advanced Techniques: 16-20

---

### 12. Distance Modifier (Single)

Apply spatial relationship and proximity modifiers for exploring different distances and vertical positions.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `modifier_id` (INT, 1-20) - Distance modifier ID
- `preserve_base` (BOOLEAN) - Append or replace

**Outputs:**
- `modified_prompt` (STRING) - Prompt with distance modifier

**Example:**
```
Input: "Portrait of a person"
Modifier ID: 7 (Medium portrait distance)
Output: "Portrait of a person, medium portrait distance, waist to head framing, conversational proximity"
```

**Distance Categories:**
- Proximity Ranges: 1-5 (Extreme macro to Casual proximity)
- Mid-Range Distances: 6-10 (Portrait to Wide contextual)
- Long Distances: 11-15 (Distant to Remote perspective)
- Vertical Position Variations: 16-20 (Ground level to Extreme altitude)

**Note:** Distance complements the Camera dimension - Camera focuses on technical photography aspects (angles, lenses), while Distance explores spatial relationships and proximity to enhance subject focus through varied perspectives.

---

## Style Nodes

### 13. Style Transform

Apply artistic style transformations with built-in templates or custom styles.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `style` (DROPDOWN) - Choose from predefined styles or "custom"
- `maintain_composition` (BOOLEAN) - Keep original composition structure
- `custom_style` (STRING, optional) - Your custom style description when style="custom"

**Outputs:**
- `styled_prompt` (STRING) - Style-transformed prompt

**Built-in Styles:**
- pop_art_1960s
- bauhaus
- art_deco
- cyberpunk
- minimalist
- impressionist
- noir
- futuristic
- vintage
- brutalist

**Example:**
```
Input: "Mountain landscape"
Style: "cyberpunk"
Output: "Transform to cyberpunk aesthetic with neon lights, high-tech elements, and dystopian atmosphere. Base scene: Mountain landscape"
```

---

### 14. Multi-Style Layer

Apply multiple styles sequentially for layered transformations.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `style_1` (DROPDOWN, required) - First style to apply
- `style_2` (DROPDOWN, optional) - Second style to layer
- `style_3` (DROPDOWN, optional) - Third style to layer

**Outputs:**
- `multi_styled_prompt` (STRING) - Prompt with layered styles

**Example:**
```
Input: "Urban scene"
Style 1: "noir"
Style 2: "cyberpunk"
Output: Successive application of noir then cyberpunk transformations
```

**Note:** Select "none" for style_2 or style_3 to skip those layers.

---

## Batch Nodes

### 15. Batch Variation Generator

Generate multiple prompt variations from a single base prompt. Outputs up to 10 variations.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `category` (DROPDOWN) - "all", "dry", "wet", or "custom"
- `custom_ids` (STRING, optional) - Comma-separated modifier IDs (e.g., "1,7,18")

**Outputs:**
- `var_1` through `var_10` (STRING, as list) - Individual variations

**Categories:**
- `all` - All 20 lighting modifiers (1-20)
- `dry` - Clear condition modifiers (1-16)
- `wet` - Wet condition modifiers (17-20)
- `custom` - Specific IDs from custom_ids field

**Example:**
```
Input: "Sports car on highway"
Category: "custom"
Custom IDs: "7,18,20"
Outputs: 
  var_1: With modifier 7 (golden hour)
  var_2: With modifier 18 (blue hour wet)
  var_3: With modifier 20 (night wet)
  var_4-10: Original prompt (padding)
```

**Use Cases:**
- Generate lighting variations for A/B testing
- Create day/night cycles
- Batch process multiple looks

---

### 16. Preset Collection

Apply optimized preset collections for common use cases.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `preset` (DROPDOWN) - Choose preset collection

**Outputs:**
- `var_1` through `var_8` (STRING, as list) - Variations from preset

**Available Presets:**

1. **key_moments** - Dramatic portfolio shots
   - Sunrise, Golden Hour, Sunset, Blue Hour, Wet Blue Hour, Night Wet

2. **commercial** - Professional product photography
   - Late Morning, Midday, Golden Hour, Night Clear

3. **artistic** - Creative and experimental
   - Golden Hour + multiple artistic styles

4. **full_day_cycle** - Complete 24-hour progression
   - All DRY modifiers (1-16)

5. **wet_night** - Dramatic low-light wet scenes
   - All WET modifiers (17-20)

**Example:**
```
Input: "Luxury watch"
Preset: "commercial"
Outputs: 4-6 optimized variations for product photography"
```

---

## Utility Nodes

### 17. Modifier Info

Display information about a specific modifier for reference.

**Inputs:**
- `modifier_id` (INT, 1-20) - Modifier to query

**Outputs:**
- `description` (STRING) - Full modifier description
- `category` (STRING) - DRY or WET category
- `tags` (STRING) - Comma-separated tags

**Example:**
```
Modifier ID: 7
Outputs:
  description: "golden hour, warm low-angle side-light, clear sky"
  category: "dry"
  tags: "golden-hour, warm, side-light, clear"
```

**Use Cases:**
- Look up modifier details
- Debug workflows
- Document your variations

---

### 18. Prompt Combiner

Combine multiple text inputs with custom separator.

**Inputs:**
- `text_1` (STRING, required) - First text segment
- `text_2` (STRING, optional) - Second text segment
- `text_3` (STRING, optional) - Third text segment
-text_4` (STRING, optional) - Fourth text segment
- `separator` (STRING) - Text to join with (default: ", ")

**Outputs:**
- `combined_text` (STRING) - Joined text

**Example:**
```
text_1: "Sports car"
text_2: "on highway"
text_3: "at sunset"
separator: ", "
Output: "Sports car, on highway, at sunset"
```

**Use Cases:**
- Build complex prompts from parts
- Combine outputs from multiple nodes
- Create modular workflows

---

### 19. Random Modifier

Apply a random lighting modifier with seed control for reproducibility.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `category` (DROPDOWN) - "all", "dry", or "wet"
- `seed` (INT) - Random seed for reproducible results

**Outputs:**
- `modified_prompt` (STRING) - Prompt with random modifier
- `used_modifier_id` (INT) - Which modifier was applied

**Example:**
```
Input: "City street"
Category: "wet"
Seed: 42
Outputs:
  modified_prompt: "City street, [random wet modifier applied]"
  used_modifier_id: 18 (for example)
```

**Use Cases:**
- Generate diverse variations
- Exploration and discovery
- Reproducible randomization with seed

---

### 20. Smart Variation (NLP)

Natural language prompt modification using intent keywords.

**Inputs:**
- `text` (STRING, multiline) - Your base prompt
- `intent` (STRING) - Natural language instruction

**Outputs:**
- `smart_prompt` (STRING) - Modified prompt based on intent

**How It Works:**
The node analyzes your intent for keywords and applies appropriate modifiers:
- Time-of-day keywords → Lighting modifiers
- Weather keywords → Weather modifiers
- Style keywords → Style transformations

**Example Intents:**
```
"make it golden hour" → Applies lighting modifier 7
"add cyberpunk style" → Applies cyberpunk style transform
"wet night scene" → Applies wet night modifiers
"morning sunrise lighting" → Applies sunrise modifier
```

**Example:**
```
Input: "Car on street"
Intent: "make it golden hour with dramatic lighting"
Output: "Car on street, golden hour, warm low-angle side-light, clear sky"
```

**Best Practices:**
- Be specific with keywords
- Combine multiple intents: "golden hour cyberpunk style wet road"
- Use recognized terms from modifier descriptions

---

## Workflow Examples

### Example 1: Single Variation Pipeline

```
[Base Prompt] → [Lighting Modifier #7] → [Camera Modifier #7] → [Output]
"Product shot" → "golden hour..." → "low angle shot..." → Final prompt
```

### Example 2: Batch Variation for Testing

```
[Base Prompt] → [Batch Variation Generator]
                 ├─ var_1 (Modifier 1)
                 ├─ var_2 (Modifier 7)
                 ├─ var_3 (Modifier 18)
                 └─ etc.
```

### Example 3: Multi-Dimensional Variation

```
[Base Prompt] → [Lighting #7] → [Seasonal #12] → [Mood #13] → [Style Transform "cyberpunk"] → [Output]
Creates complex, layered variations
```

### Example 4: Smart Workflow

```
[Base Prompt] → [Smart Variation "golden hour wet road cyberpunk"] → [Output]
Natural language for quick experimentation
```

### Example 5: Random Exploration

```
[Base Prompt] → [Random Modifier] ─┬─ modified_prompt → [Output]
                                    └─ used_modifier_id → [Modifier Info] → Check details
```

---

## Tips and Best Practices

### 1. Preserve Base Toggle
- **preserve_base=True**: Appends modifier (recommended for most cases)
- **preserve_base=False**: Replaces with modifier text only

### 2. Combining Modifiers
- Stack nodes from different dimensions for complex scenes
- Order matters: Lighting → Location → Weather → Mood → Camera
- Don't over-modify: 3-5 modifiers maximum for coherence

### 3. Batch Processing
- Use Batch Variation Generator for A/B testing
- Use Preset Collection for proven combinations
- Custom IDs give you precise control

### 4. Style Nodes
- maintain_composition=True: Keeps subject, changes style
- maintain_composition=False: Full transformation
- Multi-Style can create unique combinations

### 5. Seed Control
- Use Random Modifier seed for reproducible randomness
- Save seed values in your workflow notes
- Iterate seed to explore variations

### 6. Utility Nodes
- Use Modifier Info to document your choices
- Use Prompt Combiner for modular workflows
- Smart Variation is great for rapid prototyping

---

## Troubleshooting

**Q: My prompts are too long**
- Use preserve_base=False on some modifiers
- Be selective with modifier stacking
- Edit modifier outputs if needed

**Q: Variations look too similar**
- Choose modifiers from different subcategories
- Use WET vs DRY categories for contrast
- Combine with Era or Style transforms

**Q: Random Modifier gives same result**
- Change the seed value
- Verify category selection
- Check modifier range (all/dry/wet)

**Q: Smart Variation not working**
- Use specific keywords from modifier descriptions
- Check spelling of intent terms
- Try simpler, more direct intents

**Q: Batch outputs incomplete**
- Outputs are padded with original prompt
- This is normal for fewer variations
- Use custom_ids for exact count control

---

## Node Compatibility

All nodes output STRING type, making them compatible with:
- Text/Prompt nodes
- Save Text nodes
- Other custom prompt nodes
- Standard ComfyUI text processing

All nodes accept STRING input, compatible with:
- Text/Prompt input nodes
- Loaded text files
- Other custom node outputs
- Connected node chains

---

## Quick Reference Table

| Node | Inputs | Outputs | Primary Use |
|------|--------|---------|-------------|
| **Single Modifiers** (12 nodes) | text, modifier_id, preserve_base | modified_prompt | Apply single modifier from any dimension |
| **Style Transform** | text, style, maintain_composition | styled_prompt | Apply artistic styles |
| **Multi-Style** | text, style_1/2/3 | multi_styled_prompt | Layer multiple styles |
| **Batch Variation** | text, category, custom_ids | var_1 to var_10 | Generate multiple variations |
| **Preset Collection** | text, preset | var_1 to var_8 | Apply optimized sets |
| **Modifier Info** | modifier_id | description, category, tags | Look up modifier details |
| **Prompt Combiner** | text_1/2/3/4, separator | combined_text | Join text segments |
| **Random Modifier** | text, category, seed | modified_prompt, used_modifier_id | Random with seed control |
| **Smart Variation** | text, intent | smart_prompt | Natural language modification |

---

**Total Nodes: 19**

For complete modifier details, see [MODIFIER_REFERENCE.md](MODIFIER_REFERENCE.md)

For quick start guide, see [QUICKSTART.md](QUICKSTART.md)
