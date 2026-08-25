from ccdc.io import MoleculeReader, MoleculeWriter
from os import path, mkdir
from multiprocessing import Process
from py39_plot import plot, show_plot, close_plot
from py39_util import extract_center_element
from sys import exit
from rich.progress import track
from shutil import copy

# will try make a new folder in the output_directory with the name file_name
# if folder already exists, the function will just return and make no changes
# doesn't throw an error, so user doesn't have to delete the entire folder to make files or restart the loop
def make_Folder(output_directory, file_name):
    try:
        pth = path.join(output_directory, file_name)
        mkdir(pth)
    except:
        # don't throw any exceptions, file already exists
        return

# creates .cif files of molecules in mol_list_path in the location file_output_path
# deleting being true indicates that the user wishes to delete a group of atoms and to create a new cif file with the deletions
# fg_name is the acronym of the functional group and is used to check for automation and to make the user input quicker
def create_cif_files(mol_list_path, file_output_path, deleting, fg_name):
    # files without any atom deletions
    data = list(open(f"{mol_list_path}.txt", 'r'))
    IDs = []
    for line in data:
        split = line.split(',')
        IDs.append(split[0])
    mol_reader = MoleculeReader(IDs, format='identifiers')
    for mol in track(mol_reader, description="Creating Cif Files", ):
        id = mol.identifier
        check = _check_mol(file_output_path, id, "Before")
        if check is False:
            pth = f"{file_output_path}/Before"
            _make_cif(pth, id, mol)

    # files with atom deletions
    if deleting is True and fg_name != None:
        _deleting_atoms(mol_list_path, file_output_path, fg_name)

# converts existing .cif files of molecules in mol_list_path into .pdb files and saves to location outfile_path
# does not delete the original .cif file but makes a new file of type .pdb
# deleting being true indicates that there are files with atom deletions that need to be converted as well
def convert_files(mol_list_path, outfile_path, deleting):
    # files with no atom deletions need to be converted
    data = list(open(f"{mol_list_path}.txt", 'r'))
    IDs = []
    for line in data:
        split = line.split(',')
        IDs.append(split[0])
    for mol_name in IDs:
        mol_path = f"{outfile_path}/Before/{mol_name}"
        mols = MoleculeReader(f"{mol_path}/{mol_name}.cif", format='cif')
        for mol in mols:
            _make_pdb(mol_path, mol_name, mol)

    # files with atom deletions need to be converted
    if deleting == True:
        for mol_name in IDs:
            mol_path = f"{outfile_path}/After/{mol_name}"
            mols = MoleculeReader(f"{mol_path}/{mol_name}.cif", format='cif')
            for mol in mols:
                _make_pdb(mol_path, mol_name, mol)

# the way the cif and pdb files are sorted enables an organized files for the program and just seemed
# best at the time of this code creation. In hindsight, I would have probably not have done it this way
# to fix this mistake so that one can easily open the files in mercury, necessary for checking outliers
# this program opens a file and creates a copy in a seperate folder for all files of a functional group and 
# specific bond type with the before and after deletion files being in the same folder
# this will require the files to now be renamed REFCODE_B(or S).cif

# copies_file_path should be the folder where you want all the molecule files copied to, will auto make the folder 
# if it doesn't exist yet
def condense_outlier_files(outliers_list_path, mol_file_path, copies_file_path_name, deleting):
    # files without any atom deletions
    data = list(open(f"{outliers_list_path}.txt", 'r'))
    data = [s.strip() for s in data]

    make_Folder(mol_file_path,copies_file_path_name)
    copies_file_path = f"{mol_file_path}/{copies_file_path_name}"

    for mol in track(data, description="Copying CIF Files", ):
        src_path_b = f'{mol_file_path}/Before/{mol}/{mol}.cif'
        dest_path_b = f'{copies_file_path}/{mol}_b.cif'
        if deleting == True:
            src_path_a = f'{mol_file_path}/After/{mol}/{mol}.cif'
            dest_path_a = f'{copies_file_path}/{mol}_a.cif'
        try:
            copy(src_path_b, dest_path_b)
            if deleting == True:
                copy(src_path_a, dest_path_a)
        except FileNotFoundError:
            print(f"Source files or destination directory not found for {mol}.")
        except Exception as e:
            print(f"An error occurred: {e}") 
        
