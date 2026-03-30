import time
import os
import winsound
from datetime import datetime
from winotify import Notification, audio

# Get absolute paths for assets
script_dir = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(script_dir, "icon.png")
sound_path = os.path.join(script_dir, "sound.wav")

def send_alert(alert_type):
    # Customize the message based on the alert type
    if alert_type == "walk":
        title = "AquaRise - Time to Walk!"
        msg = "Time to leave your desk and walk for 5 minutes!"
    else:
        title = "AquaRise - Time to Hydrate!"
        msg = "Time to drink some water!"
        
    # Set up the notification (no buttons this time)
    toast = Notification(
        app_id="AquaRise",
        title=title,
        msg=msg,
        icon=icon_path if os.path.exists(icon_path) else None,
        duration="long"
    )
    
    # Mute the default Windows chime 
    toast.set_audio(audio.Silent, loop=False)
    
    # Play the custom .wav file asynchronously
    if os.path.exists(sound_path):
        winsound.PlaySound(sound_path, winsound.SND_ASYNC)
        
    toast.show()

def main():
    while True:
        now = datetime.now()
        hour = now.hour
        minute = now.minute
        
        # 1. Check Walk Schedule: 10:00 AM to 6:00 PM (18:00) at minute 0
        trigger_walk = (10 <= hour <= 18) and minute == 0
        
        # 2. Check Water Schedule: 9:00 AM to 6:30 PM (18:30) every 20 mins
        trigger_water = False
        if 9 <= hour < 18 and minute in (0, 20, 40):
            trigger_water = True
        elif hour == 18 and minute in (0, 20):  # Covers 18:00 and 18:20
            trigger_water = True
            
        # 3. Fire Notifications
        if trigger_walk and trigger_water:
            send_alert("walk")
            time.sleep(2)  # Short pause so Windows processes both notifications
            send_alert("water")
            time.sleep(65) # Sleep to avoid double-triggering in the same minute
            
        elif trigger_walk:
            send_alert("walk")
            time.sleep(65)
            
        elif trigger_water:
            send_alert("water")
            time.sleep(65)
            
        else:
            # Sleep until the start of the next minute to save CPU cycles
            time.sleep(60 - now.second)

if __name__ == "__main__":
    main()