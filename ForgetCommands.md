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

# How X11 WORKS:
┌─────────────────────┐       ┌─────────────────────┐
│   Приложение (Xeyes)|       │   Оконный менеджер  │
│(рисует в свой буфер)│       │        (i3)         │
└──────────┬──────────┘       │ (управляет окнами)  │
           │                  └──────────┬──────────┘
           │ (готовый буфер)             │ (запросы на изменение)
           ▼                             ▼
┌─────────────────────────────────────────────────────────┐
│                    X-сервер (Xorg)                      │
│  (принимает буферы, хранит состояние, но НЕ рисует окна)│
└───────────────────────────┬─────────────────────────────┘
                            │ (буферы всех окон)
                            ▼
              ┌──────────────────────────┐
              │    Композитор (picom)    │
              │                          │
              │  1. Забирает буферы окон │
              │  2. Применяет эффекты    │
              │     (тени, прозрачность) │
              │  3. Синхронизируется с   │
              │     VSync монитора       │
              │  4. Формирует итоговый   │
              │     кадр                 │
              └────────────┬─────────────┘
                           │ (итоговый кадр)
                           ▼
              ┌──────────────────────────┐
              │      Экран / Монитор     │
              │  (плавное, синхронное    │
              │      обновление)         │
              └──────────────────────────┘
    
# Where to put new fonts:
    /usr/share/fonts...

# update fonts libraries
    fc-cache -f -v

# View all processes:
    ps -aux