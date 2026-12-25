# Chéche

A keyboard based quick search application designed for Linux.


## Overview

If you are looking for a quick search application inspired by macOS, `Chéche` provides a minimal quick search that allows for you to find all applications with custom keyboard shortcuts.

## Features

### Quick search

To prompt the `Chéche` search, use `alt` + `space`. This allows you to search for any application in your computer. 


![Quick Search](screenshots/quick-search.png)

### Keyboard Navigation

Using quick search, you can Navigate between applications using the `Up Arrow` and `Down Arrow` keys. You can also use `Enter` to open the selected application.


![Keyboard Navigation](screenshots/keyboard-navigation.png)

### Window Switching

Somethig unqiue to `Chéche` is that you can see the windows that are currently running before you begin to search for specified applications. This allows for quick navigation between windows that are already running.


![Window Switching](screenshots/window-switching.png)

### Adaptive Interface
When no applications are running and no search result exist, the launcher collapses into a standlone search bar.


![Adaptive Interface](screenshots/adaptive-interface.png)

## Dependencies 

Chéche requires the following:

- Python 3.9 or newer
- GTK 3
- PyGObject
- wmctrl
- X11 desktop session

On Ubuntu and Debian-based distrubutions, install the required packes using:
```bash
sudo apt install python3-gi gir1.2-gtk-3.0 wmctrl
```

`JetBrainsMono Nerd Font` is recommended for the intended appearence but is not required.

Disclaimer:

Chéche has only been tested on Ubuntu 24.04 with GNOME runnning on X11. If you are running a different OS, take nessacry percautions before implemenation as it may not work as intended if you do not. Other Linux based distrubtions will be tested soon.

## Installation

Ensure all required dependencies are isntalled before proceeding.

### Clone the Repository

```bash
git clone https://github.com/re1tub/cheche.git
cd cheche
```
### Install Chéche

Install the executable into your local binary directory. This does not require admistraive privleges.

```bash
mkdir -p ~/.local/bin
install -m 755 cheche.py ~/.local/bin/cheche
```
### Launch Chéche

```bash
cheche
```

*NOTE*: If the command is not recognized, ensure that `~/.local/bin` is included in your PATH.

```bash
export PATH="$HOME/.local/bin:$PATH"
```

### Configure keyboard shortcut

In GNOME, navigate to:

Settings > Keyboard > View and Customize Shortcuts > Custom Shortcuts

Create a custom shortcut, the following is recommened:

![Configure Keyboard Shortcut](screenshots/shortcut-configuration.png)

*NOTE*: If you intend you use Alt + Space, you may need check and make sure that `alt` + `space` is not already assigned to a system shortcut(i.e. Gnome). If those keys are already assigned, disable or ressagin the existing binding so something else, I recommend `super` + `space`.

## Uninstall Chéche

To remove Chéche, run:

```bash
rm ~/.local/bin/cheche
```

Remove the associtated keyboard shortcuts from your enviorment settings.

## Keyboard Shortcuts

- `Down Arrow` Go down the list of avaiable  applications

- `Up Arrow` Go up the list of avaible applications

- `Enter` Open the application you are hovering

## Customization

For customization, users can modfiy the CSS inside of the `apply_theme()` function in `cheche.py`.

**Change background**
The default is 0.95, if you want to adjust the windows transperncy, you can change it.

**Border Color**
If you want to change the application's window outline, you can change the hex color code

**Border Radius**
To change the roundedness of the corners toy can adjust the current `12px` to a different value.

**Font**
The default font is JetBrainsMono Nerd Font, you can implement a different font.

**Selection Color**
The default color for selected applications is `#222c42`, you can change the selection color to any hex color code.

**Window Width**
The default width is `550px`, you can change this as well to adjust the width of the launcher. 

## Roadmap

v1.0.0 -- Current Version
- [x] Application Search
- [x] Window Switching
- [x] Keyboard Navigation
- [x] Dynamic Window Sizing
- [x] Customizable Apperance

v1.1.0 -- Vim-Inspired Navigation ( Currently in development)
- [ ] `j` and `k` navigation
- [ ] `/` to focus search
- [ ] `gg` and `G` navigation
- [ ] `esc` exit focus search mode

Future Considerations
- [ ] External configuration file
- [ ] Fuzzy searching
- [ ] Wayland compatiblity
- [ ] Application usage ranking  

## License 

Chéche is licensed under the [MIT License](LICENSE).
