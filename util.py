from pybricks.hubs import EV3Brick
from pybricks.ev3devices import ColorSensor
from pybricks.parameters import Port, Button, Stop
from pybricks.tools import wait

DUTY_LIMIT = 40




def center_steering(ev3, steering_motor):
	# Max angle to the right
	steering_motor.run_until_stalled(1000, then=Stop.HOLD, duty_limit=DUTY_LIMIT)
	wait(10)
	MAX_RIGHT_ANGLE = steering_motor.angle()
	
	# Max angle to the left
	steering_motor.run_until_stalled(-1000, then=Stop.HOLD, duty_limit=DUTY_LIMIT)
	wait(10)
	MAX_LEFT_ANGLE = steering_motor.angle()
	
	# The center position is the average of the two angles
	steering_motor.run_target(1000, ((MAX_RIGHT_ANGLE + MAX_LEFT_ANGLE) / 2), wait=True)
	wait(10)
	
	steering_motor.reset_angle(0)

def max_steering_angle(ev3, steering_motor, margin_error=0):
	# Max angle to the right
	steering_motor.run_until_stalled(1000, then=Stop.HOLD, duty_limit=DUTY_LIMIT)
	wait(10)
	MAX_RIGHT_ANGLE = steering_motor.angle()
	
	# Max angle to the left
	steering_motor.run_until_stalled(-1000, then=Stop.HOLD, duty_limit=DUTY_LIMIT)
	wait(10)
	MAX_LEFT_ANGLE = steering_motor.angle()
	
	return MAX_RIGHT_ANGLE - margin_error, MAX_LEFT_ANGLE + margin_error




def define_color(ev3, color_sensor):
	while not any(ev3.button.pressed()):
		continue
	wait(1000)
	
	color = color_sensor.reflection()
	ev3.speaker.beep()
	ev3.screen.print("Color:", color)
	
	return color

def define_color_advanced(ev3, color_sensor):
	while not any(ev3.button.pressed()):
		continue
	wait(1000)
	
	color_values = []
	for i in range(100):
		color_values.append(color_sensor.reflection())
		wait(50)
	average_color = sum(color_values) / len(color_values)
	ev3.speaker.beep()
	ev3.screen.print("Average Color:", average_color)
	
	return average_color