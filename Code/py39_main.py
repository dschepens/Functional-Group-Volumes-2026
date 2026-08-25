from openpyxl import Workbook
from py39_util import output_sheet, convert_xlsx_to_csv, process_csv, extract_center_element
from void_molecule_volume import open_crystal
from make_files import make_Folder, create_cif_files, convert_files, condense_outlier_files
from py39_volume import volume_From_Molecule
from sort_outliers import sort_outliers
from py39_molecule import Molecule
from os import path, listdir
from rich.progress import Progress

"""For help running these functions, please reference Python3.9_Help.md (UPDATE THIS SUMMER)""" 

# creates a .txt file in location output_directory/output_file_name containing the ccdc identifier from a .csv file located in input_directory/input_file_name that was created from mercury
# this function assumes that you have created a .csv file using ConQuest->Mercury
def master_csv_data_to_txt_names(directory, file_name):
    input = open(f"{directory}/{file_name}.csv", 'r')
    output = open(f"{directory}/{file_name}.txt", 'w')

    line = [line.split(',') for line in input]
    for s in line:
        if s[0] != 'ID':
            output.write(f"{s[0]},{s[6]}") # ID, Z value

# creates folders in location file_output_directory for the molecule_list_directory/mol_list_file_name needed to make cif files using the master_cif_file_creation()
# the format of folders that get made is: file_output_directory/mol_list_file_name/Before_or_After/individual_mol_id
# deleting being true will create the folders needed for creating files with deleted atoms
#     this should be used if you are comparing the difference of a volumes before and after deleting atoms or when trying to figure out the volume of the deleted atoms
def master_folder_creator(directory, file_name, deleting=False):
    # makes a folder for the list of molecules
    make_Folder(directory, file_name)
    list_directory = f"{directory}/{file_name}"
    
    # makes a folder for all the molecules in the list
    file = open(f"{directory}/{file_name}.txt", 'r')
    make_Folder(list_directory, 'Before')
    for line in file:
        lines = line.split(',')
        id = lines[0] 
        id_directory = f"{list_directory}/Before"
        make_Folder(id_directory, id)

    # makes a folder for all the molecules in the list if deletions are going to occur
    if deleting == True:
        file = open(f"{directory}/{file_name}.txt", 'r')
        make_Folder(list_directory, 'After')
        for line in file:
            lines = line.split(',')
            id = lines[0] 
            id_directory = f"{list_directory}/After"
            make_Folder(id_directory, id)

# creates a .csv file from a given .xlsx file for each sheet (Before Data and After Data) in the location directory
# function assumes that the .xlsx file is stored in the given directory location
# and assumes that is where the new .csv file needs to go; !!!The file has to have a before data and an after data sheet!!!
def master_xlsx_to_csv_converter(directory, xlsx_file_name):
    convert_xlsx_to_csv(directory, xlsx_file_name)

# takes a .csv file with the given name and processes lines so that the molecule with the lowest study temp or the lowest
# R-factor is saved and the duplicates discarded. Molecules with the exact same will save the first one. Also randomly 
# assigns each molecule an integer 0 or 1 for sorting manually
def master_process_csv(quantity, directory, input_file_name):
    process_csv(quantity, directory, input_file_name)

# creates a .cif file for all molecules in molecule_list_directory/mol_list_filename in the location file_output_directory/mol_list_filename/Before_or_After/molecule_id
# deleting being true indicates to the program to either automatically delete the required functional group or will ask the user for the desired group of atoms to be deleted 
# the functional group name (fg_name) is required to ensure that the correct atoms get deleted and/or checks if the functional group can be deleted automatically
# this function runs on the assumption that the master_folder_creator was run previously or the folder format is the same
def master_cif_file_creation(directory, file_name, deleting=False, fg_name=None):
    mol_list_path = f"{directory}/{file_name}"
    create_cif_files(mol_list_path, f'{directory}/{file_name}', deleting, fg_name)

# creates a .pdb file from a previously created .cif file for the molecules in molecule_list_directory/mol_list_filename in the location file_directory
# file_directory is the directory location of the .cif files and where the .pdb files will be saved
# deleting being true will convert the .cif files with deletions in .pdb files
# this functions runs on the assumption that the master_cif_file_creation and master_folder_creator have been previously run or the folder format is the same
def master_cif_to_pdb_converter(molecule_directory, mol_list_filename, deleting=False):
    mol_list_path = f"{molecule_directory}/{mol_list_filename}"
    convert_files(mol_list_path, f'{molecule_directory}/{mol_list_filename}', deleting)

