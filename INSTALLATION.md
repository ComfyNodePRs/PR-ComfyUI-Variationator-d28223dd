# ComfyUI Installation Guide - Prompt Orchestration Nodes

## Quick Installation

### Method 1: Manual Installation (Recommended)

1. **Locate your ComfyUI custom_nodes directory**
   ```
   ComfyUI/
   └── custom_nodes/
       └── (install here)
   ```

2. **Copy the entire `comfyui_nodes` folder**
   ```bash
   # Copy the entire folder to ComfyUI/custom_nodes/
   cp -r comfyui_nodes ComfyUI/custom_nodes/comfyui_prompt_orchestration
   ```

3. **Restart ComfyUI**
   - Restart your ComfyUI instance
   - Look for the loading message in console
   - Nodes will appear under "Prompt Orchestration" category

### Method 2: Git Clone (If using Git)

```bash
cd ComfyUI/custom_nodes
git clone <your-repo-url> comfyui_prompt_orchestration
# Or manually copy the folder
```

### Method 3: Symlink (For Development)

```bash
cd ComfyUI/custom_nodes
ln -s /path/to/comfyui_nodes comfyui_prompt_orchestration
```

---

## Directory Structure

After installation, your structure should look like:

```
ComfyUI/
└── custom_nodes/
    └── comfyui_prompt_orchestration/
        ├── __init__.py
        ├── prompt_orchestration_nodes.py
        ├── prompt_orchestrator.py
        ├── batch_processor.py
        └── README_COMFYUI.md
```

---

## Verification

### 1. Check Console Output

When ComfyUI starts, you should see:

```
================================================================================
Prompt Orchestration Nodes v1.0.0 loaded successfully!
  - 9 custom nodes available
  - 20 lighting modifiers (DRY/WET categories)
  - 10+ built-in style templates
  - Category: 'Prompt Orchestration'
================================================================================
```

### 2. Check Node Menu

In ComfyUI:
1. Right-click on canvas → "Add Node"
2. Look for "Prompt Orchestration" category
3. You should see 9 nodes:
   - Lighting Modifier (Single)
   - Batch Variation Generator
   - Style Transform
   - Smart Variation (NLP)
   - Preset Collection
   - Modifier Info
   - Prompt Combiner
   - Random Modifier
   - Multi-Style Layer

---

## Troubleshooting

### Nodes Don't Appear

**Problem**: Nodes not showing in menu

**Solutions**:
1. Check folder name: Must be in `custom_nodes/` directory
2. Check console for errors
3. Verify all files are present (especially `__init__.py`)
4. Restart ComfyUI completely (not just refresh)

### Import Errors

**Problem**: "Could not import prompt_orchestrator" error

**Solutions**:
1. Ensure `prompt_orchestrator.py` is in the same folder as `__init__.py`
2. Ensure `batch_processor.py` is in the same folder
3. Check file permissions (should be readable)

### Python Version Issues

**Problem**: Syntax errors or import failures

**Requirements**:
- Python 3.7 or higher (same as ComfyUI requirement)
- No additional packages needed (uses stdlib only)

---

## Uninstallation

To remove the nodes:

```bash
rm -rf ComfyUI/custom_nodes/comfyui_prompt_orchestration
```

Then restart ComfyUI.

---

## Updating

To update to a new version:

1. **Backup your workflows** (recommended)
2. Delete the old folder
3. Copy the new version
4. Restart ComfyUI

---

## Platform-Specific Notes

### Windows

```batch
# Copy command
xcopy /E /I comfyui_nodes "C:\path\to\ComfyUI\custom_nodes\comfyui_prompt_orchestration"
```

### macOS / Linux

```bash
# Copy command
cp -r comfyui_nodes ~/ComfyUI/custom_nodes/comfyui_prompt_orchestration
```

---

## File Checklist

Make sure these files are present after installation:

- [x] `__init__.py` - Package initialization
- [x] `prompt_orchestration_nodes.py` - Node definitions
- [x] `prompt_orchestrator.py` - Core engine
- [x] `batch_processor.py` - Batch operations
- [x] `README_COMFYUI.md` - Documentation
- [x] `INSTALLATION.md` - This file

---

## Next Steps

After successful installation:

1. **Read the README**: Check `README_COMFYUI.md` for usage guide
2. **Load Example Workflow**: Import example JSON workflows
3. **Try Basic Node**: Start with "Lighting Modifier (Single)"
4. **Explore Presets**: Use "Preset Collection" for quick results

---

## Support

If you encounter issues:

1. Check the console for error messages
2. Verify file structure matches expected layout
3. Ensure Python version compatibility
4. Check file permissions

---

## Requirements

- **ComfyUI**: Latest version recommended
- **Python**: 3.7 or higher
- **Dependencies**: None (uses Python stdlib only)
- **Platform**: Windows, macOS, Linux

---

## Success!

If you see the nodes in your ComfyUI interface under "Prompt Orchestration", you're ready to go! 🎉

Check `README_COMFYUI.md` for detailed usage instructions and examples.
