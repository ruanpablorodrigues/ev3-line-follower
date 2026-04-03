#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from util import center_steering, max_steering_angle




ev3 = EV3Brick()

# Initialize the motors.
rear_motor  = Motor(Port.B, Direction.CLOCKWISE, [12, 21])
# Front motor is used for steering. It have a limited angle of rotation, so it will be controlled by setting the angle instead of speed. 
front_motor = Motor(Port.C, Direction.CLOCKWISE, [21, 12, 21])

# Center the steering, get the max angles limits and set a both direction steering limit to avoid stalling the motor.
center_steering(ev3, front_motor)
MAX_RIGHT_ANGLE, MAX_LEFT_ANGLE = max_steering_angle(ev3, front_motor, 5)
STEERING_LIMIT = min(abs(MAX_LEFT_ANGLE), abs(MAX_RIGHT_ANGLE))

# Initialize the color sensor.
left_color_sensor  = ColorSensor(Port.S1)
right_color_sensor = ColorSensor(Port.S4)

# Datalog
motor_datalog = DataLog('error', 'integral', 'derivative', 'turn_rate', 'turn_angle', name='motor_speedlog')

# Define the colors. Not necessary with two relfection sensors
#WHITE = define_color_advanced(ev3, left_color_sensor)
#BLACK = define_color_advanced(ev3, left_color_sensor)

# Set motors speeds
REAR_SPEED  = 200
FRONT_SPEED = 500

# PID factors
KP = 1.0	# Proportional gain
KI = 0.008	# Integral gain
KD = 0.01	# Derivative gain

error		   = 0
integral	   = 0
previous_error = 0

# Limit the steering angle within the defined limits
clamp = lambda value, low, high: max(low, min(high, value))




# Follow Line
while True:
	rear_motor.run(REAR_SPEED)
	
	error		= left_color_sensor.reflection() - right_color_sensor.reflection()
	integral   += error
	derivative	= error - previous_error
	
	turn_rate  = ((KP * error) + (KI * integral) + (KD * derivative))
	turn_angle = clamp(turn_rate, -STEERING_LIMIT, STEERING_LIMIT)

	# Convert the PID output into a steering target for the front axle.
	front_motor.run_target(FRONT_SPEED, turn_angle, then=Stop.HOLD, wait=False)
	
	motor_datalog.log(error, integral, derivative, turn_rate, turn_angle)
	
	previous_error = error
	wait(10)
	
	
	
