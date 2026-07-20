import json
import os

from kivymd.uix.screen import MDScreen
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRectangleFlatButton

from utils.farsi import fa



class PeopleScreen(MDScreen):


    title = fa("افراد")

    add_button = fa("افزودن فرد")

    search_hint = fa("جستجوی نام")

    empty_text = fa("هنوز فردی ثبت نشده است.")



    people = []



    def on_enter(self):

        self.load_people()



    def load_people(self):

        self.ids.people_list.clear_widgets()



        if not os.path.exists("people.json"):


            self.show_empty()

            return




        try:

            with open(

                "people.json",

                "r",

                encoding="utf-8"

            ) as file:

                self.people = json.load(file)


        except:

            self.people = []





        if len(self.people) == 0:

            self.show_empty()

            return





        for person in self.people:


            name = (

                person.get("name","")

                +

                " "

                +

                person.get("family","")

            )



            button = MDRectangleFlatButton(


                text=fa(name),


                font_name="Sahel",


                size_hint_y=None,


                height="60dp"


            )


            self.ids.people_list.add_widget(button)






    def show_empty(self):


        self.ids.people_list.add_widget(

            MDLabel(

                text=self.empty_text,

                font_name="Sahel",

                halign="right",

                valign="center",

                text_size=self.size,

                size_hint_y=None,

                height="70dp"

            )

        )





    def search_people(self, text):


        text = text.strip()



        self.ids.people_list.clear_widgets()



        for person in self.people:


            name = (

                person.get("name","")

                +

                " "

                +

                person.get("family","")

            )



            if text in name:


                button = MDRectangleFlatButton(


                    text=fa(name),


                    font_name="Sahel",


                    size_hint_y=None,


                    height="60dp"


                )


                self.ids.people_list.add_widget(button)