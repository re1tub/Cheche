#!/usr/bin/python3

import subprocess
import sys
import gi

gi.require_version("Gio", "2.0")
gi.require_version("Gtk", "3.0")

from gi.repository import Gio, Gtk, Gdk

apps = [app for app in Gio.AppInfo.get_all()
        if app.should_show()]

running = []
inactive = []
matched = set()

aliases = {
    "gnome-control-center": "org.gnome.settings",
}

def normalize(value):
    return (value or "").lower().removesuffix(".desktop")

def find_app(wm_class):
    classes = wm_class.lower().split(".")
    keys = set(classes + [wm_class.lower()])

    for key in list(keys):
        if key in aliases:
            keys.add(aliases[key])

    for app in apps:
        identifiers = {
            normalize(app.get_id()),
            normalize(app.get_name()),
            normalize(app.get_executable()),
        }

        if isinstance(app, Gio.DesktopAppInfo):
            identifiers.add(
                normalize(app.get_startup_wm_class())
            )

        if keys & identifiers:
            return app

    return None

windows = subprocess.check_output(
    ["wmctrl", "-lx"], text=True
)

for line in windows.splitlines():
    parts = line.split(None, 4)

    if len(parts) < 5:
        continue

    wid, workspace, wm_class, host, title = parts

    if wm_class.lower() == "gjs.gjs":
        continue

    app = find_app(wm_class)
    key = app.get_id() if app else wm_class.lower()

    if key in matched:
        continue

    matched.add(key)

    running.append({
        "name": app.get_display_name() if app else wm_class.split(".")[-1],
        "icon": app.get_icon() if app else None,
        "window": wid,
        "app": app,
    })

for app in apps:
    if app.get_id() in matched:
        continue

    inactive.append({
        "name": app.get_display_name(),
        "icon": app.get_icon(),
        "window": None,
        "app": app,
    })

inactive.sort(key=lambda item: item["name"].lower())
entries = running + inactive

class Launcher(Gtk.Window):
    def __init__(self):
        super().__init__()

        self.set_decorated(False)
        self.set_resizable(False)
        self.set_default_size(550, -1)
        self.set_position(Gtk.WindowPosition.CENTER)
        self.set_keep_above(True)
        self.set_skip_taskbar_hint(True)
        self.set_name("launcher")

        screen = self.get_screen()
        visual = screen.get_rgba_visual()

        if visual:
            self.set_visual(visual)

        self.box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12
        )
        self.box.set_border_width(16)
        self.add(self.box)

        self.search = Gtk.Entry()
        self.search.set_icon_from_icon_name(
            Gtk.EntryIconPosition.PRIMARY,
            "system-search-symbolic"
        )

        self.placeholder = Gtk.Label(
            label="Search applications..."
        )   
        self.placeholder.set_name("search-placeholder")
        self.placeholder.set_halign(Gtk.Align.START)
        self.placeholder.set_valign(Gtk.Align.CENTER)
        self.placeholder.set_margin_start(34)
        self.placeholder.set_no_show_all(True)
        self.placeholder.show()

        overlay = Gtk.Overlay()
        overlay.add(self.search)
        overlay.add_overlay(self.placeholder)
        overlay.set_overlay_pass_through(
            self.placeholder, True
        )

        self.search.connect(
            "changed",
            lambda entry: self.placeholder.set_visible(
                 not entry.get_text()
            )   
        )

        self.search.connect("changed", self.refresh)
        self.search.connect("activate", self.activate_selected)
        self.box.pack_start(overlay, False, False, 0)
        
        self.results = Gtk.ListBox()
        self.results.set_no_show_all(True)
        self.results.connect("row-activated", self.launch)
        self.box.pack_start(self.results, False, False, 0)

        self.connect("key-press-event", self.key_pressed)
        self.connect("destroy", Gtk.main_quit)

        self.apply_theme()
        self.refresh()
        self.show_all()
        self.search.grab_focus()

    def refresh(self, *args):
        query = self.search.get_text().strip().lower()

        for row in self.results.get_children():
            self.results.remove(row)

        if query:
            visible = [
                entry for entry in entries
                if query in entry["name"].lower()
            ]
        else:
            visible = running

        for entry in visible[:6]:
            row = Gtk.ListBoxRow()
            row.entry = entry

            box = Gtk.Box(spacing=12)

            if entry["icon"]:
                icon = Gtk.Image.new_from_gicon(
                    entry["icon"],
                    Gtk.IconSize.LARGE_TOOLBAR
                )
                icon.set_pixel_size(24)
                box.pack_start(icon, False, False, 0)

            label = Gtk.Label(label=entry["name"])
            label.set_xalign(0)
            box.pack_start(label, True, True, 0)


            row.add(box)
            self.results.add(row)
            row.show_all()

        context = self.search.get_style_context()

        if visible:
            context.add_class("has-results")
            self.results.show()
            self.results.show_all()
        else:
            context.remove_class("has-results")
            self.results.hide()

        first = self.results.get_row_at_index(0)
        if first:
            self.results.select_row(first)

        self.resize(550, 1)

    def launch(self, widget, row):
        entry = row.entry

        if entry["window"]:
            subprocess.run([
                "wmctrl", "-ia", entry["window"]
            ])
        else:
            entry["app"].launch([], None)

        Gtk.main_quit()

    def activate_selected(self, *args):
        row = self.results.get_selected_row()
        if row:
            self.launch(self.results, row)

    def key_pressed(self, widget, event):
        key = event.keyval

        if key == Gdk.KEY_Escape:
            Gtk.main_quit()
            return True

        if key in (Gdk.KEY_Up, Gdk.KEY_Down):
            row = self.results.get_selected_row()
            index = row.get_index() if row else 0

            index += 1 if key == Gdk.KEY_Down else -1

            next_row = self.results.get_row_at_index(
                max(0, index)
            )

            if next_row:
                self.results.select_row(next_row)

            return True

        return False

    def apply_theme(self):
        css = b"""
        #launcher {
            background-color: rgba(8, 8, 8, 0.95);
            border: 1px solid #424245;
            border-radius: 12px;
            font-family: "JetBrainsMono Nerd Font";
            font-size: 12pt;
            color: #b2b2b2;
        }

        entry {
            background: transparent;
            color: #b2b2b2;
            border: none;
            border-radius: 0;
            box-shadow: none;
            padding: 12px;
        }

        entry.has-results {
            border-bottom: 1px solid #262626;
        }

        list {
            background: transparent;
        }

        row {
            background: transparent;
            color: #b2b2b2;
            padding: 10px;
            border-radius: 6px;
        }

        #launcher list row:selected,
        #launcher list row:selected:focus,
        #launcher list row:selected:hover {
            background-color: #222c42;
            background-image: none;
            color: #80a0ff;
            box-shadow: none;
            outline: none;
        }

        #launcher list row:selected label {
            color: #b2b2b2;
        }


        #search-placeholder {
            color: #777777;
        }
        """

        provider = Gtk.CssProvider()
        provider.load_from_data(css)

        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )


Launcher()
Gtk.main()

