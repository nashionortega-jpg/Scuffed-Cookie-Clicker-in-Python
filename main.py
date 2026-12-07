import ursina as u

app = u.Ursina()

u.window.color = u.color.black

u.mouse.locked = False
u.mouse.visible = True


from cookie import cookie # type: ignore
import variable_displayers #type: ignore
import upgrades #type: ignore

var_disp = variable_displayers.VariableDisplay()

app.run()