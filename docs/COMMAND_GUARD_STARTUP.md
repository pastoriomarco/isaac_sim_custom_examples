# Isaac arm guard startup settings

Each selected scene has a native Kit TOML under `config/command_guard/`.
The existing ManyForge Isaac operator receives its absolute path through
`--guard-startup-config` and passes it to Kit as `--merge-config=<file>`, with
the existing ManyForge extension directory and command-guard extension loaded.
Omitting that input preserves the existing startup path. Loading an extension
does not enable its writer: both its default and these files keep
`enabled = false`. No process owner, custom parser or automatic scene selection
is added. NVIDIA documents the native merge mechanism in its
[Kit kernel command-line reference](https://docs.omniverse.nvidia.com/kit/docs/carbonite/latest/docs/Kernel/CommandLineOptions.html).

The scene owns `articulation_prim_path`, `joint_names` in JTC order,
`command_topic` and `max_command_age_ns`. The age is deliberately absent
here; the live laptop/Orin route measurement and maintainer selection must
provide it before enabling. Missing age refuses enabled guard startup.
The host Isaac lane profile retains the same command topic, passed by Manager
to ROS bringup. The authorization and status topics derive from that value as
`/authorization` and `/guard_status` suffixes; do not configure competing values.
For another component namespace, author its explicit command topic in both
places. These four assets select one addressed arm each; they do not advertise
multi-arm writer qualification.

The Lite6 and trocar prims follow the selected scenes' arm graph targets;
the UR prim follows the composed arm-controller target retained in the reviewed
UR light/full scene evidence. Joint lists match the existing selected JTC YAMLs:
Lite6 `joint1` through `joint6`, UR `shoulder_pan_joint`, `shoulder_lift_joint`,
`elbow_joint`, `wrist_1_joint`, `wrist_2_joint`, `wrist_3_joint`. The gripper DOFs
are excluded and their graph remains independent. The guard publishes these
names as an ordered JSON array in DiagnosticStatus `joint_names`; the host
requires exact equality with JTC `ReadLaneFacts().joint_names` before accepting
authorization confirmation or motion. Invalid, missing or mismatching names
block motion with a diagnostic.

These settings do not choose an age, enable a live writer, prove SDK readiness,
apply a stage or start a simulator. The isolated authored arm-writer cutover
must be integrated first. Startup remains guard closed, actual feedback,
JTC active and measured HOLD, host Time authorization, then exact-T Open with
matching names. A trip stops applying commands; the last position target
persists. This is not physical rest.

Isaac URDF initial values are not generated from the scene-start pose. Authored
scene poses remain unchanged. JTC holds at actual Isaac feedback, and
pre-authorization seed publications never authorize this writer. Offline mock
still gets its initial positions from the retained deployment configuration;
that generation is not owned by these scene assets.

Actual Kit loading of the native merge and live guard/host behavior remain
integration gates. The source decision uses NVIDIA's current documentation;
no Kit process has been launched as evidence for these settings.
