# Lite 6 marker pile with PincOpen

The Isaac Sim 5.1 scene of ManyForge's bin picking example: a Lite 6 with PincOpen and a wrist camera picks markers from a bin 80 mm high. In simulation it has completed 8 picks out of 8. It has not been tried on hardware.

**To run the example, follow the [ManyForge guide](https://github.com/pastoriomarco/manyforge/blob/main/docs/operations/ISAAC_LITE6_PINCOPEN_BIN_PICKING.md).** It has every step, from the downloads to the pick. This page describes the scene itself.

## Bin-picking pads

This stage composes `long_pads.usdc` over the stock split-pad tool.
The layer disables only the stock pads, mounts the extended geometry
on both rigid fingers and rotates the right instance 180° about local X.
The recess is 30 mm farther from the flange. The matching ManyForge
Scenario selects `long_pad_tcp` at 148.492 mm from the tool mount.
Use the paired Scenario and scene together.

Each rigid jaw keeps the existing 18 g total simulation mass including
its pad. No separate pad mass is added. This is a simulation assumption.
The eight convex collision sections per pad approximate the grip recess.
The pad extension and chamfers are derived from the Pollen Robotics
geometry credited below under CC BY-SA 4.0.

## Open and reset

Keep `tray.usda` beside the stage. It is the visible bin. If the file is missing, the bin disappears but its five collision solids remain.

Keep the repository directory structure. Open `lite6_pincopen_bin_picking.usda` as the root stage in Isaac Sim with the ROS 2 bridge and ROS 2 Simulation Interfaces (`isaacsim.ros2.sim_control`) enabled. Check that `/get_simulation_state` and `/set_simulation_state` are available before loading the ManyForge Scenario. The stage references the repository's `lite6_grf_ros2.usda` robot and physics scene and imports graph definitions from `test_scene_realsense_foundationpose_trocar.usda`. Keep the tool under `Robots/PollenRobotics/PincOpen` and the pile and marker layers beside the root stage.

Use a simulation-only ROS domain shared with the ManyForge Isaac deployment. Start playback with the arm at its initial position. Check for unresolved references, missing textures or controller errors. Allow the pile to settle before observation. To reproduce the starting layout, stop execution in ManyForge, stop playback, discard session changes and reopen the saved root stage. Do not save the disturbed pile over the reference.

## Interfaces

| Direction at simulator | Topic | Content |
| --- | --- | --- |
| Input | `/isaac_joint_commands` | Lite 6 arm commands |
| Input | `/isaac_joint_commands_gripper` | PincOpen `po_right_inner_joint` in radians |
| Output | `/clock` | Simulation time |
| Output | `/isaac_joint_states` | Arm and tool feedback |
| Output | `/image_rect`, `/depth`, `/camera_info` | Aligned wrist RGB-D and shared calibration |

Joint feedback uses simulation time. The camera helpers use system time. ManyForge provides the optical transform. Avoid a duplicate TF publisher. Check matching image and calibration stamps and the transform for `camera_color_optical_frame`. The stage uses metres, Z up and 120 physics steps per second. The robot base is at the cell origin.

The wrist-mounted D435 renders both streams from the colour optical frame.
Its origin in `link_eef` is (67.46, −32.5, 23.7) mm. In flange axes,
image right is +Y, down is −X and forward is +Z. The simulated pinhole
camera keeps the 1280 × 720 image, 720 px focal length and 0.01–10 m
clipping range. Clipping does not model the physical sensor's minimum
depth or missing depth pixels. Hold the wrist still for observation and
check the whole rim in the image before running perception.

The bracket and camera are visual geometry on the flange. They add no
simulated mass or contact shapes. The PincOpen mount stays at the same
flange pose. Check the corresponding collision geometry in ManyForge.

The bin has an 80 mm rim.
Five invisible collision solids approximate the floor and walls. The floor
top is at Z 1.21 mm, with the cavity from X 149 to 451 mm and Y −201 to
201 mm. These solids omit the ribs, handles and corner detail. Check
clearance near the rim before using a new approach.

## Asset provenance

The wrist visual combines the UFACTORY bracket and D435 housing in
`xarm_description/meshes/camera/realsense/d435_with_cam_stand.stl` from
`xarm_ros2`. The USD conversion keeps every triangle and adds display
colours. Copyright © 2018 UFACTORY Inc., BSD-3-Clause.
See [the vendor licence](../../../Robots/Ufactory/lite6/d435_bracket/xarm_ros2.LICENSE).

The tray is the body of NVIDIA’s Isaac Sim small KLT bin, exported from
`/World/small_KLT` in the Isaac Manipulator example. It matches ManyForge’s
`examples/isaac_manipulator_scene_light/meshes/World__small_KLT_visual.obj`
with 1,672 vertices and 3,356 triangles. Both stickers and the eight oval bosses are omitted.
The walls, ribs and floor form one closed solid around an open cavity.
The five separate physics solids remain unchanged.
The third-party mesh is excluded from this example’s BSD licence.
See the source mesh directory’s `NOTICE.md` for provenance and terms.

The PincOpen adaptation uses Pollen Robotics [source geometry](https://github.com/pollen-robotics/PincOpen/tree/1b5a3dc83cb4eae042d535bda3765b9e12a9b8a7) under CC BY-SA 4.0. It adds a Lite 6 mount, reduced visual meshes, simulated linkage and collision proxies. See `Robots/PollenRobotics/PincOpen/LICENSE.txt`. The marker meshes use measured geometry and a shared colour atlas. The generator licence is in `markers/LICENSE.txt`. The project owner supplied the original geometry and 13-colour atlas and confirmed both may be redistributed with this example.

All 119 markers share one collision model. Relative to the measured body origin,
the 6.35 mm radius barrel capsule runs from −75.5 to +33.35 mm along X.
A convex cap overlaps the barrel at the shoulder and extends to +81.5 mm.
Its widest radius is 7.5 mm. The proxy omits the individual ribs.
The reference poses were generated with seed 83 and settled under gravity
for 20 seconds at 120 Hz. On an isolated CPU physics replay of the saved
stage, all 119 markers stayed inside. Their highest visible point was
74.45 mm above the table. The marker visuals reached up to 0.57 mm into
the simple collision solids. Small visual clearances are approximate.

## Vary the starting pile

From this directory run `python3 make_pile.py --seed 42` with standard Python 3.
Open the resulting `drop_42.usda` beside the original root. This layer inherits
the full scene and replaces only the 119 initial marker poses. Existing files
are never overwritten. The lowest layer starts at Z 95 mm. The markers start in two rows per layer with random
lateral offsets, orientations and colour order. Let gravity settle them
before observation. Check for escaped parts and motion before starting a pick.
Some seeds can throw markers out of this shallow tray. Use perception for
a changed pile. Requalify any fixed pose before using this layout. A seed reproduces starting poses, and the final poses can vary with
the physics runtime. Record settled poses when comparing algorithms.

## Licence scope

The BSD-3-Clause terms in `LICENSE.txt` cover the original root scene,
reference pile, this guide and the variation script. The referenced robot,
PincOpen assembly, marker assets and imported graphs retain their own terms.
