from math import fmod
from py39_position import Position
from py39_util import index_from_id

def volume_From_Molecule(molecule, grid_size = 0.1):
    vol, _ = _volume_From_Sampling(grid_size, molecule)
    return vol

#####################################################################################################################

# calculates the volume of m1 and the overlap volume between two molecules
# overlap is 0 if m2 == None
def _volume_From_Sampling(grid_size, m1, m2 = None):
    m1_count = 0
    overlap_count = 0
    atoms = m1.atoms()
    for current_atom in atoms:
        # adjusting the low and high bounds (outer_box) on the atom to fit the grid lines
        # this prevents misaligned grids
        adjusted_outer_box = _adjust_box_to_grid(current_atom.outer_box(), grid_size)
        xLow, yLow, zLow = adjusted_outer_box[0][0], adjusted_outer_box[0][1], adjusted_outer_box[0][2]
        xHigh, yHigh, zHigh = adjusted_outer_box[1][0], adjusted_outer_box[1][1], adjusted_outer_box[1][2]

        # looping through every x,y,z Position inside the adjusted outbox (incrementing by grid_size each time)
        x_ = xLow
        while x_ <= xHigh:
            y_ = yLow
            while y_ <= yHigh:
                z_ = zLow
                while z_ <= zHigh:
                    current_position = Position((x_, y_, z_))
                    # we already know it is inside the outer_box, so no need to check it again
                    if current_position.is_in_atom(current_atom, True):
                        current_id = current_atom.id()
                        # we assume we want to count this position until shown otherwise
                        do_not_count = False
                        # if this position is in 4 different atoms, we only want to count it once. 
                        # we are going to (arbitrarily) choose to only count it in the molecule with the largest id (remember, ids are unique)
                        # so, if the current position is in any atom with a higher id than the current atom, we don't want to count it
                        # current_atom.overlaps() is the list of all other atoms current_position could be in
                        for overlap_atom_id in current_atom.overlaps():
                            if current_id < overlap_atom_id:
                                if current_position.is_in_atom(atoms[index_from_id(atoms, overlap_atom_id)]):
                                    do_not_count = True
                                    break
                        # if we do want to count it, add one to the m1 count regardless
                        if not do_not_count:
                            m1_count += 1
                            # we only want to add to the overlap volume if m2 is assigned and current_position is in m2
                            if m2 != None:
                                if current_position.is_in_molecule(m2):
                                    overlap_count += 1
                    z_ += grid_size
                y_ += grid_size
            x_ += grid_size
    # to get volumes, multiply the count by the size of the box it represents
    return (m1_count * (grid_size ** 3)), (overlap_count * (grid_size ** 3))

# round the positions of a box to the nearest edge of the grid_size to iterate through
# this is what avoids the misaligned grids
def _adjust_box_to_grid(box, grid_size):
    new_box = []
    for array in box:
        new_array = []
        for coordinate in array:
            # get the difference between the actually edge of the sphere and the  grid_size boxes
            difference = fmod(coordinate, grid_size)
            # we only want positive values for this difference, but they still need to be on the grid
            # add one griSize to negative values to satisfy both these properties
            if difference < 0:
                difference += grid_size
            # subtract off the difference to get on the grid lines, then add back half to center in the middle of the box
            new_coordinate = coordinate - difference + (grid_size / 2.0)
            new_array.append(new_coordinate)
        new_box.append(new_array)
    return new_box