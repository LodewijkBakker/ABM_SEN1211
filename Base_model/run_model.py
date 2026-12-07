import mesa

import pandas as pd
import matplotlib.pyplot as plt
from model.model import WaterAccessModel # These lines load the model and two figure functions from the model folder.
from model.plots import plot_results, plot_comparison

# Mesa: The model was written for Mesa 3.5.0.
print(f"Installed Mesa: {mesa.__version__}")

# The map: "turin_2x2", "turin_4x4", "turin_6x6" or "turin_full".
network_name = "turin_2x2"

# Time settings
time_step_hours = 6  # Each step lasts 1, 6 or 24 hours.
simulation_days = 20  # The run lasts this many days.
people_per_group = 10  # Each group holds about this many residents.
random_seed = 42  # The same seed and settings give the same run.

# Description of division of labour


water_model = WaterAccessModel(
    network_name=network_name,
    time_step_hours=time_step_hours,
    simulation_days=simulation_days,
    people_per_group=people_per_group,
    share_information=True,
    rng=random_seed,  # Mesa: rng sets the seed of the random numbers.
    use_crisis_area_demographics=True, # to use the good profile instead of default
)

# Mesa: run_for() calls step() once for every step of the run.
water_model.run_for(water_model.number_of_steps)

# Mesa: The DataCollector returns the results as a table with one row per step.
model_data = water_model.datacollector.get_model_vars_dataframe()
model_data.head().round(2)
plot_results(water_model)
plt.show()

###########################
# resident_data = water_model.infrastructure.resident_data
# coordinates = water_model.infrastructure.coordinates
#
# figure, axis = plt.subplots(figsize=(12, 10))
#
# for district, rows in resident_data.groupby("district"):
#     east = []
#     north = []
#
#     for junction in rows["junction"]:
#         x, y = coordinates[junction]
#         east.append(x)
#         north.append(y)
#
#     axis.scatter(east, north, s=7, alpha=0.6)
#
#     # Plaats de districtnaam op de gemiddelde locatie.
#     axis.text(
#         sum(east) / len(east),
#         sum(north) / len(north),
#         district,
#         fontsize=7,
#         ha="center",
#         va="center",
#     )
#
# axis.set_title(
#     f"Technical districts in {water_model.network_name}"
# )
# axis.set_xlabel("Easting UTM 32N (m)")
# axis.set_ylabel("Northing UTM 32N (m)")
# axis.set_aspect("equal")
#
# plt.show()