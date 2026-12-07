import ursina as u

class Cookie(u.Sprite):
    def __init__(self, amount: float = 0, click_multiplier: float = 1.0, cookies_per_sec: int = 1, **kwargs):
        super().__init__(**kwargs)
        self.amount = amount
        self.click_multiplier = click_multiplier
        self.cookies_per_sec = cookies_per_sec
        self.base_scale = self.scale

    def on_click(self):
        self.amount += 1 * self.click_multiplier
        self.animate_scale(self.base_scale * 0.85, duration=0.05)
        self.animate_scale(self.base_scale, duration=0.05, delay=0.05)

    def update(self):
        if self.cookies_per_sec > 0:
            self.amount += self.cookies_per_sec * u.time.dt

cookie = Cookie(
    texture="assets/textures/cookie",
    collider="box",
    position=(0, 0),
    scale=1
)
