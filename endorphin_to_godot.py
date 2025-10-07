import bpy

ARM = bpy.context.object
assert ARM and ARM.type == "ARMATURE", "Select your Armature in Object Mode"
A = ARM.data

# --- Rename map: Endorphin -> Godot Humanoid friendly ---
MAP = {
    # Spine/neck/head
    "LowerSpineJoint":   "spine",
    "MiddleSpineJoint":  "chest",
    "UpperSpineJoint":   "upper_chest",
    "LowerNeckJoint":    "neck",
    "UpperNeckJoint":    "head",
    "UpperNeckEndJoint": "head_end",
    
    # Right arm
    "RightClavicleJoint":      "right_shoulder",
    "RightShoulderJoint":      "right_upper_arm",
    "RightElbowJoint":         "right_lower_arm",
    "RightWristJoint":         "right_hand",
    "RightFingersJoint":       "right_hand_fingers",
    "RightFingersEndJoint":    "right_hand_fingers_end",
    
    # Left arm
    "LeftClavicleJoint":       "left_shoulder",
    "LeftShoulderJoint":       "left_upper_arm",
    "LeftElbowJoint":          "left_lower_arm",
    "LeftWristJoint":          "left_hand",
    "LeftFingersJoint":        "left_hand_fingers",
    "LeftFingersEndJoint":     "left_hand_fingers_end",
    
    # Right leg - Using CamelCase for Godot compatibility
    "RightHipJoint":     "RightUpperLeg",
    "RightKneeJoint":    "RightLowerLeg",
    "RightAnkleJoint":   "RightFoot",
    "RightToesJoint":    "RightToes",
    "RightToesEndJoint": "RightToesEnd",
    
    # Left leg - Using CamelCase for Godot compatibility
    "LeftHipJoint":      "LeftUpperLeg",
    "LeftKneeJoint":     "LeftLowerLeg",
    "LeftAnkleJoint":    "LeftFoot",
    "LeftToesJoint":     "LeftToes",
    "LeftToesEndJoint":  "LeftToesEnd",
}

HELPER_PREFIXES = ("RightForearmTwistJoint", "LeftForearmTwistJoint",
                   "RightMidFootJoint", "LeftMidFootJoint")

# Step 1: Rename all bones first
print("Step 1: Renaming bones...")
for b in A.bones:
    if b.name in MAP:
        old_name = b.name
        b.name = MAP[b.name]
        print(f"  Renamed: {old_name} -> {b.name}")

# Step 2: Delete helper bones
print("\nStep 2: Removing helper bones...")
to_delete = []
for b in A.bones:
    if any(b.name.startswith(p) for p in HELPER_PREFIXES):
        to_delete.append(b.name)
        print(f"  Marking for deletion: {b.name}")
    # Only delete specific end joints we don't need
    if b.name in ["head_end", "RightToesEnd", "LeftToesEnd", 
                  "right_hand_fingers_end", "left_hand_fingers_end"]:
        to_delete.append(b.name)
        print(f"  Marking end joint for deletion: {b.name}")

bpy.ops.object.mode_set(mode='EDIT')
for n in set(to_delete):
    if n in A.edit_bones:
        A.edit_bones.remove(A.edit_bones[n])
bpy.ops.object.mode_set(mode='OBJECT')

# Step 3: Create hips bone and properly parent everything
print("\nStep 3: Creating hips and fixing hierarchy...")
bpy.ops.object.mode_set(mode='EDIT')
eb = A.edit_bones

# Check if hips exists, if not create it
if "hips" not in eb:
    print("  Creating hips bone...")
    spine = eb.get("spine")
    
    if spine:
        # Create hips bone
        hips = eb.new("hips")
        
        # Position hips slightly below spine
        hips.head = spine.head.copy()
        hips.head.z -= 0.05  # Slightly lower than spine
        hips.tail = spine.head.copy()
        hips.tail.z += 0.05
        
        # Store original spine parent
        old_spine_parent = spine.parent
        
        # Make spine a child of hips
        spine.parent = hips
        
        # Set hips parent to whatever spine's parent was
        if old_spine_parent:
            hips.parent = old_spine_parent
    else:
        print("  WARNING: No spine bone found!")
