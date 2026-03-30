import os
import shutil
import time

def copy_veh_type_to_dir(src_dir, dst_dir, veh_token):
    for root, _, files in os.walk(src_dir):
        for file in files:
            if file.endswith(".wav") and veh_token in file:
                src_path = os.path.join(root, file)
                dst_path = os.path.join(dst_dir, file)
                shutil.copy2(src_path, dst_path)



if __name__ == "__main__":
    

    directory_path_Veh1 = r"./dataset_organized/Test/Veh"
    directory_path_Veh2 = r"./dataset_organized/Train/Veh"
    dirs_to_scan = [directory_path_Veh1, directory_path_Veh2]

    output_directory = r"./dataset_per_veh_type"
    veh_class = ["Bic", "MC", "Car", "Bus", "Truck", "Tram"]

    t_start = time.perf_counter()
    
    for src_dir in dirs_to_scan:
        for veh in veh_class:
            curr_output_dir = os.path.join(output_directory, veh)

            if not os.path.exists(curr_output_dir):
                os.makedirs(curr_output_dir)
                print(f"{veh} directory created succesfully")
            else: print(f"{veh} directory already exist")

            copy_veh_type_to_dir(src_dir, curr_output_dir, f"-{veh}")

    t_end = time.perf_counter()

    print(f"Done in {t_end - t_start:.2f} s")