# calculates the void space volume for all the molecules in molecule_list_directory/mol_list_file_name and saves the volumes in a excel sheet in the location output_directory/output_file_name
# comparing must be indicated as true for comparing the volumes of a molecule before and after deleting a group of atoms
# comparing can only happen if a file_source_directory is indicated for where the .cif files are stored
# this function assumes that the master_cif_file_creation was run previously or the file format was followed from master_folder_creator
def master_volume_from_void_space(directory, file_name, comparing):
    wb = Workbook()

    # volumes before the desired functional group is deleted
    ws_b = wb.active
    ws_b.title = "Before Data"
    ws_b.append(["ID", "Packing Coefficient", "Void Percent", "Total Cell Volume", "z-value", "Probe Size", "Molecular Volume"])
    data = open(f"{directory}/{file_name}.txt", 'r')
    data = list(data)
    IDs = {}
    for line in data:
        split = line.split(',')
        IDs[split[0]] = split[1]
    for mol_name, z_value in IDs.items():
        data = open_crystal(f'{directory}/{file_name}', 'Before', mol_name, z_value)
        for line in data:
            ws_b.append(line)

    # volumes after the desired functional group is deleted
    if comparing is True:
        ws_a = wb.create_sheet("After Data")
        ws_a.append(["ID", "Packing Coefficient", "Void Percent", "Total Cell Volume", "z-value", "Probe Size", "Molecular Volume"])
        for mol_name, z_value in IDs.items():
            data = open_crystal(f'{directory}/{file_name}', 'After', mol_name, z_value)
            for line in data:
                ws_a.append(line)

    # ensures that the output excel file is saved with the proper format
    output_sheet(directory, file_name, wb)

# calculates volume of individual molecules (no overlap) using grid for all the molecules in molecule_list_directory/mol_list_file_name and saves the volumes in a excel sheet in the location output_directory/output_file_name
# comparing must be indicated as true for comparing the volumes of a molecule before and after deleting a group of atoms
# comparing can only happen if a file_source_directory is indicated for where the .pdb files are stored
# this function assumes that the master_cif_to_pdb_converter was run previously or the file format was followed from master_folder_creator 
def master_volume_from_grid(directory, file_name, grid_size, radius_type, deleting = False):
    data = open(f"{directory}/{file_name}.txt", 'r')
    data = list(data)
    IDs = []
    for line in data:
        split = line.split(',')
        IDs.append(split[0])
    wb = Workbook()
    ws_b = wb.active
    ws_b.title = "Before Data"
    title = ["ID"]
    title.append("Sampling Volume")
    ws_b.append(title)  # type: ignore
    with Progress() as progress:
        task1 = progress.add_task("Calculating Grid Before...", total=len(IDs))
        for mol in IDs:
            progress.update(task1, advance=1)
            m = Molecule(path.join(f'{directory}/{file_name}/Before/{mol}', f'{mol}.pdb'), radius_type)
            print(mol)
            lst = []
            lst.append(mol)
            lst.append(volume_From_Molecule(m, grid_size))
            ws_b.append(lst) # type: ignore   
    if deleting == True:
        ws_a = wb.create_sheet("After Data")
        title = ["ID"]
        title.append("Sampling Volume")
        ws_a.append(title)  # type: ignore
        with Progress() as progress2:
            task2 = progress2.add_task("Calculating Grid After...", total=len(IDs))
            for mol in IDs:
                progress2.update(task2, advance=1)
                m = Molecule(path.join(f'{directory}/{file_name}/After/{mol}', f'{mol}.pdb'), radius_type)
                print(mol)
                lst = []
                lst.append(mol)
                lst.append(volume_From_Molecule(m, grid_size))
                ws_a.append(lst) # type: ignore
    file_name = file_name.replace('Void', 'Grid')
    output_sheet(f'{directory}', f'{file_name}_{radius_type}', wb)

# sorts the list of outliers (txt) from R into individual txt files
# assumes that a specific format is used inside the file and therefore must use the function in R
def master_sort_outliers(file_name):
    sort_outliers(file_name)

# takes all the outliers listed using the R and master_sort_outliers and copies those files into their own seperate folder so that the can all be opened at once in Mercury instead of one at a time
def master_condense_outlier_files(outliers_list, mol_files_directory, copied_files_directory, deleting=False):
    condense_outlier_files(outliers_list, mol_files_directory, copied_files_directory, deleting)

# do not delete the if __name__ == '__main__' line so that Process() can work
if __name__ == '__main__':
    pass

