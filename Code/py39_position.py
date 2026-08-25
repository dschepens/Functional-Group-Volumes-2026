from math import sqrt

def distance_between(position1, position2):
    return sqrt(((position1.x() - position2.x()) ** 2) + ((position1.y() - position2.y()) ** 2) + ((position1.z() - position2.z()) ** 2))

class Position:
    # constructor
    def __init__(self, newCoords):
        self.coords = newCoords
        self.theX = newCoords[0]
        self.theY = newCoords[1]
        self.theZ = newCoords[2]

    # [x,y,z] list
    def getCoords(self):
        return self.coords
    
    # x coord
    def x(self):
        return self.theX
    
    # y coord
    def y(self):
        return self.theY

    # z coord
    def z(self):
        return self.theZ
    
    # checks if self is inside "atom" using the inner/outer box optimizations
    # if outer_box_already_checked is set to True, we assume that self is already inside the outer_box
    #       this could be the case in volume calculations if we are looping through every point in the atom with the bounds at the outer_box
    def is_in_atom(self, atom, outer_box_already_checked = False):
        if not outer_box_already_checked:
            if not self._inside_box(atom.outer_box()):
                return False
        if self._inside_box(atom.inner_box()):
            return True
        if distance_between(self, atom.position()) < atom.radius():
            return True
        return False
    
    # checks if the passed in point is in the passed in molecule
    def is_in_molecule(self, molecule):
        atoms = molecule.atoms()
        for atom in atoms:
            if (self.is_in_atom(atom)):
                return True
        return False
    
    #####################################################################################################################

    # parameters: two positions in 3D space which make up the box (first = low bounds of box, second = high bounds of box)
    # return: true if self.position is inside "box"
    def _inside_box(self, box):
        # x position is inside box
        if self.theX >= box[0][0] and self.theX <= box[1][0]:
            # y position is inside box
            if self.theY >= box[0][1] and self.theY <= box[1][1]:
                # z position is inside box
                if self.theZ >= box[0][2] and self.theZ <= box[1][2]:
                    return True
        return False