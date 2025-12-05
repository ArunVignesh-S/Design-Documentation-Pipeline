import os
import shutil

# ✅ Replace these with your actual paths
source_folder = r"C:\Users\arunvignesh\Desktop\New folder (2)\calcs_to move into folder"
destination_folder = r"C:\Users\arunvignesh\Desktop\New folder (2)\submission folders for calcs"

# Dictionary to group files by common prefix
file_groups = {}

# Scan the source folder
for filename in os.listdir(source_folder):
    # Match Excel force files
    if filename.endswith(' FORCES.xlsx'):
        prefix = filename.replace(' FORCES.xlsx', '')
        file_groups.setdefault(prefix, []).append(filename)
    # Match IDEA StatiCa files with '.ideacon' extension and known suffixes
    elif filename.endswith('.ideacon'):
        base_name = filename[:-len('.ideacon')]
        if base_name.endswith(('_EPS', '_SO', '_SC', "_ST")):
            prefix = base_name.rsplit('_', 1)[0]
            file_groups.setdefault(prefix, []).append(filename)
    elif filename.endswith('.ideaCon'):
        base_name = filename[:-len('.ideaCon')]
        if base_name.endswith(('_EPS', '_SO', '_SC', "_ST")):
            prefix = base_name.rsplit('_', 1)[0]
            file_groups.setdefault(prefix, []).append(filename)
    elif filename.endswith('.xlsx'):
        base_name = filename[:-len('.xlsx')]
        if base_name.endswith(('_EPS', '_SO', '_SC', "_ST")):
            prefix = base_name.rsplit('_', 1)[0]
            file_groups.setdefault(prefix, []).append(filename)

# Create folders and move files
for prefix, files in file_groups.items():
    new_folder_path = os.path.join(destination_folder, prefix)
    os.makedirs(new_folder_path, exist_ok=True)

    for file in files:
        src_path = os.path.join(source_folder, file)
        dst_path = os.path.join(new_folder_path, file)
        if os.path.exists(src_path):
            shutil.move(src_path, dst_path)

print("✅ Files have been grouped and moved successfully.")
