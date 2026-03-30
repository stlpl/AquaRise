# AquaRise

A lightweight, background Python utility for Windows designed to promote healthier work habits. AquaRise runs silently during your workday, sending native Windows toast notifications to remind you to stay hydrated and take regular screen breaks.

## Features

* **Dual Schedules:** 
  * **Hydration Reminders:** Triggers every 20 minutes (from 9:00 AM to 6:30 PM).
  * **Walk Reminders:** Triggers exactly at the top of the hour (from 10:00 AM to 6:00 PM).
* **Smart Overlap Handling:** When both reminders land on the same minute, AquaRise neatly queues them so you don't miss either alert.
* **Native Windows Integration:** Utilizes modern Windows toast notifications for a seamless, system-native appearance.
* **Customizable Media:** Supports a custom `.png` icon and a `.wav` alert sound.
* **Stealth Execution:** Runs entirely in the background using the `.pyw` extension, keeping your taskbar and screen completely free of console windows.

## Prerequisites

* **Operating System:** Windows 10 or Windows 11
* **Python:** Python 3.x installed and added to your system PATH.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <https://github.com/stlpl/aquarise.git>
   cd AquaRise
   ```

2.  **Install the required dependencies:**
    Since a `requirements.txt` is provided, you can quickly install the necessary libraries:

    ```bash
    pip install -r requirements.txt
    ```

3.  **Add your media assets:**

      * Place a custom icon named `icon.png` in the root directory. *(Recommended: Use a light-colored icon for better visibility in Windows Dark Mode).*
      * Place a short alert sound named `sound.wav` in the root directory.

4.  **Configure to run on Startup:**
    To ensure AquaRise runs automatically when you turn on your PC:

      * Press `Win + R`, type `shell:startup`, and press **Enter**.
      * Right-click inside the folder and select **New \> Shortcut**.
      * Browse to the `arise.pyw` file in your repository folder (`c:/Users/tasne/Work/AquaRise/arise.pyw`), select it, and complete the shortcut wizard.

## Project Structure

```text
AquaRise/
│
├── .gitignore         # Git ignore rules for Python
├── arise.pyw          # The main background loop and notification trigger
├── icon.png           # Custom notification icon (user provided)
├── sound.wav          # Custom notification alert sound (user provided)
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## Usage

Once launched, `arise.pyw` runs silently in the background. It calculates the time until the next scheduled alert and sleeps to minimize CPU usage.

Throughout your designated working hours, it will fire off the appropriate notifications. Because it relies on native Windows APIs, the alerts will quietly dismiss themselves and won't interrupt your workflow or steal focus from your active windows.