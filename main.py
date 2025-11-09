import numpy as np

from off_reader import read_off
from plot_drawers import draw_points_2d, draw_points_3d
from transformations_2d import stretch, shear, reflection, rotation
from transformations_3d import rotate_xy, rotate_yz, rotate_xz

coords_fish = np.loadtxt("coords_fish.csv", delimiter=',', skiprows=1)
coords_fish = coords_fish.T
print()


stretched_fish = stretch(coords_fish, 4, -1)
sheared_fish = shear(coords_fish, 1, 0)
reflected_fish = reflection(coords_fish, 0, 1)
rotated_fish = rotation(coords_fish, 45)


draw_points_2d(coords_fish.T,
            stretched_fish.T,
            sheared_fish.T,
            reflected_fish.T,
            rotated_fish.T)

composition_1 = stretch(shear(rotation(coords_fish, 45), 1, 0), 2, -1)
composition_2 = shear(stretch(rotation(coords_fish, 45), 2, -1), 1, 0)
composition_3 = rotation(shear(stretch(coords_fish, 2, -1), 1, 0), 45)

draw_points_2d(composition_1.T,
            composition_2.T,
            composition_3.T)



coords_lamp, faces = read_off("lamp_points/train/lamp_0002.off")

lamp_rotated_xy = rotate_xy(coords_lamp, 90)
lamp_rotated_yz = rotate_yz(coords_lamp, -45)
lamp_rotated_xz = rotate_xz(coords_lamp, 45)

draw_points_3d(
    [   (coords_lamp.T, faces),
        (lamp_rotated_xy.T, faces),
        (lamp_rotated_yz.T, faces),
        (lamp_rotated_xz.T, faces)
    ]
)
