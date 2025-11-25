# Variationator Modifier Reference

**Complete reference for all 240 modifiers across 12 variation dimensions**

Version 2.0.0

---

## Overview

The Variationator system provides 240 pre-defined modifiers organized into 12 distinct variation dimensions. Each dimension contains 20 carefully crafted modifiers that can be applied to your prompts to create diverse, controlled variations.

**Navigation:**
- [Lighting Modifiers](#1-lighting-modifiers) - Time of day and lighting conditions
- [Seasonal Modifiers](#2-seasonal-modifiers) - Four seasons with atmospheric variations
- [Location Modifiers](#3-location-modifiers) - Urban, rural, interior, and special settings
- [Weather Modifiers](#4-weather-modifiers) - Atmospheric conditions
- [Mood Modifiers](#5-mood-modifiers) - Emotional and atmospheric tone
- [Camera Modifiers](#6-camera-modifiers) - Photography techniques
- [Color Grading Modifiers](#7-color-grading-modifiers) - Color palettes and tonal adjustments
- [Action Modifiers](#8-action-modifiers) - Dynamic states and narrative contexts
- [Era Modifiers](#9-era-modifiers) - Time periods and historical contexts
- [Detail Modifiers](#10-detail-modifiers) - Detail levels and focus control
- [Composition Modifiers](#11-composition-modifiers) - Framing and compositional techniques
- [Distance Modifiers](#12-distance-modifiers) - Subject proximity and spatial relationships

---

## 1. Lighting Modifiers

**20 modifiers with DRY/WET categorization**

### DRY Category (1-16) - Universal, Clear Conditions

| ID | Description | Tags |
|----|-------------|------|
| 1 | sunrise, car-friendly side-light, clear sky | sunrise, morning, side-light, clear |
| 2 | early morning, subtle back-light along the road axis, clear sky | early-morning, back-light, clear |
| 3 | late morning, high-sun hard light for crisp body lines, clear sky | late-morning, hard-light, crisp, clear |
| 4 | midday, crisp hard sunlight, clear sky | midday, hard-light, clear |
| 5 | early afternoon, gentle side-light, clear sky | afternoon, side-light, clear |
| 6 | late afternoon, long shadow geometry, clear sky | afternoon, shadows, clear |
| 7 | golden hour, warm low-angle side-light, clear sky | golden-hour, warm, side-light, clear |
| 8 | sunset, soft rim-lit edges, clear sky | sunset, rim-light, clear |
| 9 | twilight, residual glow, clear sky | twilight, glow, clear |
| 10 | blue hour, deep clear sky | blue-hour, clear |
| 11 | night, clear sky with clean highlights | night, clear, highlights |
| 12 | moonlit night, clear sky | night, moonlit, clear |
| 13 | early morning, three-quarter back-light, clear sky | morning, back-light, clear |
| 14 | late afternoon, subtle back-light along the road axis, clear sky | afternoon, back-light, clear |
| 15 | evening, car-friendly side-light, clear sky | evening, side-light, clear |
| 16 | dawn, clean low-haze air, clear sky | dawn, haze, clear |

### WET Category (17-20) - Low-Light, Wet Conditions

| ID | Description | Tags |
|----|-------------|------|
| 17 | predawn blue hour, wet road, subtle back-light along the road axis | predawn, blue-hour, wet, back-light |
| 18 | blue hour, wet road, car-friendly side-light | blue-hour, wet, side-light |
| 19 | twilight, wet road, residual glow, clear sky | twilight, wet, glow |
| 20 | night, wet street, clear sky (buildings visible → warm interior lights glowing) | night, wet, interior-lights |

---

## 2. Seasonal Modifiers

**20 modifiers covering all four seasons**

### Spring (1-5)

| ID | Description | Tags |
|----|-------------|------|
| 1 | early spring, fresh green foliage emerging, mild temperature, clear atmosphere | spring, early, fresh, green, clear |
| 2 | mid spring, blooming flowers, vibrant colors, crisp air | spring, blooming, flowers, vibrant |
| 3 | late spring, lush vegetation, warm days, clear skies | spring, lush, warm, clear |
| 4 | spring morning, dew-laden grass, soft diffused light | spring, morning, dew, soft-light |
| 5 | spring rain aftermath, wet surfaces, fresh clean air, glistening foliage | spring, rain, wet, fresh, glistening |

### Summer (6-10)

| ID | Description | Tags |
|----|-------------|------|
| 6 | early summer, bright sunlight, vivid colors, warm atmosphere | summer, bright, sunlight, warm, vivid |
| 7 | midsummer, intense heat haze, strong contrast, clear sky | summer, heat-haze, intense, contrast |
| 8 | late summer, golden afternoon light, dry atmosphere, rich tones | summer, golden, afternoon, dry, rich |
| 9 | summer evening, warm glow, long shadows, balmy air | summer, evening, glow, shadows, balmy |
| 10 | summer twilight, lingering warmth, soft atmospheric haze | summer, twilight, warm, haze |

### Autumn/Fall (11-15)

| ID | Description | Tags |
|----|-------------|------|
| 11 | early autumn, first color changes, crisp air, golden tones | autumn, fall, golden, crisp |
| 12 | mid autumn, peak foliage colors, amber lighting, clear atmosphere | autumn, fall, foliage, amber, clear |
| 13 | late autumn, bare branches emerging, muted colors, cool air | autumn, fall, bare, muted, cool |
| 14 | autumn sunset, warm backlighting through falling leaves | autumn, fall, sunset, backlight, leaves |
| 15 | autumn rain, wet fallen leaves, reflective surfaces, moody atmosphere | autumn, fall, rain, wet, leaves, moody |

### Winter (16-20)

| ID | Description | Tags |
|----|-------------|------|
| 16 | early winter, frost-touched surfaces, cold crisp air, pale light | winter, frost, cold, crisp, pale |
| 17 | clear winter day, bright snow reflections, sharp shadows, cold atmosphere | winter, snow, bright, sharp, cold |
| 18 | winter evening, fresh snowfall, wet streets, muted ambient light | winter, snow, evening, wet, muted |
| 19 | winter storm aftermath, ice-covered surfaces, wet reflections, dramatic clouds | winter, ice, storm, wet, dramatic |
| 20 | winter night, snow-covered ground, wet roads, cold blue tones | winter, night, snow, wet, blue |

---

## 3. Location Modifiers

**20 modifiers for environment categories**

### Urban (1-6)

| ID | Description | Tags |
|----|-------------|------|
| 1 | downtown urban setting, tall buildings, modern architecture, city atmosphere | urban, downtown, city, buildings, modern |
| 2 | industrial district, warehouse structures, utilitarian design, concrete surfaces | urban, industrial, warehouse, concrete |
| 3 | suburban residential area, tree-lined streets, houses visible, neighborhood setting | suburban, residential, neighborhood, trees |
| 4 | commercial zone, storefronts, retail architecture, urban planning | urban, commercial, retail, storefronts |
| 5 | urban parking structure, multi-level concrete, architectural lighting | urban, parking, structure, concrete, architectural |
| 6 | city waterfront, urban meets water, harbor structures, maritime atmosphere | urban, waterfront, harbor, maritime |

### Rural/Country (7-11)

| ID | Description | Tags |
|----|-------------|------|
| 7 | open countryside, rural landscape, agricultural fields, expansive views | rural, countryside, agricultural, open |
| 8 | country road setting, farmland visible, pastoral atmosphere, rustic character | rural, country, farmland, pastoral |
| 9 | rural highway, rolling hills, open terrain, natural surroundings | rural, highway, hills, natural |
| 10 | farm setting, barn structures, agricultural equipment, working landscape | rural, farm, barn, agricultural |
| 11 | vineyard landscape, cultivated rows, estate setting, agricultural elegance | rural, vineyard, cultivated, estate |

### Interior (12-15)

| ID | Description | Tags |
|----|-------------|------|
| 12 | showroom interior, polished floors, controlled lighting, display setting | interior, showroom, polished, display |
| 13 | private garage setting, enclosed space, workshop atmosphere, personal storage | interior, garage, workshop, enclosed |
| 14 | studio environment, professional lighting, clean backdrop, controlled setting | interior, studio, professional, controlled |
| 15 | museum gallery interior, exhibition space, artistic setting, cultural atmosphere | interior, museum, gallery, exhibition |

### Other Environments (16-20)

| ID | Description | Tags |
|----|-------------|------|
| 16 | coastal setting, ocean views, seaside atmosphere, maritime environment | coastal, ocean, seaside, maritime |
| 17 | desert landscape, arid terrain, sand formations, stark environment | desert, arid, sand, stark |
| 18 | forest setting, dense trees, natural canopy, woodland atmosphere | forest, trees, woodland, natural |
| 19 | mountain terrain, elevated views, alpine atmosphere, dramatic landscape | mountain, alpine, elevated, dramatic |
| 20 | bridge structure setting, architectural span, engineering showcase, transitional space | bridge, structure, architectural, engineering |

---

## 4. Weather Modifiers

**20 modifiers for atmospheric conditions**

### Clear/Fair Weather (1-4) - DRY

| ID | Description | Tags |
|----|-------------|------|
| 1 | perfectly clear conditions, unlimited visibility, crisp air | clear, visibility, crisp |
| 2 | high pressure system, stable atmosphere, pristine clarity | high-pressure, stable, clarity |
| 3 | light breeze, gentle air movement, pleasant conditions | breeze, gentle, pleasant |
| 4 | calm air, still atmosphere, peaceful weather | calm, still, peaceful |

### Cloudy/Overcast (5-8) - WET

| ID | Description | Tags |
|----|-------------|------|
| 5 | partially cloudy, scattered clouds, variable light | cloudy, scattered, variable |
| 6 | overcast sky, diffused light, soft shadows | overcast, diffused, soft |
| 7 | heavy cloud cover, muted atmosphere, even lighting | clouds, muted, even |
| 8 | dramatic cloud formations, textured sky, dynamic conditions | dramatic, textured, dynamic |

### Precipitation (9-13) - WET

| ID | Description | Tags |
|----|-------------|------|
| 9 | light drizzle, fine mist, gentle precipitation | drizzle, mist, precipitation |
| 10 | steady rain, wet surfaces, rainfall atmosphere | rain, wet, rainfall |
| 11 | heavy downpour, intense rain, dramatic weather | downpour, intense, dramatic |
| 12 | light snow, gentle flakes, winter precipitation | snow, flakes, winter |
| 13 | heavy snowfall, reduced visibility, winter storm | snowfall, storm, reduced-visibility |

### Atmospheric Effects (14-20) - MIXED

| ID | Description | Tags |
|----|-------------|------|
| 14 | morning mist, ground fog, ethereal atmosphere | mist, fog, ethereal |
| 15 | dense fog, limited visibility, mysterious ambiance | fog, limited-visibility, mysterious |
| 16 | heat shimmer, rising thermals, intense warmth | heat, shimmer, warm |
| 17 | dust haze, reduced clarity, atmospheric particles | dust, haze, particles |
| 18 | post-storm clearing, breaking clouds, dramatic light | post-storm, clearing, dramatic |
| 19 | wind-swept conditions, strong gusts, dynamic atmosphere | wind, gusts, dynamic |
| 20 | stormy conditions, dramatic clouds, threatening weather | storm, threatening, dramatic |

---

## 5. Mood Modifiers

**20 modifiers for emotional and atmospheric tone**

### Energetic/Dynamic (1-4)

| ID | Description | Tags |
|----|-------------|------|
| 1 | vibrant energy, exciting atmosphere, dynamic presence | vibrant, energetic, exciting, dynamic |
| 2 | bold and confident, striking impression, powerful mood | bold, confident, striking, powerful |
| 3 | dramatic tension, intense atmosphere, impactful scene | dramatic, tension, intense, impactful |
| 4 | action-oriented, kinetic energy, movement implied | action, kinetic, movement, dynamic |

### Calm/Serene (5-8)

| ID | Description | Tags |
|----|-------------|------|
| 5 | peaceful tranquility, calm atmosphere, serene mood | peaceful, tranquil, calm, serene |
| 6 | gentle and soft, subtle presence, quiet elegance | gentle, soft, subtle, elegant |
| 7 | meditative stillness, contemplative atmosphere, zen-like | meditative, stillness, contemplative, zen |
| 8 | harmonious balance, perfect equilibrium, restful scene | harmonious, balance, equilibrium, restful |

### Mysterious/Enigmatic (9-12)

| ID | Description | Tags |
|----|-------------|------|
| 9 | mysterious ambiance, intriguing atmosphere, enigmatic presence | mysterious, intriguing, enigmatic |
| 10 | subtle mystery, hidden depths, layered complexity | mystery, hidden, complex, layered |
| 11 | cinematic suspense, anticipatory mood, tension building | suspense, anticipatory, cinematic, tension |
| 12 | noir atmosphere, shadowy intrigue, detective mood | noir, shadowy, intrigue, detective |

### Luxurious/Premium (13-16)

| ID | Description | Tags |
|----|-------------|------|
| 13 | luxurious elegance, premium quality, sophisticated presence | luxurious, elegant, premium, sophisticated |
| 14 | exclusive refinement, high-end atmosphere, elite setting | exclusive, refined, high-end, elite |
| 15 | timeless class, enduring elegance, distinguished character | timeless, classic, enduring, distinguished |
| 16 | aspirational quality, desire-inducing, premium appeal | aspirational, desire, appeal, premium |

### Epic/Heroic (17-20)

| ID | Description | Tags |
|----|-------------|------|
| 17 | epic grandeur, heroic scale, legendary presence | epic, grandeur, heroic, legendary |
| 18 | cinematic majesty, awe-inspiring, spectacular scene | cinematic, majestic, awe-inspiring, spectacular |
| 19 | triumphant mood, victorious atmosphere, celebratory tone | triumphant, victorious, celebratory |
| 20 | inspirational quality, aspirational mood, uplifting scene | inspirational, aspirational, uplifting |

---

## 6. Camera Modifiers

**20 modifiers for photography techniques**

### Lens/Focal Length (1-5)

| ID | Description | Tags |
|----|-------------|------|
| 1 | wide angle perspective, expansive view, environmental context | wide-angle, expansive, environmental |
| 2 | ultra-wide dramatic perspective, distorted edges, immersive view | ultra-wide, dramatic, immersive, distorted |
| 3 | standard focal length, natural perspective, balanced view | standard, natural, balanced |
| 4 | portrait focal length, flattering compression, subject isolation | portrait, compression, isolation |
| 5 | telephoto compression, compressed perspective, distant vantage | telephoto, compressed, distant |

### Shooting Angles (6-10)

| ID | Description | Tags |
|----|-------------|------|
| 6 | eye-level perspective, natural viewpoint, direct engagement | eye-level, natural, direct |
| 7 | low angle shot, dramatic upward perspective, heroic view | low-angle, upward, heroic, dramatic |
| 8 | high angle shot, overhead perspective, contextual view | high-angle, overhead, contextual |
| 9 | bird's eye view, directly overhead, plan view | birds-eye, overhead, aerial |
| 10 | Dutch angle, tilted horizon, dynamic tension | dutch-angle, tilted, dynamic |

### Shot Types (11-15)

| ID | Description | Tags |
|----|-------------|------|
| 11 | extreme close-up, macro detail, intimate perspective | close-up, macro, detail, intimate |
| 12 | close-up framing, detailed view, focused attention | close-up, detailed, focused |
| 13 | medium shot, balanced composition, narrative framing | medium-shot, balanced, narrative |
| 14 | full shot, complete view, environmental context | full-shot, complete, environmental |
| 15 | establishing shot, wide context, scene-setting perspective | establishing, wide, scene-setting |

### Camera Movement/Style (16-20)

| ID | Description | Tags |
|----|-------------|------|
| 16 | static composition, locked-off camera, stable framing | static, stable, locked |
| 17 | tracking shot implied, dynamic movement, following motion | tracking, movement, dynamic |
| 18 | shallow depth of field, bokeh background, subject isolation | shallow-dof, bokeh, isolation |
| 19 | deep focus, everything sharp, maximum detail throughout | deep-focus, sharp, detail |
| 20 | tilt-shift perspective, miniature effect, selective focus plane | tilt-shift, miniature, selective |

---

## 7. Color Grading Modifiers

**20 modifiers for color palettes and tonal adjustments**

### Warm Tones (1-4)

| ID | Description | Tags |
|----|-------------|------|
| 1 | warm golden tones, amber highlights, sunset palette | warm, golden, amber, sunset |
| 2 | rich orange glow, copper accents, autumn warmth | orange, copper, warm, autumn |
| 3 | subtle warmth, honey tones, gentle golden cast | subtle, honey, golden, gentle |
| 4 | intense heat palette, vibrant warm colors, fiery tones | intense, heat, vibrant, fiery |

### Cool Tones (5-8)

| ID | Description | Tags |
|----|-------------|------|
| 5 | cool blue tones, cyan shadows, winter palette | cool, blue, cyan, winter |
| 6 | teal and turquoise, aquatic colors, oceanic mood | teal, turquoise, aquatic, oceanic |
| 7 | steel blue grading, metallic cool, modern palette | steel, blue, metallic, modern |
| 8 | deep cool shadows, indigo depths, night palette | deep, cool, indigo, night |

### Desaturated/Muted (9-12)

| ID | Description | Tags |
|----|-------------|------|
| 9 | desaturated palette, muted colors, subtle tones | desaturated, muted, subtle |
| 10 | near monochrome, minimal color, almost black and white | monochrome, minimal, black-white |
| 11 | bleach bypass look, reduced saturation, contrasty muted | bleach-bypass, reduced-saturation, contrast |
| 12 | faded vintage colors, washed tones, nostalgic palette | faded, vintage, washed, nostalgic |

### Vibrant/Saturated (13-16)

| ID | Description | Tags |
|----|-------------|------|
| 13 | highly saturated, vibrant colors, intense palette | saturated, vibrant, intense |
| 14 | neon-infused, electric colors, punchy saturation | neon, electric, punchy |
| 15 | technicolor richness, maximum color, bold palette | technicolor, rich, maximum, bold |
| 16 | HDR toning, enhanced colors, vivid detail | hdr, enhanced, vivid |

### Cinematic Grades (17-20)

| ID | Description | Tags |
|----|-------------|------|
| 17 | teal and orange, cinematic standard, Hollywood grade | teal-orange, cinematic, hollywood |
| 18 | film noir contrast, dramatic blacks, high contrast grade | noir, contrast, dramatic, blacks |
| 19 | sepia toning, classic warmth, vintage film look | sepia, classic, vintage, film |
| 20 | cross-processed look, shifted colors, analog aesthetic | cross-processed, shifted, analog |

---

## 8. Action Modifiers

**20 modifiers for dynamic states and narrative contexts**

### Motion States (1-5)

| ID | Description | Tags |
|----|-------------|------|
| 1 | in motion, dynamic movement, kinetic energy captured | motion, dynamic, kinetic, movement |
| 2 | arriving/entering, transitional moment, coming into frame | arriving, entering, transitional |
| 3 | departing/exiting, leaving scene, motion away | departing, exiting, leaving |
| 4 | stationary display, static presentation, parked positioning | stationary, static, parked, display |
| 5 | suspended motion, frozen moment, peak action captured | suspended, frozen, peak-action |

### Active Scenarios (6-10)

| ID | Description | Tags |
|----|-------------|------|
| 6 | being driven, in use, active operation | driven, in-use, active, operation |
| 7 | racing/competing, high speed action, competitive scene | racing, competing, high-speed, competitive |
| 8 | cruising leisurely, relaxed motion, casual movement | cruising, leisurely, relaxed, casual |
| 9 | performance driving, skilled operation, dynamic maneuvers | performance, skilled, maneuvers |
| 10 | emerging/revealing, dramatic entrance, unveiling moment | emerging, revealing, dramatic, unveiling |

### Environmental Interaction (11-15)

| ID | Description | Tags |
|----|-------------|------|
| 11 | navigating terrain, environmental challenge, landscape interaction | navigating, terrain, challenge, interaction |
| 12 | weathering conditions, environmental exposure, elements interaction | weathering, exposure, elements |
| 13 | reflecting surroundings, mirror effects, environmental reflection | reflecting, mirror, reflection |
| 14 | dominating scene, commanding presence, focal dominance | dominating, commanding, dominance |
| 15 | integrated naturally, harmonious placement, scene cohesion | integrated, harmonious, cohesion |

### Presentation Contexts (16-20)

| ID | Description | Tags |
|----|-------------|------|
| 16 | being photographed, photo shoot context, camera awareness | photographed, photo-shoot, camera-aware |
| 17 | on display, exhibition context, showcase presentation | display, exhibition, showcase |
| 18 | being admired, viewer presence implied, appreciation scene | admired, viewer-presence, appreciation |
| 19 | professional shoot, commercial context, styled presentation | professional, commercial, styled |
| 20 | documentary capture, candid moment, authentic scene | documentary, candid, authentic |

---

## 9. Era Modifiers

**20 modifiers for time periods and historical contexts**

### Historical Periods (1-6)

| ID | Description | Tags |
|----|-------------|------|
| 1 | 1920s Art Deco era, jazz age aesthetic, roaring twenties style | 1920s, art-deco, jazz-age, twenties |
| 2 | 1950s post-war, mid-century modern, classic era | 1950s, post-war, mid-century, classic |
| 3 | 1960s mod era, space age design, revolutionary period | 1960s, mod, space-age, revolutionary |
| 4 | 1970s aesthetic, disco era, vintage charm | 1970s, disco, vintage |
| 5 | 1980s style, neon decade, retro-futuristic look | 1980s, neon, retro-futuristic |
| 6 | 1990s aesthetic, late 20th century, pre-digital era | 1990s, late-century, pre-digital |

### Modern Periods (7-11)

| ID | Description | Tags |
|----|-------------|------|
| 7 | early 2000s, Y2K aesthetic, millennium style | 2000s, y2k, millennium |
| 8 | 2010s contemporary, modern classic, recent past | 2010s, contemporary, modern |
| 9 | current/present day, contemporary cutting edge, now | current, present, contemporary, now |
| 10 | near future, next-gen design, tomorrow's aesthetic | near-future, next-gen, tomorrow |
| 11 | timeless design, era-transcendent, eternal style | timeless, transcendent, eternal |

### Futuristic Visions (12-16)

| ID | Description | Tags |
|----|-------------|------|
| 12 | near future, 2030s vision, next decade aesthetic | 2030s, near-future, next-decade |
| 13 | mid-future, 2050s concept, advanced technology | 2050s, mid-future, advanced |
| 14 | far future, 2100s vision, distant tomorrow | 2100s, far-future, distant |
| 15 | cyberpunk future, dystopian high-tech, dark tomorrow | cyberpunk, dystopian, high-tech |
| 16 | utopian future, idealized tomorrow, optimistic vision | utopian, idealized, optimistic |

### Fantasy/Alternate (17-20)

| ID | Description | Tags |
|----|-------------|------|
| 17 | steampunk alternate, Victorian machinery, brass and steam | steampunk, victorian, brass, steam |
| 18 | dieselpunk aesthetic, 1940s alternate, retro-future | dieselpunk, 1940s, retro-future |
| 19 | retrofuturism, 1950s vision of future, atomic age dreams | retrofuturism, atomic-age, retro |
| 20 | anachronistic fusion, time-blended, temporal collision | anachronistic, fusion, time-blended |

---

## 10. Detail Modifiers

**20 modifiers for controlling detail level and emphasis**

### Detail Level (1-5)

| ID | Description | Tags |
|----|-------------|------|
| 1 | ultra-detailed, maximum resolution, every nuance visible | ultra-detailed, maximum, nuance |
| 2 | high detail, crisp clarity, sharp precision | high-detail, crisp, sharp, precision |
| 3 | balanced detail, appropriate clarity, natural level | balanced, appropriate, natural |
| 4 | soft detail, gentle rendering, subtle definition | soft, gentle, subtle |
| 5 | minimal detail, essential only, simplified rendering | minimal, essential, simplified |

### Focus Distribution (6-10)

| ID | Description | Tags |
|----|-------------|------|
| 6 | single point focus, one clear subject, everything else secondary | single-focus, clear-subject, secondary |
| 7 | dual focus, two subjects sharp, hierarchical attention | dual-focus, two-subjects, hierarchical |
| 8 | foreground emphasis, front of frame primary, depth implied | foreground, emphasis, depth |
| 9 | background context, environmental detail, setting emphasized | background, context, environmental |
| 10 | uniform focus, all elements equal, democratic attention | uniform, equal, democratic |

### Emphasis Techniques (11-15)

| ID | Description | Tags |
|----|-------------|------|
| 11 | subject isolation, maximum separation, clear hero object | isolation, separation, hero-object |
| 12 | contextual integration, subject and environment balanced | integration, balanced, contextual |
| 13 | environmental storytelling, setting tells story, subject in context | storytelling, setting, narrative |
| 14 | dramatic highlighting, spotlight effect, theatrical emphasis | dramatic, spotlight, theatrical |
| 15 | subtle presence, understated emphasis, quiet confidence | subtle, understated, quiet |

### Rendering Style (16-20)

| ID | Description | Tags |
|----|-------------|------|
| 16 | photo-realistic detail, maximum realism, true-to-life | photorealistic, realism, true-to-life |
| 17 | painterly rendering, artistic interpretation, hand-crafted feel | painterly, artistic, hand-crafted |
| 18 | technical illustration, blueprint precision, analytical detail | technical, blueprint, analytical |
| 19 | impressionistic suggestion, atmospheric essence, mood over detail | impressionistic, atmospheric, essence |
| 20 | hyperreal enhancement, beyond reality, idealized perfection | hyperreal, enhanced, idealized |

---

## 11. Composition Modifiers

**20 modifiers for framing and compositional techniques**

### Classical Rules (1-5)

| ID | Description | Tags |
|----|-------------|------|
| 1 | rule of thirds, balanced placement, classic composition | rule-of-thirds, balanced, classic |
| 2 | golden ratio, Fibonacci spiral, mathematical beauty | golden-ratio, fibonacci, mathematical |
| 3 | symmetrical composition, mirror balance, formal structure | symmetrical, mirror, formal |
| 4 | centered composition, bull's eye framing, direct focus | centered, bulls-eye, direct |
| 5 | frame within frame, layered composition, depth structure | frame-within-frame, layered, depth |

### Dynamic Compositions (6-10)

| ID | Description | Tags |
|----|-------------|------|
| 6 | diagonal lines, dynamic energy, movement implied | diagonal, dynamic, movement |
| 7 | leading lines, eye guidance, directional flow | leading-lines, guidance, flow |
| 8 | vanishing point, perspective depth, convergence | vanishing-point, perspective, convergence |
| 9 | S-curve composition, flowing grace, elegant path | s-curve, flowing, elegant |
| 10 | triangle composition, stable base, pyramidal structure | triangle, stable, pyramidal |

### Negative Space (11-15)

| ID | Description | Tags |
|----|-------------|------|
| 11 | minimalist negative space, breathing room, isolated subject | negative-space, minimalist, isolated |
| 12 | dramatic sky space, overhead emptiness, floating subject | sky-space, overhead, floating |
| 13 | foreground negative space, leading room, directional void | foreground-space, leading-room, directional |
| 14 | surrounding emptiness, 360 space, complete isolation | surrounding, emptiness, isolation |
| 15 | balanced negative/positive, yin-yang space, equilibrium | balanced, yin-yang, equilibrium |

### Advanced Techniques (16-20)

| ID | Description | Tags |
|----|-------------|------|
| 16 | layered depth, multiple planes, spatial complexity | layered, depth, planes, complexity |
| 17 | pattern disruption, break in rhythm, visual surprise | pattern, disruption, surprise |
| 18 | juxtaposition, contrasting elements, tension creation | juxtaposition, contrast, tension |
| 19 | repeating elements, rhythmic pattern, visual echo | repeating, rhythmic, echo |
| 20 | breaking the rules, intentional violation, artistic rebellion | breaking-rules, intentional, rebellion |

---

## 12. Distance Modifiers

**20 modifiers for subject proximity and spatial relationships**

### Proximity Ranges (1-5) - Extreme Close to Personal

| ID | Description | Tags |
|----|-------------|------|
| 1 | extreme macro proximity, millimeters away, texture detail dominant, abstract patterns visible | macro, extreme-close, texture, detail, abstract |
| 2 | intimate close distance, centimeters away, personal space, detail emphasis, direct engagement | intimate, close, personal-space, detail, direct |
| 3 | personal distance, within arm's reach, direct interaction range, immediate connection | personal, arm-reach, interaction, immediate |
| 4 | social distance, conversational range, subject with immediate context visible | social, conversational, immediate-context |
| 5 | casual proximity, comfortable viewing distance, subject with near environment shown | casual, comfortable, near-environment, viewing |

### Mid-Range Distances (6-10) - Subject Contextual

| ID | Description | Tags |
|----|-------------|------|
| 6 | portrait distance, classic framing, subject dominant, minimal background, focused presence | portrait, classic, subject-dominant, focused |
| 7 | environmental portrait distance, subject with meaningful surroundings, contextual storytelling | environmental, portrait, surroundings, storytelling |
| 8 | contextual medium distance, balanced composition, subject and environment equal weight | contextual, medium, balanced, equal-weight |
| 9 | scene participant distance, subject as part of larger scene, integrated composition | scene-participant, integrated, larger-scene |
| 10 | wide contextual distance, subject in full environmental context, spatial relationships clear | wide, contextual, environmental, spatial |

### Long Distances (11-15) - Environmental Emphasis

| ID | Description | Tags |
|----|-------------|------|
| 11 | distant subject perspective, subject small but identifiable, environment dominates composition | distant, small-subject, environment-dominant |
| 12 | environmental scale distance, vast space emphasized, subject shows scale relationship | environmental-scale, vast, scale-relationship |
| 13 | landscape integration distance, subject integrated into landscape, harmonious placement | landscape, integration, harmonious, placement |
| 14 | atmospheric distance perspective, distance creates depth, layered composition, aerial perspective | atmospheric, depth, layered, aerial-perspective |
| 15 | remote perspective, extreme distance, subject tiny, grand scope, epic scale | remote, extreme-distance, tiny-subject, grand-scope, epic |

### Vertical Position Variations (16-20) - Height/Elevation Based

| ID | Description | Tags |
|----|-------------|------|
| 16 | ground level proximity, camera at ground height, low intimate perspective, immersive viewpoint | ground-level, low, intimate, immersive |
| 17 | waist-height engagement, mid-level perspective, natural interaction height, human-scale viewpoint | waist-height, mid-level, natural, human-scale |
| 18 | elevated overview position, raised perspective, looking down, contextual spatial view | elevated, overview, raised, looking-down |
| 19 | high aerial perspective, significantly elevated viewpoint, bird's eye context, geographic layout | aerial, high, birds-eye, geographic |
| 20 | extreme altitude perspective, drone height, vast geographic scope, subject in landscape context | extreme-altitude, drone, vast-scope, geographic-context |

---

## Quick Reference Summary

| Dimension | Modifiers | Key Features |
|-----------|-----------|--------------|
| **Lighting** | 20 | DRY (1-16) clear conditions, WET (17-20) low-light wet |
| **Seasonal** | 20 | Spring (1-5), Summer (6-10), Autumn (11-15), Winter (16-20) |
| **Location** | 20 | Urban (1-6), Rural (7-11), Interior (12-15), Special (16-20) |
| **Weather** | 20 | Clear (1-4), Cloudy (5-8), Precipitation (9-13), Atmospheric (14-20) |
| **Mood** | 20 | Energetic (1-4), Calm (5-8), Mysterious (9-12), Luxurious (13-16), Epic (17-20) |
| **Camera** | 20 | Lens (1-5), Angles (6-10), Shots (11-15), Style (16-20) |
| **Color Grading** | 20 | Warm (1-4), Cool (5-8), Desaturated (9-12), Vibrant (13-16), Cinematic (17-20) |
| **Action** | 20 | Motion (1-5), Scenarios (6-10), Environmental (11-15), Presentation (16-20) |
| **Era** | 20 | Historical (1-6), Modern (7-11), Futuristic (12-16), Fantasy/Alternate (17-20) |
| **Detail** | 20 | Detail Level (1-5), Focus (6-10), Emphasis (11-15), Rendering (16-20) |
| **Composition** | 20 | Classical (1-5), Dynamic (6-10), Negative Space (11-15), Advanced (16-20) |

---

## Usage Notes

1. **Modifier IDs** are unique within each dimension (1-20)
2. **Tags** help filter and search for modifiers with similar characteristics
3. **DRY/WET categorization** applies to Lighting, Seasonal, and Weather dimensions
4. All modifiers are designed to append to your base prompt unless specified otherwise
5. Modifiers can be combined across dimensions for complex variations

---

**Total Modifiers: 220** (11 dimensions × 20 modifiers each)

For detailed node usage and workflows, see [NODE_REFERENCE.md](NODE_REFERENCE.md)
