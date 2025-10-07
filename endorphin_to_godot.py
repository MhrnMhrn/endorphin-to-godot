
import bpy

ARM = bpy.context.object
assert ARM and ARM.type == "ARMATURE", "Select your Armature in Object Mode"
A = ARM.data


MAP = {
    #Spine chain,also keeping lowercase for spine/chest as Godot accepts these i guess?
    "LowerSpineJoint":   "Spine",        #Will be child of Hips
    "MiddleSpineJoint":  "Spine1",       #Will be child of Spine
    "UpperSpineJoint":   "Spine2",       #Will be child of Spine1 (this becomes UpperChest in Godot)
    "LowerNeckJoint":    "Neck",         #Will be child of Spine2
    "UpperNeckJoint":    "Head",         #Will be child of Neck
    "UpperNeckEndJoint": "HeadTop_End",  #Optional end bone
    
    #Right arm
    "RightClavicleJoint":      "RightShoulder",
    "RightShoulderJoint":      "RightArm",
    "RightElbowJoint":         "RightForeArm",
    "RightWristJoint":         "RightHand",
    "RightFingersJoint":       "RightHandMiddle1",
    "RightFingersEndJoint":    "RightHandMiddle4",
    
    #Left arm
    "LeftClavicleJoint":       "LeftShoulder",
    "LeftShoulderJoint":       "LeftArm",
    "LeftElbowJoint":          "LeftForeArm",
    "LeftWristJoint":          "LeftHand",
    "LeftFingersJoint":        "LeftHandMiddle1",
    "LeftFingersEndJoint":     "LeftHandMiddle4",
    
    #Right leg
    "RightHipJoint":     "RightUpLeg",
    "RightKneeJoint":    "RightLeg",
    "RightAnkleJoint":   "RightFoot",
    "RightToesJoint":    "RightToeBase",
    "RightToesEndJoint": "RightToe_End",
    
    #Left leg
    "LeftHipJoint":      "LeftUpLeg",
    "LeftKneeJoint":     "LeftLeg",
    "LeftAnkleJoint":    "LeftFoot",
    "LeftToesJoint":     "LeftToeBase",
    "LeftToesEndJoint":  "LeftToe_End",
}

HELPER_PREFIXES = ("RightForearmTwistJoint", "LeftForearmTwistJoint",
                   "RightMidFootJoint", "LeftMidFootJoint")

#Rename all bones first
print("Renaming bones to Mixamo kind of naming...")
for b in A.bones:
    if b.name in MAP:
        old_name = b.name
        b.name = MAP[b.name]
        print(f"  Renamed: {old_name} -> {b.name}")

#Delete helper bones
print("\n Removing helper bones...")
to_delete = []
for b in A.bones:
    if any(b.name.startswith(p) for p in HELPER_PREFIXES):
        to_delete.append(b.name)
        print(f"  Marking for deletion: {b.name}")

bpy.ops.object.mode_set(mode='EDIT')
for n in set(to_delete):
    if n in A.edit_bones:
        A.edit_bones.remove(A.edit_bones[n])
bpy.ops.object.mode_set(mode='OBJECT')

print("\n Creating Hips and fixing hierarchy...")
bpy.ops.object.mode_set(mode='EDIT')
eb = A.edit_bones

#Create or find Hips
if "Hips" not in eb:
    print("  Creating Hips bone...")
    spine = eb.get("Spine")
    
    if spine:
        #Create Hips bone
        hips = eb.new("Hips")
        
        #Position hips at spine base
        hips.head = spine.head.copy()
        hips.head.z -= 0.05
        hips.tail = spine.head.copy()
        hips.tail.z += 0.05
        
        #Store original spine parent
        old_spine_parent = spine.parent
        
        #Make spine a child of hips
        spine.parent = hips
        
        #Set hips parent to root
        hips.parent = old_spine_parent
    else:
        print("  ERROR: No Spine bone found")
else:
    hips = eb.get("Hips")
    print("  Hips already exists")


