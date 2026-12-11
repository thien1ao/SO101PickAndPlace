import mujoco
import mujoco.viewer

m = mujoco.MjModel.from_xml_path("assets/so101/scene.xml")
d = mujoco.MjData(m)
mujoco.mj_resetDataKeyframe(m, d, 0)  # поза "home"
mujoco.viewer.launch(m, d)