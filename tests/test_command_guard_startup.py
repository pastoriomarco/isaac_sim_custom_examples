from pathlib import Path
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ROOT / "config/command_guard"


class CommandGuardStartupTest(unittest.TestCase):
    def test_each_scene_has_explicit_disabled_native_settings_without_age_default(self):
        expected = {
            "lite6_grf_ros2", "test_scene_realsense_foundationpose_trocar",
            "isaac_manipulator_scene_light", "isaac_manipulator_scene",
        }
        self.assertEqual({path.stem for path in SETTINGS.glob("*.toml")}, expected)
        for scene in expected:
            with self.subTest(scene=scene):
                config = tomllib.loads((SETTINGS / f"{scene}.toml").read_text())
                values = config["exts"]["manyforge.isaac.command_guard"]
                self.assertIs(values["enabled"], False)
                self.assertEqual(set(values), {
                    "enabled", "articulation_prim_path", "joint_names", "command_topic"})
                self.assertEqual(values["command_topic"], "/isaac_joint_commands")
                self.assertNotIn("max_command_age_ns", values)
                self.assertNotIn("settings", config)  # Native merge is a settings tree.

    def test_articulation_targets_and_jtc_order_exclude_gripper_dofs(self):
        uf_names = [f"joint{index}" for index in range(1, 7)]
        ur_names = ["shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint",
                    "wrist_1_joint", "wrist_2_joint", "wrist_3_joint"]
        expected = {
            "lite6_grf_ros2": ("/UF_ROBOT/root_joint", uf_names),
            "test_scene_realsense_foundationpose_trocar": ("/World/lite6_grf_ros2/root_joint", uf_names),
            "isaac_manipulator_scene_light": (
                "/World/ur10e_robotiq2f_140_ROS/ur10e_robotiq2f_140/root_joint", ur_names),
            "isaac_manipulator_scene": (
                "/World/ur10e_robotiq2f_140_ROS/ur10e_robotiq2f_140/root_joint", ur_names),
        }
        for scene, (prim, names) in expected.items():
            with self.subTest(scene=scene):
                values = tomllib.loads((SETTINGS / f"{scene}.toml").read_text())["exts"][
                    "manyforge.isaac.command_guard"]
                self.assertEqual(values["articulation_prim_path"], prim)
                self.assertEqual(values["joint_names"], names)
                self.assertEqual(len(set(values["joint_names"])), len(names))


if __name__ == "__main__":
    unittest.main()
