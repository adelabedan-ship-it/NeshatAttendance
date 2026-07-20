import json
import os

from kivymd.uix.card import MDCard

from utils.farsi import fa



class PersonCard(MDCard):


    edit_text = fa("ویرایش")

    delete_text = fa("حذف")



    def set_data(self, person):

        self.person = person


        self.ids.name_label.text = fa(
            person.get("name", "")
            + " "
            + person.get("family", "")
        )


        self.ids.id_label.text = fa(
            "کد ملی: "
            + person.get("national_id", "")
        )


        self.ids.birth_label.text = fa(
            "تاریخ تولد: "
            + person.get("birth", "")
        )


        photo = person.get("photo", "")


        if photo and os.path.exists(photo):

            self.ids.person_image.source = photo

        else:

            self.ids.person_image.source = ""





    def edit_person(self):

        parent = self.parent


        while parent:


            if hasattr(parent, "manager") and parent.manager:


                screen = parent.manager.get_screen(
                    "person_detail"
                )


                screen.load_person(
                    self.person
                )


                parent.manager.current = "person_detail"


                return



            parent = parent.parent






    def delete_person(self):


        if not os.path.exists(
            "people.json"
        ):

            return



        with open(
            "people.json",
            "r",
            encoding="utf-8"
        ) as f:


            people = json.load(f)




        if self.person in people:

            people.remove(
                self.person
            )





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




        self.parent.remove_widget(
            self
        )