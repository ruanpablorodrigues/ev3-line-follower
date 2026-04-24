from pybricks.hubs import EV3Brick
from pybricks.parameters import Stop, Button
from pybricks.tools import wait

DUTY_LIMIT = 40

# Define a color by taking multiple samples and calculating the average reflection value.
def define_color(ev3, color_sensor, sample_count=100, sample_wait_ms=50):
	ev3.screen.print("Place sensor on color.\nPress any button")
	while not any(ev3.buttons.pressed()):
		pass
	wait(1000)
	ev3.screen.clear()
	color_values = []
	for _ in range(sample_count):
		color_values.append(color_sensor.reflection())
		wait(sample_wait_ms)
	average_color = sum(color_values) / len(color_values)
	ev3.speaker.beep()
	ev3.screen.print("Average:", average_color, "\nPress any button")
	while not any(ev3.buttons.pressed()):
		pass
	ev3.screen.clear()
	return average_color

# Define the obstacle turn side. Return 1 for right, -1 for left
def define_obstacle_turn_side(ev3):
	ev3.screen.print("Select obstacle\nturn side. Press\nleft or right button")
	while True:
		if Button.LEFT in ev3.buttons.pressed():
			ev3.screen.clear()
			return -1
		elif Button.RIGHT in ev3.buttons.pressed():
			ev3.screen.clear()
			return 1
	
