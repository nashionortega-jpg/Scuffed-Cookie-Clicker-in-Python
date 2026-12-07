import ursina as u
import cookie as ck  # type: ignore

class Cps_Upg(u.Button):
    def __init__(self, name: str, cost: int, gain: float, **kwargs):
        self.upgrade_name = name  # Avoid overwriting Entity.name
        self.cost = cost
        self.gain = gain
        self.amount = 0

        super().__init__(
            text=f"{self.upgrade_name} ({self.amount})\nCost: {self.cost}",
            scale=(0.35, 0.1),
            visible=False,
            **kwargs
        )

    def update(self):
        # Unlock button permanently once player reaches the initial cost
        if not self.visible and ck.cookie.amount >= self.cost:
            self.visible = True

        # Visual feedback: dim button when player can't afford the next level
        if self.visible:
            if ck.cookie.amount >= self.cost:
                self.color = u.color.azure
            else:
                self.color = u.color.dark_gray

    def on_click(self):
        if ck.cookie.amount >= self.cost:
            ck.cookie.amount -= self.cost
            ck.cookie.cookies_per_sec += self.gain
            self.amount += 1
            self.cost = int(self.cost * 1.15)
            self.text = f"{self.upgrade_name} ({self.amount})\nCost: {self.cost}"

grandma_cookies = Cps_Upg(
    name="Grandma's Cookies",
    cost=25,
    gain=1,  # Set back to 100000 if you're testing!
    position=(-0.6, 0.2)
)
