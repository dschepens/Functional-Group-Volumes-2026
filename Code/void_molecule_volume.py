from ccdc.io import CrystalReader
from rich.progress import Progress

# creates a crystal object of the molecule in the individual_file_directory/mol_name/mol_name to calculate void space volume at probes .2 - 2.0 in .2 increments
# uses the assumption you followed the master_folder_creator format of "./source_directory/name_of_molecule/name_of_molecule.cif"
def open_crystal(directory, folder, mol_name, z_value):
    # mol_name = mol_name.strip() # get rid of the newline that is automatically added when grabbing from a line in a txt file
    ws = [] # list to store the information to be included in the workbook
    print(mol_name) # just so I can see what molecule it is on while running. This should be deleted later for sure

    # .cif file exists for the specific molecule
    # there should always be a .cif file that exists for each molecule at this point in the program
    crys = CrystalReader(f"{directory}/{folder}/{mol_name}/{mol_name}.CIF", format="CIF")
    cry = crys[0]
    probe = .1
    zeroed = False

    # for whatever reason...i don't know why...it wouldn't save the 2.0 probe to the xlsx 
    # sheet until I was one above, even with the <= while loop...worked when everything was .2 though
    with Progress() as progress:
        task1 = progress.add_task("Calculating Void...", total=2)
        while probe <= 2.1: 
            progress.update(task1, advance=0.1)
            id, pc, void, vol, z, s_vol = _calculate_volume(cry, z_value, probe, zeroed)
            if id != mol_name:
                id = mol_name
            ws.append([id, pc, void, vol, z, probe, s_vol])
            
            # if a void percent ever hits zero, stop calculating it to save time and auto set to 0
            # once the void percent hits zero it never goes up again
            if void == 0:
                zeroed = True
            probe += .1 # probe increment size
    return ws

#####################################################################################################################
      
# calculate the void space volume of the molecule using the indicated probe size (probe) and saves (along with other interesting pieces of information) to the worksheet
# won't recalculate the void percent for the molecule if the volume has already reached peak probe size for that molecule and will auto set it to zero
def _calculate_volume(cry, z_value, probe, zeroed):
    # csd molecule id (ex. BIZRIP)
    id = cry.identifier

    # KPI (how tightly a crystal is packed in the unit cell)
    pc = cry.packing_coefficient

    # percent of the unit cell that is void space
    if zeroed is True:
        void = 0.0
    else:
        void = float(cry.void_volume(probe, .1, mode='contact'))

    # volume of the unit cell
    vol = float(cry.cell_volume)

    # number of crystals that fit in the unit cell
    z = float(z_value)

    # the calculated volume of a singular crystal molecule
    s_vol = (((100.0-void) / 100.0) * vol) / z
    return id, pc, void, vol, z, s_vol