else:
    hips = eb.get("hips")
    print("  Hips already exists")

# Step 4: Fix leg hierarchy - CRITICAL for Godot detection!
if hips:
    print("\n  Fixing leg hierarchy...")
    
    # Right leg chain
    right_upper = eb.get("RightUpperLeg")
    if right_upper:
        print(f"    Setting RightUpperLeg parent to hips")
        right_upper.parent = hips
        
        # Optionally adjust position to be anatomically correct
        right_upper.head.x = abs(right_upper.head.x)  # Ensure it's on the right side
    
    # Left leg chain  
    left_upper = eb.get("LeftUpperLeg")
    if left_upper:
        print(f"    Setting LeftUpperLeg parent to hips")
        left_upper.parent = hips
        
        # Optionally adjust position to be anatomically correct
        left_upper.head.x = -abs(left_upper.head.x)  # Ensure it's on the left side
    
    # Step 5: Ensure proper bone chain connections
    print("\n  Verifying bone chains...")
    
    # Right leg chain verification
    right_lower = eb.get("RightLowerLeg")
    right_foot = eb.get("RightFoot")
    right_toes = eb.get("RightToes")
    
    if right_upper and right_lower:
        right_lower.parent = right_upper
        right_lower.use_connect = True  # Connect to parent for clean chain
        print("    Connected RightLowerLeg to RightUpperLeg")
    
    if right_lower and right_foot:
        right_foot.parent = right_lower
        right_foot.use_connect = True
        print("    Connected RightFoot to RightLowerLeg")
    
    if right_foot and right_toes:
        right_toes.parent = right_foot
        right_toes.use_connect = False  # Toes usually don't connect directly
        print("    Parented RightToes to RightFoot")
    
    # Left leg chain verification
    left_lower = eb.get("LeftLowerLeg")
    left_foot = eb.get("LeftFoot")
    left_toes = eb.get("LeftToes")
    
    if left_upper and left_lower:
        left_lower.parent = left_upper
        left_lower.use_connect = True
        print("    Connected LeftLowerLeg to LeftUpperLeg")
    
    if left_lower and left_foot:
        left_foot.parent = left_lower
        left_foot.use_connect = True
        print("    Connected LeftFoot to LeftLowerLeg")
    
    if left_foot and left_toes:
        left_toes.parent = left_foot
        left_toes.use_connect = False
        print("    Parented LeftToes to LeftFoot")

    # Step 6: Fix shoulder hierarchy for arms (optional but good practice)
    print("\n  Fixing arm hierarchy...")
    
    chest = eb.get("chest") or eb.get("upper_chest") or spine
    
    # Right arm
    right_shoulder = eb.get("right_shoulder")
    right_upper_arm = eb.get("right_upper_arm")
    
    if right_shoulder and chest:
        right_shoulder.parent = chest
        print("    Connected right_shoulder to chest")
    
    if right_upper_arm and right_shoulder:
        right_upper_arm.parent = right_shoulder
    elif right_upper_arm and chest:
        right_upper_arm.parent = chest
    
    # Left arm
    left_shoulder = eb.get("left_shoulder")
    left_upper_arm = eb.get("left_upper_arm")
    
    if left_shoulder and chest:
        left_shoulder.parent = chest
        print("    Connected left_shoulder to chest")
    
    if left_upper_arm and left_shoulder:
        left_upper_arm.parent = left_shoulder
    elif left_upper_arm and chest:
        left_upper_arm.parent = chest

bpy.ops.object.mode_set(mode='OBJECT')

print("CONVERSION COMPLETE!")
