# returns the appropriate atom radii based on the type of Van de Waal radius for the specific atom name
# radius_type determined by user
def radii(radius_type, name):
    name = name.upper()
    radius_type = radius_type.upper()
    if radius_type == 'ILIA':
        return Ilia_Rz_radii[name]
    elif radius_type == 'ALV':
        return Alverez_radii[name]
    elif radius_type == 'RMAX':
        return Rmax_radii[name]
    elif radius_type == "DUMMY":
        return 0
    else: 
        raise Exception(f"\"{radius_type}\" is not a valid radius name")

""" Dictionary of all Atom Van de Waal Radii as determined by Ilia's Rz in Angstroms """
""" If radius was not available for an atom, the value by Alvarez was used since they are not part of the functional group and will not impact the volumes calculated """
Ilia_Rz_radii = {}
Ilia_Rz_radii['H'] = 1.000
Ilia_Rz_radii['C'] = 1.539
Ilia_Rz_radii['N'] = 1.521
Ilia_Rz_radii['O'] = 1.470
Ilia_Rz_radii['F'] = 1.413
Ilia_Rz_radii['CL'] = 1.599
Ilia_Rz_radii['BR'] = 1.845
Ilia_Rz_radii['I'] = 1.941
Ilia_Rz_radii["P"] = 1.90 
Ilia_Rz_radii["S"] = 1.80
Ilia_Rz_radii["SI"] = 2.19
Ilia_Rz_radii["NA"] = 2.50
Ilia_Rz_radii["B"] = 1.91
Ilia_Rz_radii["AL"] = 2.25
Ilia_Rz_radii["LI"] = 2.12
Ilia_Rz_radii["K"] = 2.73
Ilia_Rz_radii["SE"] = 1.82
Ilia_Rz_radii["SN"] = 2.42
Ilia_Rz_radii["RB"] = 3.21
Ilia_Rz_radii["AS"] = 1.88
Ilia_Rz_radii["TE"] = 1.99
Ilia_Rz_radii["BA"] = 3.03
Ilia_Rz_radii["CA"] = 2.62
Ilia_Rz_radii["D"] = 1.20
Ilia_Rz_radii["MG"] = 2.51
Ilia_Rz_radii["BE"] = 1.98
Ilia_Rz_radii["CS"] = 3.48
Ilia_Rz_radii["SR"] = 2.84

""" Dictionary of all Atom Van de Waal Radii as determined by Alvarez in Angstroms """
Alverez_radii = {}
Alverez_radii["H"] = 1.20
Alverez_radii["C"] = 1.77
Alverez_radii["N"] = 1.66
Alverez_radii["O"] = 1.50
Alverez_radii["F"] = 1.46
Alverez_radii["CL"] = 1.82
Alverez_radii["BR"] = 1.86
Alverez_radii["I"] = 2.04
Alverez_radii["P"] = 1.90 
Alverez_radii["S"] = 1.80
Alverez_radii["SI"] = 2.19
Alverez_radii["NA"] = 2.50
Alverez_radii["B"] = 1.91
Alverez_radii["AL"] = 2.25
Alverez_radii["LI"] = 2.12
Alverez_radii["K"] = 2.73
Alverez_radii["SE"] = 1.82
Alverez_radii["SN"] = 2.42
Alverez_radii["RB"] = 3.21
Alverez_radii["AS"] = 1.88
Alverez_radii["TE"] = 1.99
Alverez_radii["BA"] = 3.03
Alverez_radii["CA"] = 2.62
Alverez_radii["D"] = 1.20
Alverez_radii["MG"] = 2.51
Alverez_radii["BE"] = 1.98
Alverez_radii["CS"] = 3.48
Alverez_radii["SR"] = 2.84

""" Dictionary of all Atom Van de Waal Radii as determined by Chernyshov et al. Rmax in Angstroms """
""" If radius was not available for an atom, the value by Alvarez was used since they are not part of the functional group and will not impact the volumes calculated """
Rmax_radii = {}
Rmax_radii['H'] = 1.21
Rmax_radii['C'] = 1.91
Rmax_radii['N'] = 1.76
Rmax_radii['O'] = 1.74
Rmax_radii['F'] = 1.55
Rmax_radii['CL'] = 1.91
Rmax_radii['BR'] = 2.00
Rmax_radii['I'] = 2.17
Rmax_radii["P"] = 1.90 
Rmax_radii["S"] = 1.80
Rmax_radii["SI"] = 2.19
Rmax_radii["NA"] = 2.50
Rmax_radii["B"] = 1.91
Rmax_radii["AL"] = 2.25
Rmax_radii["LI"] = 2.12
Rmax_radii["K"] = 2.73
Rmax_radii["SE"] = 1.82
Rmax_radii["SN"] = 2.42
Rmax_radii["RB"] = 3.21
Rmax_radii["AS"] = 1.88
Rmax_radii["TE"] = 1.99
Rmax_radii["BA"] = 3.03
Rmax_radii["CA"] = 2.62
Rmax_radii["D"] = 1.20
Rmax_radii["MG"] = 2.51
Rmax_radii["BE"] = 1.98
Rmax_radii["CS"] = 3.48
Rmax_radii["SR"] = 2.84