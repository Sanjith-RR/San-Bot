import psutil
import datetime


def get_system_info() -> str:
    """Return current time, date, battery, CPU and RAM usage."""
    now     = datetime.datetime.now()
    battery = psutil.sensors_battery()
    bat_str = f"{battery.percent:.0f}% ({'charging' if battery.power_plugged else 'on battery'})" \
              if battery else "N/A"
    cpu     = psutil.cpu_percent(interval=0.5)
    ram     = psutil.virtual_memory()

    return (
        f"Time: {now.strftime('%I:%M %p')} | Date: {now.strftime('%A, %B %d %Y')} | "
        f"Battery: {bat_str} | CPU: {cpu}% | RAM: {ram.percent}% used "
        f"({ram.used // (1024**3):.1f} / {ram.total // (1024**3):.1f} GB)"
    )
