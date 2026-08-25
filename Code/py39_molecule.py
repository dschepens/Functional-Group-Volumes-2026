from py39_parsers import parse_PDB
from py39_position import Position
from numpy import matmul, array, linalg, dot
import operator

class Molecule:
    def __init__(self, file_path = None, radius_type = "Bondi"):
        self.theAtoms = []
        self.thePath = None
        self.theHeader_Info = None
        if file_path != None:
            self.theAtoms, _, self.theHeader_Info = parse_PDB(file_path, radius_type)
            self.thePath = file_path
            self.valid_atoms()

    # set the atoms from another list of atoms
    # does NOT assign path
    def set_molecule_atoms(self, atom_list):
        self.theAtoms = atom_list
        self.valid_atoms()

    def add_atom(self, new_atom):
        self.theAtoms.append(new_atom)
        # check that this does not add an atom with a duplicate id
        # we are not using valid_atoms because it is an O(n log n) operation, but if we know the only thing we are concerned about it can be O(n)
        index_lst = [i for i,x in enumerate(self.theAtoms) if x.id() == new_atom.id()]
        if len(index_lst) != 1:
            raise Exception("Multiple atoms have the same id")

    # returns a list of atoms
    def atoms(self):
        return self.theAtoms
    
    # returns the file path that this Molecule pulled it's data from
    # could be None if this Molecule was copied or al the atoms were added using "add_atom"
    def path(self):
        return self.thePath
    
    # returns the lines of the header information of the .pdb file (HEADER, CRYST1, SCALE 1-3); total of 5 lines
    # if a .pdb file was used that didn't have this, it would return None
    def header_info(self):
        return self.theHeader_Info
    
    # center is a [x,y,z] list
    def invert_through_point(self, center):
        for atm in self.theAtoms:
            position = atm.position()
            new_x = center[0] * 2 - position.x()
            new_y = center[1] * 2 - position.y()
            new_z = center[2] * 2 - position.z()
            atm.set_position(Position([new_x, new_y, new_z]))

    # rotates around given axis vector 180 degrees (special case of Rodrigues' formula)
    def rotate_around_axis(self, axis_vector, point_on_axis):
        axis_vector_norm = axis_vector / linalg.norm(axis_vector)
        p0 = array(point_on_axis, dtype=float)
        for atm in self.theAtoms:
            p = array(atm.position().getCoords(), dtype=float)
            p_rel = p - p0
            # Projection of p_rel on axis
            proj = dot(p_rel, axis_vector_norm) * axis_vector_norm
            # Perpendicular component
            perpendicular = p_rel - proj
            # Rotate 180°: inverts the perpendicular
            rotated_rel = proj - perpendicular
            new_coords = p0 + rotated_rel
            atm.set_position(Position(new_coords.tolist()))

    # translates c units where c is the translation_vector
    # used in the two-one screw symmetry
    def two_one_translate(self, translation_vector):
        for atm in self.theAtoms:
            position = atm.position()
            new_x = position.x() + translation_vector[0]
            new_y = position.y() + translation_vector[1]
            new_z = position.z() + translation_vector[2]
            atm.set_position(Position([new_x, new_y, new_z]))

    # get the center of the molecule
    def get_center(self):
        sum_x = sum_y = sum_z = 0
        for atm in self.theAtoms:
            position = atm.position()
            sum_x += position.x()
            sum_y += position.y()
            sum_z += position.z()
        size = len(self.theAtoms)
        return [sum_x/size, sum_y/size, sum_z/size]        

    def change_chirality(self):
        self.invert_through_point([0,0,0])

    # transforms every atom in self using the passed rotation_matrix and translation_vector matrices (typically provided by alignment code)
    def transform(self, rotation_matrix, translation_vector):
        for atm in self.theAtoms:
            atm.set_position(Position(matmul(array(atm.position().getCoords()), rotation_matrix) + translation_vector))

    # check that no to atoms have the same id
    def valid_atoms(self):
        new_list = sorted(self.theAtoms, key = operator.attrgetter("theID"))
        for i in range(len(new_list)-1):
            if new_list[i].id() == new_list[i + 1].id():
                raise Exception("Multiple atoms have the same id")