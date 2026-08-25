from py39_atom import Atom
from py39_radii import radii
from re import sub
from py39_position import Position, distance_between
from py39_util import index_from_id

# makes a list of atoms based on the file contents
def parse_PDB(filePath, radius_type):
    theAtoms = []
    header_info = []

    # open pdb file
    with open(filePath, 'r') as PDBFile:
        # read every line from the PDBfile
        for line in PDBFile:
            name = line[:6]
            if name == "HEADER" or name == "CRYST1" or name == "SCALE1" or name == "SCALE2" or name == "SCALE3":
                header_info.append(line)
            elif name == "ATOM  " or name == "HETATM":
                theAtoms = _atom_handler(theAtoms, line, radius_type)
            elif name == "CONECT" or name == "CONNEC":
                theAtoms = _connect_handler(theAtoms, line)
            elif name == "END   ":
                # we don't want to read any more information from the line
                break
    for index1 in range(len(theAtoms)):
        for index2 in range(index1 + 1, len(theAtoms)):
            atm1 = theAtoms[index1]
            atm2 = theAtoms[index2]
            if atm1.radius() + atm2.radius() > distance_between(atm1.position(), atm2.position()):
                atm1.addOverlap(atm2.id())
                atm2.addOverlap(atm1.id())
    unit_length_info = _info_handler(header_info[1])
    return theAtoms, unit_length_info, header_info

#####################################################################################################################

# creates the atom object using the file line content and adds to atom list
def _atom_handler(theAtoms, line, radius_type):
    # name of atom like C for carbon
    name = _format_name(line[12:16])
    # ID of atom based on the inputted file
    anId = int(_remove_spaces(line[6:11]))
    # atom coordinates in 3D space
    x = float(_remove_spaces(line[30:38]))
    y = float(_remove_spaces(line[38:46]))
    z = float(_remove_spaces(line[47:54]))
    aRadius = radii(radius_type, name)
    theAtoms.append(Atom(anId, name, x, y, z, aRadius))
    return theAtoms
def _format_name(name):
    lowest = 10
    for i in range(len(name)):
        try:
            int(name[i])
            if(i < lowest):
                lowest = i
        except:
            pass
    return _remove_spaces(name[:lowest])

# for all atoms in the list, adds the index of the atom in the list of which it is bonded to
def _connect_handler(theAtoms, line):
    # replace all whitespace with a single space and then splits the name and the first atom id off
    temp = sub(r'\s+', " ", line).split(" ", 2)
    main = int(temp[1])
    main_index = index_from_id(theAtoms, main)

    # makes the line of connections into a list without any spaces 
    connection_list = sub(r'\s+', " ", temp[2].strip()).split(" ")

    # set the indices for each atom
    for connection in connection_list:
        connection = int(connection)
        if main < connection:
            connection_index = index_from_id(theAtoms, connection)
            theAtoms[main_index].addConnection(connection)
            theAtoms[connection_index].addConnection(main)
    return theAtoms

# Parses the unit cell lengths for x, y, z axes
def _info_handler(line):
    x = float(_remove_spaces(line[6:15]))
    y = float(_remove_spaces(line[15:24]))
    z = float(_remove_spaces(line[24:34]))
    unit_length_info = Position([x, y, z])
    # print(f"unit length: {unit_length_info.getCoords()}")
    return unit_length_info

# remove any white space from a line (around and within the words)
def _remove_spaces(line):
    return sub(r'\s+', "",  line.strip())