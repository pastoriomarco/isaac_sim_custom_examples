# Lite 6 marker pile with PincOpen

Simulation candidate. The stage has been opened in headless Isaac Sim. A successful pick with these layers and strict collision settings still needs verification.

## Open and reset

Keep the repository directory structure. Open `lite6_pincopen_bin_picking.usda` as the root stage in Isaac Sim with the ROS 2 bridge and ROS 2 Simulation Interfaces (`isaacsim.ros2.sim_control`) enabled. Check that `/get_simulation_state` and `/set_simulation_state` are available before loading the ManyForge Scenario. The stage references the repository's `lite6_grf_ros2.usda` robot and physics scene and imports graph definitions from `test_scene_realsense_foundationpose_trocar.usda`. Keep the tool under `Robots/PollenRobotics/PincOpen` and the pile and marker layers beside the root stage.

Use a simulation-only ROS domain shared with the ManyForge Isaac deployment. Start playback with the arm at its initial position. Check for unresolved references, missing textures or controller errors. Allow the pile to settle before observation. To reproduce the starting layout, stop execution in ManyForge, stop playback, discard session changes and reopen the saved root stage. Do not save the disturbed pile over the reference.

## Interfaces

| Direction at simulator | Topic | Content |
| --- | --- | --- |
| Input | `/isaac_joint_commands` | Lite 6 arm commands |
| Input | `/isaac_joint_commands_gripper` | PincOpen `po_right_inner_joint` in radians |
| Output | `/clock` | Simulation time |
| Output | `/isaac_joint_states` | Arm and tool feedback |
| Output | `/image_rect`, `/depth`, `/camera_info` | Aligned overhead RGB-D and shared calibration |

Joint feedback uses simulation time. The camera helpers use system time. ManyForge provides the optical transform. Avoid a duplicate TF publisher. Check matching image and calibration stamps and the transform for `camera_color_optical_frame`. The stage uses metres, Z up, 120 physics steps per second and an overhead camera at (0.30, 0, 0.65) m. Optical X points along cell X and optical Y along negative cell Y. The resolution is 1280 × 720. The robot base is at the cell origin.

The five visible bin solids also define the collision shell. The interior spans X 0.15–0.45 m and Y −0.20–0.20 m. Floor top is Z 0.01 m and rim Z 0.16 m. The reference layer contains 119 capped markers. The two-part marker proxies and convex jaw segments approximate contact geometry. Check visible motion against physics contacts before drawing conclusions about grip or clearance.

## Asset provenance

The PincOpen adaptation uses Pollen Robotics [source geometry](https://github.com/pollen-robotics/PincOpen/tree/1b5a3dc83cb4eae042d535bda3765b9e12a9b8a7) under CC BY-SA 4.0. It adds a Lite 6 mount, reduced visual meshes, simulated linkage and collision proxies. See `Robots/PollenRobotics/PincOpen/LICENSE.txt`. The marker meshes use measured geometry and a shared colour atlas. The generator licence is in `markers/LICENSE.txt`. The project owner supplied the original geometry and 13-colour atlas and confirmed both may be redistributed with this example.

All 119 markers share one collision model. Relative to the measured body origin,
the 6.35 mm radius barrel capsule runs from −75.5 to +33.35 mm along X.
A convex cap overlaps the barrel at the shoulder and extends to +81.5 mm.
Its widest radius is 7.5 mm. The proxy omits the individual ribs.
The initial poses were settled under gravity with these shapes. At rest,
some visible vertices extend up to 0.56 mm into the bin material. Treat
submillimetre visual clearances as approximate.

For the matching Scenario, camera setup and model paths, see the
[ManyForge marker picking guide](https://github.com/pastoriomarco/manyforge/blob/main/docs/operations/ISAAC_LITE6_PINCOPEN_BIN_PICKING.md).

## Vary the starting pile

From this directory run `python3 make_pile.py --seed 42` with standard Python 3.
Open the resulting `drop_42.usda` beside the original root. This layer inherits
the full scene and replaces only the 119 initial marker poses. Existing files
are never overwritten. The markers start in two rows per layer with random
lateral offsets, orientations and colour order. Let gravity settle them
before observation. Check for escaped parts and motion before starting a pick.
Use perception for a changed pile. The fixed-pose test only fits the reference
layer. A seed reproduces starting poses, and the final poses can vary with
the physics runtime. Record settled poses when comparing algorithms.

## Licence scope

The BSD-3-Clause terms in `LICENSE.txt` cover the original root scene,
reference pile, this guide and the variation script. The referenced robot,
PincOpen assembly, marker assets and imported graphs retain their own terms.
