"""One-shot desktop reminder."""
import argparse
import time


def remind(message, seconds, title, notify, sleep=time.sleep):
    if seconds < 0 or not message.strip():
        raise ValueError("Provide a nonempty message and a nonnegative delay.")
    sleep(seconds)
    notify(title=title, message=message, timeout=10)


def show_reminder(title, message, timeout):
    try:
        from plyer import notification
        notification.notify(title=title, message=message, timeout=timeout)
        return
    except (ImportError, NotImplementedError, OSError):
        pass

    try:
        import tkinter as tk
    except ImportError as exc:
        raise RuntimeError("Install a desktop notification provider or Tkinter.") from exc
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        raise RuntimeError("A graphical desktop is required to display the reminder.") from exc
    root.title(title)
    tk.Label(root, text=message, wraplength=340, padx=24, pady=18).pack()
    tk.Button(root, text="Dismiss", command=root.destroy).pack(pady=10)
    root.after(timeout * 1000, root.destroy)
    root.mainloop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", help="Reminder text")
    parser.add_argument("--after", type=int, default=0, help="Seconds to wait")
    parser.add_argument("--title", default="Reminder")
    args = parser.parse_args()
    try:
        remind(args.message, args.after, args.title, show_reminder)
    except (RuntimeError, ValueError, OSError) as exc:
        parser.error(str(exc))
    except KeyboardInterrupt:
        print("Reminder cancelled.")

