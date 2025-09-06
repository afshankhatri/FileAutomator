# to change the name of the image file in a folder

import os

# path to your folder
folder = "FMD_DATASET/incorrect_mask/mc"   # change this to your folder path

# suffix to add
suffix = "mc"

# loop through files
for filename in os.listdir(folder):
    # separate name and extension
    name, ext = os.path.splitext(filename)
    
    # build new name
    new_name = f"{name}_{suffix}{ext}"
    
    # rename file
    src = os.path.join(folder, filename)
    dst = os.path.join(folder, new_name)
    os.rename(src, dst)

print("✅ All files renamed successfully!")
