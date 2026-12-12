# Desktop reminder

Install with `python -m pip install plyer`. From a graphical desktop, run `python notification.py "Review notes" --after 60 --title Study` to send a notification in one minute. Leave the terminal open until delivery. Press Ctrl+C to cancel. Without --after the message is immediate. Desktop notification permissions are required.

On desktops without a supported native provider, the app can display a Tkinter window instead. Dismiss it manually or wait ten seconds. A graphical display is required.
