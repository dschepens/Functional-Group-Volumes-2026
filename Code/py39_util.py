from os import path, listdir
from pandas import read_excel
from random import randint

# iterates through the files saved in the directory to create a list of the filenames to return
def get_files_in_directory(directory):
    return [f for f in listdir(directory) if path.isfile(path.join(directory, f))]

# iterates through the folders saved in the directory to create a list of the folder names to return
def get_folders_in_directory(directory):
   return [f for f in listdir(directory) if not path.isfile(path.join(directory, f))]

# saves the workbook with the correct format
# most importantly, checks that the user has the .xlsx as the letters in the output_file_name
def output_sheet(output_directory, output_file_name, wb):
    if output_file_name[-5:] != ".xlsx":
        output_file_name = output_file_name + ".xlsx"
    wb.save(path.join(output_directory, output_file_name))

# takes a saved .xlsx workbook and saves as a .csv for each sheet for data analysis in R
# assumes that the sheet names are "Before Data" and "After Data" as used in the void volume calculations
def convert_xlsx_to_csv(directory, xlsx_file_name):
    before = read_excel(directory + '/' + xlsx_file_name + '.xlsx', "Before Data")
    before.to_csv(directory + '/' + xlsx_file_name + '_Before_Data.csv', index = None, header = True)
    after = read_excel(directory + '/' + xlsx_file_name + '.xlsx',"After Data")
    after.to_csv(directory + '/' + xlsx_file_name + '_After_Data.csv', index = None, header = True)

# takes a .csv file with the given name and processes lines so that the molecule with the lowest study temp or the lowest
# R-factor is saved and the duplicates discarded. Molecules with the exact same will save the first one. Also randomly 
# assigns each molecule an integer 0 or 1 for sorting manually
def process_csv(quantity, directory, input_file_name):
    input = open(f"{directory}/{input_file_name}.csv", 'r')
    output = open(f"{directory}/Processed_Void_{input_file_name}.csv", 'w')
    filtered = open(f"{directory}/Processed_Void_{quantity}_{input_file_name}.csv", 'w')
    molecules = {}
    for line in input:
        search = line.split(',')   
        if search[0] != 'Entry':
            name = extract_name(search)
            new_dist = float(search[2])
            new_r_factor = float(search[3])
            new_study_temp = float(search[4])
            z_prime = float(search[5])
            z_value = float(search[6])  
            rand_int = randint(0,100000)
            new_data = [name, rand_int, new_dist, new_r_factor, new_study_temp, z_prime, z_value] 
            curr_data = molecules.get(name, 0)
            if z_prime == 1 and new_r_factor <= 5.0:
                if curr_data == 0:
                    if new_study_temp <= 150:
                        molecules[name] = new_data
                else:
                    curr_r_factor = curr_data[3]
                    curr_study_temp = curr_data[4]
                
                # keeping the duplicate with first the lowest r-factor and if the same, take the one with the lowest temp
                # if everything is the same, keep the one that was found first
                    if new_r_factor < curr_r_factor:
                        molecules[name] = new_data
                    elif new_r_factor == curr_r_factor:
                        if new_study_temp < curr_study_temp:
                            molecules[name] = new_data
    output.write("ID, Index, DIST1, R-factor, Study Temp, Z Prime, Z Value\n")
    for name, data in molecules.items():
        line = f"{data[0]}, {data[1]}, {data[2]}, {data[3]},  {data[4]} , {data[5]}, {data[6]}"
        output.write(line)
        output.write('\n')
    sorted_data = dict(sorted(molecules.items(), key=lambda item: item[1][1]))
    filtered.write("ID, Index, DIST1, R-factor, Study Temp, Z Prime, Z Value\n")
    i = 0
    for name, data in sorted_data.items():
        if i < quantity:
            line = f"{data[0]}, {data[1]}, {data[2]}, {data[3]},  {data[4]} , {data[5]}, {data[6]}"
            filtered.write(line)
            filtered.write('\n')
            i = i + 1


# extracts and returns the unique molecule ID that is stored in the csv file of distances that mercury makes when saving any data into a .csv file
def extract_name(parts):
    parts2 = parts[0].split('|')
    id = parts2[1]
    return id

# returns the center atom in the functional group acronym (fg_name) 
# Ex. N in NH2
def extract_center_element(fg_name):
    if fg_name == 'Br' or fg_name == 'Cl':
        return fg_name
    if fg_name == 'iPr' or fg_name == 't-But' or fg_name == 'Ph' or fg_name == 'Et':
        return 'C'
    else:
        return fg_name[0]
    
# returns the index of the atom with the instance variable id = "id" in the_atoms
# that is, the id of the atom the_atoms[index_from_id(the_atoms, id)] is id
# returns -1 if no atom exists with atom.id == id
def index_from_id(the_atoms, id):
    # this is the default position if it is read in from a PDB containing one atom, so this is a good guess
    try:
        if the_atoms[id - 1].id() == id:
            return id - 1
    except:
        pass
    # if it wasn't there, we don't know where it is, so just check everything
    for index in range(len(the_atoms)):
        if the_atoms[index].id() == id:
            return index
    return -1

