# AquaRise

A lightweight, native Windows utility designed to promote healthier work habits. AquaRise utilizes Windows Task Scheduler and PowerShell to send seamless, system-native toast notifications reminding you to stay hydrated and take regular screen breaks, consuming **zero background resources** while you work.

## Features

* **Zero Background Processing:** Relies entirely on Windows Task Scheduler, meaning no background loops, no wasted CPU cycles, and no command prompt windows.
* **Dual Schedules:** 
  * **Hydration Reminders:** Triggers every 20 minutes (from 9:00 AM to 6:30 PM).
  * **Walk Reminders:** Triggers exactly at the top of the hour (from 10:00 AM to 6:00 PM).
* **Native Windows Integration:** Utilizes the `BurntToast` PowerShell module for a modern, native Windows 10/11 notification experience.
* **Customizable Media:** Supports a custom `.png` icon and asynchronously plays a `.wav` alert sound.

## Prerequisites

* **Operating System:** Windows 10 or Windows 11
* **PowerShell:** PowerShell 7+ recommended.
* **Modules:** The `BurntToast` PowerShell module.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/AquaRise.git
   ```
    Navigate into the project directory:
    ```bash
   cd AquaRise
    ```

2.  **Install the required PowerShell module:**
    Open PowerShell and run the following command to install `BurntToast` for your current user:

    ```powershell
    Install-Module -Name BurntToast -Scope CurrentUser
    ```

3.  **Add your media assets:**

      * Place a custom icon named `icon.png` in the root directory. *(Recommended: Use a light-colored icon for better visibility in Windows Dark Mode).*
      * Place a short alert sound named `sound.wav` in the root directory.

4.  **Configure Windows Task Scheduler:**
    AquaRise relies on Task Scheduler to run. Set up two separate tasks using the `pwsh` (PowerShell Core) executable:

      * **The Water Task:**

          * **Trigger:** Daily at 09:00 AM, repeating every 20 minutes for a duration of 10 hours.
          * **Action:** Start a program
          * **Program:** `pwsh`
          * **Arguments:** `-WindowStyle Hidden -File "C:\Users\tasne\Work\AquaRise\arise.ps1" -Type water`

      * **The Walk Task:**

          * **Trigger:** Daily at 10:00 AM, repeating every 1 hour for a duration of 8 hours.
          * **Action:** Start a program
          * **Program:** `pwsh`
          * **Arguments:** `-WindowStyle Hidden -File "C:\Users\tasne\Work\AquaRise\arise.ps1" -Type walk`

    *(Note: Ensure "Start the task only if the computer is on AC power" is unchecked in the Conditions tab for both tasks so they run on laptop battery).*

## Project Structure

```text
AquaRise/
│
├── arise.ps1          # The execution script handling notification logic
├── icon.png           # Custom notification icon (user provided)
├── sound.wav          # Custom notification alert sound (user provided)
└── README.md          # Project documentation
```

## Usage

Once your tasks are scheduled, you never need to manually launch AquaRise. Windows will automatically wake up the script precisely at the scheduled times, fire the customized native notification alongside your chosen audio, and immediately close the process.