if hips:
    
    spine = eb.get("Spine")
    spine1 = eb.get("Spine1")
    spine2 = eb.get("Spine2")  #UpperChest in Godot
    neck = eb.get("Neck")
    head = eb.get("Head")
    
    #spine chain
    if spine:
        spine.parent = hips
        print("    Spine -> Hips")
    
    if spine1 and spine:
        spine1.parent = spine
        spine1.use_connect = True
        print("    Spine1 -> Spine")
    
    if spine2 and spine1:
        spine2.parent = spine1
        spine2.use_connect = True
        print("    Spine2 -> Spine1 (this is UpperChest)")
    
    
    if neck and spine2:
        neck.parent = spine2
        neck.use_connect = False  
        print("    Neck -> Spine2")
    elif neck and spine1:
       
        neck.parent = spine1
        print("    Neck -> Spine1 (fallback)")
    
    if head and neck:
        head.parent = neck
        head.use_connect = True
        print("    Head -> Neck")
    
    
    print("\n  Fixing shoulder hierarchy (CRITICAL for UpperChest)...")
    
    # Right shoulder chain
    right_shoulder = eb.get("RightShoulder")
    right_arm = eb.get("RightArm")
    right_forearm = eb.get("RightForeArm")
    right_hand = eb.get("RightHand")
    
    if right_shoulder and spine2:
        right_shoulder.parent = spine2  
        right_shoulder.use_connect = False
        print("    RightShoulder -> Spine2 (UpperChest)")
    elif right_shoulder and spine1:
        right_shoulder.parent = spine1  
        print("    RightShoulder -> Spine1 (fallback)")
    
    if right_arm and right_shoulder:
        right_arm.parent = right_shoulder
        right_arm.use_connect = False 
        print("    RightArm -> RightShoulder")
    
    if right_forearm and right_arm:
        right_forearm.parent = right_arm
        right_forearm.use_connect = True
        print("    RightForeArm -> RightArm")
    
    if right_hand and right_forearm:
        right_hand.parent = right_forearm
        right_hand.use_connect = True
        print("    RightHand -> RightForeArm")
    
    # Left shoulder chain
    left_shoulder = eb.get("LeftShoulder")
    left_arm = eb.get("LeftArm")
    left_forearm = eb.get("LeftForeArm")
    left_hand = eb.get("LeftHand")
    
    if left_shoulder and spine2:
        left_shoulder.parent = spine2  
        left_shoulder.use_connect = False
        print("    LeftShoulder -> Spine2 (UpperChest)")
    elif left_shoulder and spine1:
        left_shoulder.parent = spine1  # Fallback
        print("    LeftShoulder -> Spine1 (fallback)")
    
    if left_arm and left_shoulder:
        left_arm.parent = left_shoulder
        left_arm.use_connect = False
        print("    LeftArm -> LeftShoulder")
    
    if left_forearm and left_arm:
        left_forearm.parent = left_arm
        left_forearm.use_connect = True
        print("    LeftForeArm -> LeftArm")
    
    if left_hand and left_forearm:
        left_hand.parent = left_forearm
        left_hand.use_connect = True
        print("    LeftHand -> LeftForeArm")
    
    #Fix leg hierarchy
    print("\n  Fixing leg hierarchy...")
    
    # Right leg chain
    right_upleg = eb.get("RightUpLeg")
    right_leg = eb.get("RightLeg")
    right_foot = eb.get("RightFoot")
    right_toebase = eb.get("RightToeBase")
    
    if right_upleg and hips:
        right_upleg.parent = hips
        right_upleg.use_connect = False
        print("    RightUpLeg -> Hips")
    
    if right_leg and right_upleg:
        right_leg.parent = right_upleg
        right_leg.use_connect = True
        print("    RightLeg -> RightUpLeg")
    
    if right_foot and right_leg:
        right_foot.parent = right_leg
        right_foot.use_connect = True
        print("    RightFoot -> RightLeg")
    
    if right_toebase and right_foot:
        right_toebase.parent = right_foot
        right_toebase.use_connect = False
        print("    RightToeBase -> RightFoot")
    
    # Left leg chain
    left_upleg = eb.get("LeftUpLeg")
    left_leg = eb.get("LeftLeg")
    left_foot = eb.get("LeftFoot")
    left_toebase = eb.get("LeftToeBase")
    
    if left_upleg and hips:
        left_upleg.parent = hips
        left_upleg.use_connect = False
        print("    LeftUpLeg -> Hips")
    
    if left_leg and left_upleg:
        left_leg.parent = left_upleg
        left_leg.use_connect = True
        print("    LeftLeg -> LeftUpLeg")
    
    if left_foot and left_leg:
        left_foot.parent = left_leg
        left_foot.use_connect = True
        print("    LeftFoot -> LeftLeg")
    
    if left_toebase and left_foot:
        left_toebase.parent = left_foot
        left_toebase.use_connect = False
        print("    LeftToeBase -> LeftFoot")

# Clean up any remaiining end joints
print("\n  Cleaning up end joints...")
end_joints = ["HeadTop_End", "RightToe_End", "LeftToe_End", "RightHandMiddle4", "LeftHandMiddle4"]
for joint in end_joints:
    if joint in eb:
        eb.remove(eb[joint])
        print(f"    Removed: {joint}")

bpy.ops.object.mode_set(mode='OBJECT')

print("CONVERSION COMPLETE!")
