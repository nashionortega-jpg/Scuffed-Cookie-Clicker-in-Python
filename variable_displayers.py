import ursina as u
import cookie  # type: ignore

class VariableDisplay(u.Entity):
    def __init__(self):
        super().__init__()
        self.cps_count = u.Text(text="Cookies / Second: 0", position=(0, -0.4), origin=(0, 0), scale=1.5, color=u.color.white, z=-1)
        self.cookie_display = u.Text(text="Cookies: 0", position=(0, 0.4), origin=(0, 0), scale=2, color=u.color.white, z=-1)

    def update(self):
        self.cps_count.text = f"Cookies / Second: {cookie.cookie.cookies_per_sec:g}"
        self.cookie_display.text = f"Cookies: {int(cookie.cookie.amount)}"
