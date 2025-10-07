# endorphin-to-godot


# Endorphin to Godot Animation Pipeline

A Blender script for converting Endorphin physics-based animations to Godot Engine's humanoid skeleton format. This tool automates the bone renaming and hierarchy restructuring process, making it seamless to use Endorphin animations in your Godot projects.

## Overview

Endorphin is a powerful physics and animation software that produces realistic character animations. However, its bone naming conventions and hierarchy are incompatible with Godot's humanoid skeleton bone mapping system. This script bridges that gap by automatically converting Endorphin's bone structure to match Godot's expectations.

## Features

- Automatic bone renaming from Endorphin to Mixamo-compatible naming
- Complete hierarchy restructuring for Godot humanoid skeleton compatibility
- Root bone (Hips) creation and proper spine chain setup
- Automatic removal of helper bones that interfere with animation retargeting
- Full humanoid skeleton support including UpperChest bone mapping
- Proper shoulder, arm, leg, and spine chain parenting

## Branch Information

**Main Branch (Current)**: Full humanoid skeleton with root bone (Hips) and is recommended for most use cases

**Alternative Branch**: Version without root bone handling, similar to Mixamo animations. Use this if you prefer manual root bone control or if you're experiencing issues with the default version.

## Requirements

- Endorphin (working version available on Internet Archive)
- Autodesk FBX Converter x64 2013 (this is also available on Internet Archive too btw)
  - Download: https://aps.autodesk.com/developer/overview/fbx-converter-archives
- Blender (3.0 or later recommended)
- Godot Engine (4.0 or later recommended)

## Installation

1. Clone or download this repository
2. The main script file is `endorphin_to_godot.py`
3. No installation required and the script runs directly in Blender's scripting

## How to use:

### Step 1: Export from Endorphin

1. Open your animation project in Endorphin
2. Export the animation using FBX format

### Step 2: Convert FBX Format

1. Open Autodesk FBX Converter x64 2013
2. Load the exported FBX file from Endorphin
3. Convert the file

### Step 3: Import to Blender

1. Open Blender and create a new project or open an existing one (you know what to do with the default cube :))
2. Go to File > Import > FBX
3. Locate your converted FBX file
4. In the import settings, ensure these options are enabled:
   - **Ignore Leaf Bones**: Checked
   - **Automatic Bone Orientation**: Checked (or "Correct Bone Orientation" depending on Blender version)
5. Import the file

### Step 4: Run the Conversion Script

1. In Blender, switch to the Scripting workspace (top menu)
2. Click "New" to create a new text file or "Open" to load the script
3. Copy and paste the contents of `endorphin_to_godot.py` into the text editor
4. Select your armature in Object Mode (click on it in the 3D viewport)
5. Click the "Run Script" button (play icon) in the text editor


### Step 5: Bake Action

1. With the armature still selected, go to the Pose Mode
2. Select pose menu from the top
3. Go to Animation > Bake Action 
4. In the Bake Action dialog, ensure these settings:
   - **Overwrite Current Action**: Checked
   - **Clear Constraints**: Checked
   - **Visual Keying**: Checked (recommended)
   - **Clear Parents**: Unchecked
5. Click OK to bake the action



### Step 6: Export from Blender

1. Select the armature and its associated mesh
2. Go to File > Export > FBX
3. In the export settings:
   - **Selected Objects**: Checked (if you want to export only your character)
   - **Apply Scalings**: FBX All (recommended)
   - **Apply Transform**: Checked
4. Export the FBX file

### Step 7: Import to Godot

1. Copy or import the exported FBX file into your Godot project folder
2. Godot will automatically detect and import the file
3. In the FileSystem dock, locate your FBX file
4. Double click the FBX file to open the import settings

### Step 8: Configure Bone Map in Godot

1. In the Import panel on the right side:
2. Navigate to the "Skeleton" section
3. Click "Bone Map" and create a new BoneMap resource
4. Select "SkeletonProfileHumanoid" as the skeleton profile
5. The bones should automatically map correctly if the script ran successfully
6. Click "Reimport" at the bottom of the import panel

### Step 9: Animation Track Cleanup

After importing, you may notice two additional animation tracks targeting the root bone:

1. Open the imported scene in Godot
2. Select the AnimationPlayer node
3. Open the Animation panel at the bottom
4. You will see tracks for root position and rotation

**Two options for handling these tracks:**

**Option A - Retarget (Recommended for smoother results):**
- Retarget these tracks from the "Root" bone to the main character node
- This preserves the character's position and rotation animations
- Results in smoother overall movement

**Option B - Delete:**
- Simply delete the root position and rotation tracks
- Useful if you want to control character movement programmatically


## Bone Mapping Reference

The script converts Endorphin bone names to the following Mixamo compatible names:

### Spine Chain
- LowerSpineJoint → Spine
- MiddleSpineJoint → Spine1
- UpperSpineJoint → Spine2 (becomes UpperChest in Godot)
- LowerNeckJoint → Neck
- UpperNeckJoint → Head

### Right Arm
- RightClavicleJoint → RightShoulder
- RightShoulderJoint → RightArm
- RightElbowJoint → RightForeArm
- RightWristJoint → RightHand

### Left Arm
- LeftClavicleJoint → LeftShoulder
- LeftShoulderJoint → LeftArm
- LeftElbowJoint → LeftForeArm
- LeftWristJoint → LeftHand

### Right Leg
- RightHipJoint → RightUpLeg
- RightKneeJoint → RightLeg
- RightAnkleJoint → RightFoot
- RightToesJoint → RightToeBase

### Left Leg
- LeftHipJoint → LeftUpLeg
- LeftKneeJoint → LeftLeg
- LeftAnkleJoint → LeftFoot
- LeftToesJoint → LeftToeBase

## Troubleshooting

### Script fails with "Select your Armature in Object Mode" error
- Make sure you have selected the armature object in the 3D viewport
- Ensure you are in Object Mode (press Tab if you're in Edit Mode)

### Bones don't map correctly in Godot
- Verify that the script completed without errors in Blender's console
- Check that you performed the Bake Action step correctly
- Ensure "Ignore Leaf Bones" was enabled during FBX import to Blender

### Animation looks broken or distorted
- Confirm that "Clear Constraints" was checked during Bake Action
- Check that the FBX was converted using Autodesk FBX Converter
- Verify bone orientations were corrected during Blender import

### Character slides or moves incorrectly in Godot
- Check the root position/rotation tracks in the AnimationPlayer
- Try retargeting these tracks to the main character node
- Alternatively, delete the root tracks if they're causing issues

## Contributing

Contributions are welcome. If you encounter issues with specific Endorphin exports or have improvements to the bone mapping, please open an issue or submit a pull request.

## License

This project is provided as is for use in your game development projects. Feel free to modify and distribute as needed.

## Acknowledgments

This script was developed to solve the specific challenge of integrating Endorphin's physics based animations into Godot Engine projects. Special thanks to the Endorphin, Blender, and Godot communities for their continued support and documentation.

## Additional Resources

- Endorphin Documentation: Available through Internet Archive
- Blender Manual: https://docs.blender.org/
- Godot Documentation: https://docs.godotengine.org/
- Mixamo Character Animations: https://www.mixamo.com/ (for reference bone naming)