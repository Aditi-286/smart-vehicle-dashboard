Vehicle Dashboard App using Kivy

A simple and interactive Vehicle Dashboard Application built using Python and Kivy. This project simulates real-time vehicle information such as speed, fuel level, and battery status with automatic and manual updates.

Features
Real-time speed display
Fuel level monitoring
Battery status tracking
Automatic data updates every 3 seconds
Manual update button
User-friendly graphical interface
Randomized live vehicle data simulation
Technologies Used
Python
Kivy Framework
Project Structure
Vehicle-Dashboard-App/
│
├── main.py
└── README.md
Installation

Install Kivy using pip:

pip install kivy
Run the Project

Execute the following command:

python main.py
How It Works

The application creates a dashboard interface using Kivy widgets:

Label widgets display vehicle information
Button widget updates vehicle data manually
Clock.schedule_interval() automatically refreshes data every 3 seconds
Random values simulate live vehicle conditions
Output

The dashboard displays:

Vehicle Speed (km/h)
Fuel Percentage
Battery Percentage

Values update dynamically both automatically and when the user clicks the update button.

Learning Objectives

This project helps beginners understand:

GUI development using Kivy
Event handling in Python
Layout management
Real-time UI updates
Working with timers and scheduling functions
Future Improvements
Add temperature monitoring
Add RPM meter
Add graphical speedometer
Store vehicle history data
Connect with real vehicle APIs or IoT sensors

Author
Aditi
