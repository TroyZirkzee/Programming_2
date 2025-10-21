"""
Basic Kivy test code
Estimate: 15 minutes
Actual: -- minutes

This program displays a GUI window using Kivy.
It will show a button and a label (declared in the .kv file).
"""

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
import sys


class CheckSetupApp(App):
    """Main application class."""
    pass  # GUI layout is handled by the .kv file


class MainBoxLayout(BoxLayout):
    """Root widget defined in the .kv file."""
    pass


if __name__ == '__main__':
    # In PyCharm, right-click here and choose 'Run check_setup'
    print("Python version information:", sys.version)
    CheckSetupApp().run()
