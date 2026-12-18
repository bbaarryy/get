## Decode-encode files:
### check encoding:

# check encoding:
    # may cause errors
    file -i <yourfile>.txt

    # more correct
    enca -L ru <yourfile>.txt

# decode:
    iconv -f CP1251 -t UTF-8 <currentFile>.txt > <new_file>.txt

## Split .flac file with .cue file
    check, that flac is installed!!
    sudo apt install flac
    !check about ` symbols in .cue file
    
    shnsplit -f file.cue -t %n-%t -o flac file.flac

## Get display resolution 
    xrandr --current | grep primary

# Record screen
    kooha

# Snowflakes
    ~/Downloads/Snowhush-x86_64.AppImage

# Non-killing programm (from terminal)
    setsid ... 2>/dev/null &

# Sounds on Hyprland
    /usr/share/sounds/freedesktop/stereo
    