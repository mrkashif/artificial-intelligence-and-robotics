dof = {"revolute": 1, "prismatic": 1, "cylindrical": 2,
       "spherical": 3, "fixed": 0}

joints = [("base", "revolute"), ("shoulder", "revolute"),
          ("elbow", "revolute"), ("wrist", "spherical"),
          ("gripper", "prismatic")]

total = 0
for name, kind in joints:
    total = total + dof[kind]
    print(name, kind, dof[kind])
print("Total degrees of freedom:", total)
