import json
import os

from kivymd.uix.screen import MDScreen



class PersonDetailScreen(MDScreen):

    current_person = None



    def load_person(self, person):

        self.current_person = person


        self.ids.name.text = person.get(
            "name",
            ""
        )

        self.ids.family.text = person.get(
            "family",
            ""
        )

        self.ids.national_id.text = person.get(
            "national_id",
            ""
        )

        self.ids.birth.text = person.get(
            "birth",
            ""
        )





    def save_changes(self):


        if self.current_person is None:

            return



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






        for person in people:


            if person == self.current_person:



                person["name"] = (
                    self.ids.name.text
                )


                person["family"] = (
                    self.ids.family.text
                )


                person["national_id"] = (
                    self.ids.national_id.text
                )


                person["birth"] = (
                    self.ids.birth.text
                )


                break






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




        self.manager.current = "people"