#####################################################################################################################

# deletes an atom or group of atoms for each molecule in mol_list_path that is either automatically selected based on the functional group (fg_name) or is decided from the user
# a new .cif file is then made with the deletions
# the file is saved in file_output_path
def _deleting_atoms(mol_list_path, file_output_path, fg_name):
    count = 0
    data = list(open(f"{mol_list_path}.txt", 'r'))
    IDs = []
    for line in data:
        split = line.split(',')
        IDs.append(split[0])
    mol_reader = MoleculeReader(IDs, format='identifiers')
    for mol in mol_reader:
        id = mol.identifier
        count += 1
        check = _check_mol(file_output_path, id, "After")
        if check is False:
            FG_count = _find_FG(fg_name, mol)
            choice = ''
            pth = f"{file_output_path}/After"

            # automatic deletion can occur for single atom fg that are not hydrogen
            # fg is always fg1 in the file
            # it is always the atom that is desired to be deleted
            # change '==1' to '!= 0' if you want to always delete functional group 1 regardless of size (used to switch between requiring only 1 atom or not)
            if FG_count != 0 and (fg_name == 'Br' or fg_name == 'Cl' or fg_name == 'F' or fg_name == 'I'):
                print(id)
                mol.remove_atom(mol.atom(f"{fg_name}1"))
                _make_cif(pth, id, mol)
            else:
            # otherwise user input is required to ensure the correct atoms are deleted
                print(f"{count}: {id}")
                plt = plot(mol)
                p = Process(target=show_plot, args=(plt,))
                p.start()
                choice = _get_User_Input()
                # if this starts breaking when plotting, it could be this
                # try event in multiprocessing package, which didn't work initially so good luck
                # i don't know if the if statement is necessary but just in case
                if isinstance(choice, list):
                    p.terminate()
                if choice == 'stop':
                    p.terminate()
                    print("Ending Program")
                    exit(0)
                center_A = extract_center_element(fg_name)
                new_choice = [f'C{choice[0]}', center_A + choice[1]]
                p.join()
                close_plot(plt)
                _remove_FG_and_make(pth, new_choice, mol)

# asks for user input from the user 
# returns a list of the inputted values
# If the user inputs the numbers in a format other than # # then it will repeat until they actually enter a correct format
def _get_User_Input():
    while True:
        FG = input("> ")
        # The return command is arbetrary it is just for the _deleting_atoms funciton
        if FG == "end":
            return "stop"
        else:
            FG = FG.split(" ")
            try:
                int(FG[0])
                int(FG[1])
            except:
                print("\033[31mPlease input the numbers in this format \"# #\"\033[0m")
                continue
            return FG

# finds and returns the number of atoms with the functional group acronym (FG) in the molecule (mol)
# only works for single atom functional groups that are not hydrogen
def _find_FG(FG, mol):
    atoms = mol.atoms
    FG_count = 0
    for atom in atoms:
        if atom.atomic_symbol == FG:
            FG_count += 1
    return FG_count

# checks if a .cif file for the specific molecule id already exists by checking if it can be opened
# a successful opened file means that it exists and will return true
def _check_mol(file_output_path, id, folder):
    try: 
        check = open(f"{file_output_path}/{folder}/{id}/{id}.cif", 'r')
        return True
    except:
        # can't open, file doesn't exist yet
        return False

# remove the bond between the two user inputted atoms in the molecule (mol) and delete any atoms downstream from the last atom and make a new .cif file with the deletions
def _remove_FG_and_make(pth, choice, mol):
    atom_List = []
    id = mol.identifier
    for atom in choice:
        atom_List.append(mol.atom(atom))
    mol.remove_group(atom_List[0], atom_List[1])
    _make_cif(pth, id, mol)

# make a .cif file for the molecule (mol) in location path named id
def _make_cif(pth, id, mol):
    try:
        with MoleculeWriter(path.join(f"{pth}/{id}/", f"{id}.cif")) as mol_writer:
            mol_writer.write(mol) 
    except:
        return

# make a .pdb file for the molecule (mol) in location path named id
def _make_pdb(pth, id, mol):
    try:
        with MoleculeWriter(path.join(f"{pth}/", f"{id}.pdb")) as mol_writer:
            mol_writer.write(mol)
    except:
        return