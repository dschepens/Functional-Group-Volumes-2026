# Comprehensive Determination of Effective Functional Group Volume

## Data

All data files used for this experiment are stored in the folder [Data Files](../Data%20Files/). All 15 functional group have their own CCDC search query file as well as individual folders containing the csv, xslx, and list of outliers removed for each calculation method (Ilia, Alv, Rmax, Void). Additionally, it would be likely easier to navigate your data if the five bond groups were condensed into one xlsx sheet and the bond type was indicated using a column (didn't think of this until it was too late to change). The graphs and numbers contain the values without any outliers. The list for each of the 75 groups and each method are listed in [list_of_outliers_removed.txt](../Data%20Files/list_of_outliers_removed.txt)

### Refcode Queries

The search queries include at minumum 2 filters and can be up to 6 filters (displayed below). The files can be opened in Conquest. Molecules were filtered by to the specifc bond type (1-5) AND the z and z' value (7) but NOT the rest of the filters (1-6).The specific for each bond type is listed below. See the Materials section of the paper for more details. 

    sp^3^:
        - must have 1
        - must have 7
        - must not have 3
        - must not have 4
        - must not have 5
        - must not have 6

    sp:
        - must have 2
        - must have 7

    allylic: 
        - must have 3
        - must have 7
        - must not have 4
        - must not have 5
        - must not have 6

    vinylic:
        - must have 4
        - must have 7
        - must not have 3
        - must not have 5
        - must not have 6

    phenyl:
        - must have 5
        - must have 7

![Diagram of the search queries and numbered for easy referencing. Diagram created using Chemdraw](conquest_search_queries.png)

## Python

Due to the use of the CCDC package which is only supported by Python 3.9 and 3.11, all packages must be installed using the appropriate pip and all scripts must be run with 3.9 or 3.11 (3.11 was not supported during the original creation of these scripts and therefore is untexted. In theory in should work without any issues). As a result, majority of the files start with py39 as the original repository had two folders, each using different versions of python. 

### Necessary Packages and User Guides

- [numpy](https://numpy.org/doc/stable/user/index.html#user)
- [matplotlib](https://matplotlib.org/stable/users/index.html)
- [openpyxl](https://openpyxl.readthedocs.io/en/stable/tutorial.html)
- [--extra-index-url https://pip.ccdc.cam.ac.uk/ csd-python-api](https://downloads.ccdc.cam.ac.uk/documentation/API/index.html)
- [rich](https://rich.readthedocs.io/en/latest/introduction.html) 
- [pandas](https://pandas.pydata.org/docs/getting_started/overview.html)

### Script Descriptions

    py39_main.py: all scripts are run from this file

    make_files.py: creates a file for the original (Before) and an edited file where the functional group has been deleted manually (After)

    py39_atom.py: class to store all the information about an atom (type, position, etc.) and related functions

    py39_molecule.py: class to store all the information about a molecule (atoms, path, etc.) and related functions
    
    py39_parsers.py: takes a Mercury pdb file and extracts all the molecule information from it so that the volume can be calculated using the descritized grid method
    
    py39_plot.py: displays the molecule in a 3D plot so that the user can see which atoms need to be deleted when creating the file without the functional group
    
    py39_position.py: class to store coordinates and related functions
    
    py39_radii.py: the radii used to calculate all volumes for the descritized grid method
    
    py39_util.py: functions that are used in multiple script files or functions that didn't have a clear place to belong
    
    py39_volume.py: calculates the volume of the molecule using the descritized grid method
    
    sort_outliers.py: takes the txt file of all outliers and converts it into invididual txt files (used to copy those files into a seperate folder for easy viewing in Mercury)
    
    void_molecule_volume.py: calculates the void volume of a molecule using Mercury

## R

Scripts were used to turn the volume of molecules (original and the one without the functional group) into the volume of the functional group and to save those values. It was also used to identify and remove any outliers from any calcuations. R was also used to calculate means, standard deviations, and graph, but those scripts are not included (available upon resquest). 

### Necessary Packages and User Guides

- [tidyverse](https://tidyverse.org/)
- [glue](https://glue.tidyverse.org/articles/glue.html)


### Script Descriptions

    data_main.R: processes the files to calculate the volume of the functional group from the volumes of the molecule in the original file and the file with the funcitonal group deleted

    outliers.R: identifies outliers in each functional group and bond type category and saves them in a single txt file

    packing.R: calculates and saves the volumes for grid and when using the packing coefficient method (unit cell * packing coefficient / z value) in a csv as well as creates a boxplot comparing the two. Code uses Br ph as the example but is applicable to all groups