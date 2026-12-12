"""One-shot desktop reminder."""
import argparse
import time


def remind(message, seconds, title, notify, sleep=time.sleep):
    if seconds < 0 or not message.strip():
        raise ValueError("Provide a nonempty message and a nonnegative delay.")
    sleep(seconds)
    notify(title=title, message=message, timeout=10)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message", help="Reminder text")
    parser.add_argument("--after", type=int, default=0, help="Seconds to wait")
    parser.add_argument("--title", default="Reminder")
    args = parser.parse_args()
    try:
        from plyer import notification
        remind(args.message, args.after, args.title, notification.notify)
    except (ImportError, ValueError, NotImplementedError, OSError) as exc:
        parser.error(str(exc))
    except KeyboardInterrupt:
        print("Reminder cancelled.")
