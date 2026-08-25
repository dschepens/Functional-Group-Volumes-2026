from matplotlib.pyplot import figure, get_current_fig_manager, show, close
from numpy import array

# plots a 3D model of the molecule where each point is an atom and each line is a bond between the two (connection)
# this only plots molecule created using the CCDC Crystal or Molecule Writers
def plot(mol):
    fig = figure()
    ax = _format_plot(fig)
    atoms = mol.atoms
    for atom in atoms:
        label = atom.label
        origin = array(atom.coordinates)
        for connection in atom.neighbours:
            if connection.index < atom.index:
                end = array(connection.coordinates)

                ax.plot([origin[0], end[0]], [origin[1], end[1]], [origin[2], end[2]], 'b')
        _point_color(origin, label, ax)
    return fig

# shows the plot
# separated to allow Process() to work with ccdc molecules   
# must keep the plt input so that the correct plot opens
def show_plot(plt):
    get_current_fig_manager().window.state('zoomed')
    show()

# closes the current plot
# separated to ensure plot doesn't close before input happens
# must keep the plt input so that the correct plot closes
# used with ccdc molecules and allows ALT + F4 shortcut to be used without throwing any warnings
def close_plot(plt):
    close()

#####################################################################################################################

# formats a newly added plot to the passed in figure for easy user interaction
def _format_plot(fig):
    ax = fig.add_subplot(projection='3d')
    ax.grid(False)
    ax.xaxis.set_pane_color((0.945, 0.945, 0.969, .5))
    ax.yaxis.set_pane_color((0.945, 0.945, 0.969, .5))
    ax.zaxis.set_pane_color((0.945, 0.945, 0.969, .5))
    ax.set_xlabel("x coordinate")
    ax.set_ylabel("y coordinate")
    ax.set_zlabel("z coordinate")
    return ax

# plots the point in the associated color for that atom in chemistry with its label
def _point_color(origin, label, ax):
    if label[0] == 'C':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.078, 0.078, 0.11), edgecolors='black')
    elif label[0] == 'O':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.949, 0.008, 0.008), edgecolors='black')
    elif label[0] == 'N':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0, 0.514, 1), edgecolors='black')
    elif label[0] == 'H':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.957, 0.961, 0.961), edgecolors='black')
    elif label[0:1] == 'Cl':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.043, 0.612, 0), edgecolors='black')
    elif label[0] == 'F':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.043, 0.612, 0), edgecolors='black')
    elif label[0:1] == 'Br':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.431, 0, 0), edgecolors='black')
    elif label[0] == 'I':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.686, 0, 0.788), edgecolors='black')
    elif label[0] == 'S':
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(0.929, 0.804, 0), edgecolors='black')
    else:
        ax.scatter(origin[0], origin[1], origin[2], s =25, color=(.97, .67, .59), edgecolors='black')
    ax.text(origin[0], origin[1], origin[2], label, fontsize=11,  va='bottom', ha='right')