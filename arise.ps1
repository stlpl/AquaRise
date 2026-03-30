param (
    [Parameter(Mandatory=$true)]
    [ValidateSet("walk", "water")]
    [string]$Type
)

Import-Module BurntToast

# Get the directory where this script is located
$scriptDir = $PSScriptRoot
$iconPath = Join-Path $scriptDir "icon.png"
$soundPath = Join-Path $scriptDir "sound.wav"

# Set message based on parameter
if ($Type -eq "walk") {
    $title = "AquaRise - Time to Walk!"
    $msg = "Time to leave your desk and walk for 5 minutes!"
} else {
    $title = "AquaRise - Time to Hydrate!"
    $msg = "Time to drink some water!"
}

# Play custom .wav sound asynchronously
if (Test-Path $soundPath) {
    $player = New-Object System.Media.SoundPlayer $soundPath
    $player.Play()
}

# Send the toast notification (using -Silent to mute the default Windows chime)
if (Test-Path $iconPath) {
    New-BurntToastNotification -Text $title, $msg -AppLogo $iconPath -Silent
} else {
    New-BurntToastNotification -Text $title, $msg -Silent
}