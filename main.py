from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.recycleview import RecycleView
from kivy.uix.popup import Popup

class MomsErrandsApp(App):
    def build(self):
        self.title = "Mom's Errands"
        
        self.categories = {
            "Vegetables": [],
            "Stationery": [],
            "Grocery": []
        }

        self.veg_items = ["Potato", "Onion", "Tomato", "Green Chilli", "Ginger", "Garlic", "Lemon", "Carrot"]
        self.stationery_items = ["Note book", "Blue Ball Pen", "Black Gel Pen", "Pencil & Eraser Set", "Scale (Ruler)"]
        self.grocery_items = ["Rice (Basmati)", "Toor Dal", "Moong Dal", "Atta (Wheat Flour)", "Sugar", "Salt"]

        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        # Title
        main_layout.add_widget(Label(text="🛒 Mom's Smart Shopping Assistant", font_size=20, size_hint_y=None, height=40, bold=True))

        # --- CUSTOM ITEM SECTION ---
        custom_layout = GridLayout(cols=2, spacing=5, size_hint_y=None, height=140)
        custom_layout.add_widget(Label(text="New Item Name:"))
        self.custom_name = TextInput(text='', multiline=False)
        custom_layout.add_widget(self.custom_name)

        custom_layout.add_widget(Label(text="Category:"))
        self.custom_cat = Spinner(text='Grocery', values=('Grocery', 'Stationery', 'Vegetables'))
        custom_layout.add_widget(self.custom_cat)

        custom_layout.add_widget(Label(text="Quantity:"))
        self.custom_qty = TextInput(text='1 Pcs', multiline=False)
        custom_layout.add_widget(self.custom_qty)

        add_btn = Button(text="Add Custom Item & Save", background_color=(0.1, 0.5, 0.8, 1))
        add_btn.bind(on_press=self.add_custom_item)
        custom_layout.add_widget(add_btn)
        main_layout.add_widget(custom_layout)

        # --- QUICK ADD SECTIONS ---
        # Grocery Quick Add
        g_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=40, spacing=5)
        g_layout.add_widget(Label(text="Grocery:", size_hint_x=0.3))
        self.g_spinner = Spinner(text=self.grocery_items[0], values=self.grocery_items, size_hint_x=0.4)
        g_layout.add_widget(self.g_spinner)
        g_add = Button(text="Add", size_hint_x=0.3, background_color=(0.2, 0.6, 0.2, 1))
        g_add.bind(on_press=lambda x: self.add_quick_item("Grocery", self.g_spinner.text))
        g_layout.add_widget(g_add)
        main_layout.add_widget(g_layout)

        # --- DISPLAY LIST ---
        main_layout.add_widget(Label(text="📋 Master Shopping List:", size_hint_y=None, height=30, bold=True))
        
        self.output_label = Label(text="", valign='top', halign='left', markup=True)
        self.output_label.bind(size=self.output_label.setter('text_size'))
        main_layout.add_widget(self.output_label)

        return main_layout

    def add_custom_item(self, instance):
        name = self.custom_name.text.strip()
        cat = self.custom_cat.text
        qty = self.custom_qty.text.strip()

        if not name:
            self.show_popup("Warning", "Please enter an item name!")
            return

        self.categories[cat].append((name, qty))
        
        # Permanently add to dropdown options
        if cat == "Grocery" and name not in self.grocery_items:
            self.grocery_items.append(name)
            self.g_spinner.values = self.grocery_items
            self.g_spinner.text = name

        self.custom_name.text = ""
        self.refresh_list()

    def add_quick_item(self, category, item):
        self.categories[category].append((item, "1 Unit"))
        self.refresh_list()

    def refresh_list(self):
        display_text = ""
        for cat, items in self.categories.items():
            if items:
                display_text += f"[b][color=1976D2]--- {cat.upper()} ---[/color][/b]\n"
                for idx, (item, qty) in enumerate(items, 1):
                    display_text += f" {idx}) {item} ({qty})\n"
                display_text += "\n"
        self.output_label.text = display_text

    def show_popup(self, title, message):
        popup = Popup(title=title, content=Label(text=message), size_hint=(0.6, 0.4))
        popup.open()

if __name__ == '__main__':
    MomsErrandsApp().run()