from math import sqrt
from py39_position import Position

# Intended to be used in Molecule object
class Atom:
    # anID must be unique from all other IDs in a given Molecule
    # aName is the elemental name, like "Cl" for chlorine
    # aRadius is the actual radius, not the name (ex: "1.8", not "Bondi")
    def __init__(self, anID, aName, x, y, z, aRadius):
        # ID of atom from the inputted file
        self.theID = anID
        # name of the atom
        self.theName = aName
        # x, y, z coordinates of atom in 3D space
        self.thePosition = Position((x,y,z))
        # Van de Waal radius of atom
        self.theRadius = aRadius
        self._update_boxes()
        # create variable to store future connections
        self.theConnections = []
        self.theOverlaps = []
    def id(self):
        return self.theID

    # return the elemental name, like "Cl" for chlorine
    def name(self):
        return self.theName
    def position(self):
        return self.thePosition
    def radius(self):
        return self.theRadius

    # return a list of the atom IDs that this atom is bonded to (this is guaranteed to be a subset of overlaps() )
    def connections(self):
        return self.theConnections
    
    # return a list of the atom IDs that this atom's VDW sphere intersects with
    def overlaps(self):
        return self.theOverlaps
    
    # new_position must be a Position object
    def set_position(self, new_position):
        self.thePosition = new_position
        self._update_boxes()

    # connection must be a valid Atom ID (ex: "2", not the object)
    def addConnection(self, connection):
        self.theConnections.append(connection)

    # overlap must be a valid Atom ID (ex: "2", not the object)
    def addOverlap(self, overlap):
        self.theOverlaps.append(overlap)

    # return the inner box coordinates of the atom (everything in the inner box is guaranteed to be in the atom)
    # these are NOT position objects
    # return [(x_low, y_low, z_low),(x_high, y_high, z_high)]
    # intended to be used only by the "inside_atom()" method (and by extension the "_inside_box()" method) in Position
    def inner_box(self):
        return self.theInnerBox

    # return the outer box coordinates of the atom (everything outside the outer box is guaranteed to be outside the atom)
    # these are NOT position objects
    # return [(x_low, y_low, z_low),(x_high, y_high, z_high)]
    # intended to be used only by the "inside_atom()" method (and by extension the "_inside_box()" method) in Position
    def outer_box(self):
        return self.theOuterBox

    #####################################################################################################################

    # updates both the inner box and outer box when the Position is updated
    # should be called whenever assigning thePosition
    def _update_boxes(self):
        x,y,z = self.thePosition.getCoords()
        rootRadius = self.theRadius / sqrt(3)
        self.theInnerBox = [(x - rootRadius, y - rootRadius, z - rootRadius), (x + rootRadius, y + rootRadius, z +rootRadius)]
        self.theOuterBox = [(x - self.theRadius, y - self.theRadius, z - self.theRadius), (x + self.theRadius, y + self.theRadius, z + self.theRadius)]