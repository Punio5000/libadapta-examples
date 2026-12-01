#!/usr/bin/env python3

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk

# Import libadapta module under the same name as libadwaita's module
gi.require_version('Adap', '1')
from gi.repository import Adap as Adw

# To use libadwaita you would do this
# gi.require_version('Adw', '1')
# from gi.repository import Adw

class Window(Adw.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.set_title("Python libAdapta 1.9 example")
        self.set_default_size(800, 600)

        # Create a split view
        split_view = Adw.NavigationSplitView()
        split_view.set_min_sidebar_width(200)
        split_view.set_max_sidebar_width(300)
        # This is for changing pages
        self.split_view = split_view

        # Create a sidebar
        sidebar_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        listbox = Gtk.ListBox()
        listbox.add_css_class("navigation-sidebar")
        listbox.set_selection_mode(Gtk.SelectionMode.SINGLE)
        row = Adw.ActionRow(title="Page 1")
        listbox.append(row)
        row = Adw.ActionRow(title="Page 2")
        listbox.append(row)
        listbox.connect("selected-rows-changed", self.page_change)
        sidebar_box.append(listbox)
        sidebar_toolbar = Adw.ToolbarView()
        sidebar_toolbar.add_top_bar(Adw.HeaderBar())
        sidebar_toolbar.set_content(sidebar_box)
        sidebar_page = Adw.NavigationPage(title="Sidebar")
        sidebar_page.set_child(sidebar_toolbar)

        # Create 1st content page
        content_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        status_page = Adw.StatusPage()
        status_page.set_title("Python libAdapta 1.9 Example Page 1")
        status_page.set_description("Page 1: Split navigation view, symbolic icon, toggle groups and a calendar widget to feature the accent color.")
        status_page.set_icon_name("xsi-document-open-recent-symbolic")
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        calendar = Gtk.Calendar()
        box.append(status_page)
        box.append(calendar)
        content_box.append(box)
        content_toolbar = Adw.ToolbarView()
        headerbar = Adw.HeaderBar()
        group = Adw.ToggleGroup()
        for n in 1, 2, 3:
            group.add(Adw.Toggle(label="Toggle " + str(n)))
        headerbar.pack_start(group)
        content_toolbar.add_top_bar(headerbar)
        content_toolbar.set_content(content_box)
        content_page = Adw.NavigationPage(title="Page 1")
        content_page.set_child(content_toolbar)
        # This is for changing the pages
        self.content_page1 = content_page

        # Create 2nd content page
        content_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        status_page = Adw.StatusPage()
        status_page.set_title("Python libAdapta 1.9 Example Page 2")
        status_page.set_description("Page 2: Split navigation view, symbolic icon, and text view")
        status_page.set_icon_name("xsi-text-x-generic-symbolic")
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        text = Gtk.TextView()
        text.set_editable(True)
        text.set_size_request(50, 200)
        for method in text.set_margin_bottom, text.set_margin_top, text.set_margin_start, text.set_margin_end:
            method(10)
        box.append(status_page)
        box.append(text)
        content_box.append(box)
        content_toolbar = Adw.ToolbarView()
        headerbar = Adw.HeaderBar()
        group = Adw.ToggleGroup()
        content_toolbar.add_top_bar(headerbar)
        content_toolbar.set_content(content_box)
        content_page = Adw.NavigationPage(title="Page 2")
        content_page.set_child(content_toolbar)

        split_view.set_sidebar(sidebar_page)
        split_view.set_content(content_page)
        # This is for changing the pages
        self.content_page2 = content_page


        self.set_content(split_view)

    def page_change(self, list):
        if list.get_selected_row().get_title() == "Page 1":
            self.split_view.set_content(self.content_page1)
        elif list.get_selected_row().get_title() == "Page 2":
            self.split_view.set_content(self.content_page2)
        else:
            print("Impossible")
            self.quit()

class MyApp(Adw.Application):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def do_activate(self):
        self.win = Window(application=self)
        self.win.present()

def main():
    app = MyApp()
    app.run(None)

if __name__ == "__main__":
    main()
