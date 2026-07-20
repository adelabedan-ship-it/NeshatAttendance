import json
import os
import shutil

from kivymd.uix.screen import MDScreen
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivymd.uix.button import MDRaisedButton

from utils.farsi import fa



class AddPersonScreen(MDScreen):

    selected_photo = ""


    title = fa("افزودن عضو جدید")

    name_hint = fa("نام")

    family_hint = fa("نام خانوادگی")

    national_id_hint = fa("کد ملی")

    birth_hint = fa("تاریخ تولد (مثلاً 1389/05/12)")

    birth_help = fa("تاریخ را به صورت شمسی وارد کنید")

    choose_photo_text = fa("انتخاب عکس")

    no_photo_text = fa("هنوز عکسی انتخاب نشده است")

    save_text = fa("ذخیره اطلاعات")



    def choose_photo(self):

        chooser = FileChooserIconView()


        btn = MDRaisedButton(
            text=fa("انتخاب")
        )


        layout = BoxLayout(
            orientation="vertical"
        )

        layout.add_widget(chooser)

        layout.add_widget(btn)



        popup = Popup(
            title=fa("انتخاب عکس"),
            content=layout,
            size_hint=(0.9,0.9)
        )



        def select_file(instance):

            if chooser.selection:

                source = chooser.selection[0]


                os.makedirs(
                    "assets/photos",
                    exist_ok=True
                )


                name = os.path.basename(source)


                destination = os.path.join(
                    "assets/photos",
                    name
                )


                shutil.copy(
                    source,
                    destination
                )


                self.selected_photo = destination


                self.ids.photo_label.text = fa(name)


            popup.dismiss()



        btn.bind(
            on_release=select_file
        )


        popup.open()



    def save_person(self):

        person = {

            "name":
                self.ids.name.text,

            "family":
                self.ids.family.text,

            "national_id":
                self.ids.national_id.text,

            "birth":
                self.ids.birth.text,

            "photo":
                self.selected_photo
        }



        if os.path.exists("people.json"):

            with open(
                "people.json",
                "r",
                encoding="utf-8"
            ) as f:

                try:
                    people = json.load(f)

                except:
                    people = []

        else:

            people = []



        people.append(person)



        with open(
            "people.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                people,
                f,
                ensure_ascii=False,
                indent=4
            )



        self.clear_form()

        self.manager.current = "people"



    def clear_form(self):

        self.ids.name.text = ""

        self.ids.family.text = ""

        self.ids.national_id.text = ""

        self.ids.birth.text = ""

        self.ids.photo_label.text = self.no_photo_text

        self.selected_photo = ""