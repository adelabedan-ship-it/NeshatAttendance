import json
import os
import jdatetime

from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRectangleFlatButton

from utils.farsi import fa



class AttendanceScreen(MDScreen):

    people = []
    all_people = []
    selected_people = []

    title = fa("حضور و غیاب")
    button_text = fa("ثبت حضور امروز")

    today_text = ""
    selected_text = ""



    def on_enter(self):

        self.load_people()
        self.update_info()
        self.update_selected()



    def load_people(self):

        self.ids.attendance_list.clear_widgets()


        if os.path.exists("people.json"):

            with open(
                "people.json",
                "r",
                encoding="utf-8"
            ) as file:

                try:
                    self.people = json.load(file)

                except:
                    self.people = []

        else:
            self.people = []



        self.all_people = self.people.copy()

        self.create_buttons()



    def create_buttons(self):

        self.ids.attendance_list.clear_widgets()


        for person in self.people:


            name = (
                person.get("name","")
                +
                " "
                +
                person.get("family","")
            )


            button = MDRectangleFlatButton(

                text=fa(
                    name
                    +
                    "\nغایب"
                ),

                font_name="Sahel",

                size_hint_y=None,

                height="70dp"

            )


            button.status = False


            button.bind(
                on_release=lambda btn, p=person:
                self.toggle_person(btn,p)
            )


            self.ids.attendance_list.add_widget(button)





    def toggle_person(self, button, person):

        button.status = not button.status


        name = (
            person.get("name","")
            +
            " "
            +
            person.get("family","")
        )


        if button.status:


            button.text = fa(
                name
                +
                "\nحاضر"
            )


            button.md_bg_color = (
                0.2,
                0.8,
                0.2,
                1
            )


            if person not in self.selected_people:

                self.selected_people.append(person)


        else:


            button.text = fa(
                name
                +
                "\nغایب"
            )


            button.md_bg_color = (
                1,
                1,
                1,
                1
            )


            if person in self.selected_people:

                self.selected_people.remove(person)



        self.update_selected()





    def search_people(self, text):

        text = text.strip()


        if text == "":

            self.people = self.all_people.copy()

        else:

            self.people = [

                p for p in self.all_people

                if text in p.get("name","")
                or text in p.get("family","")

            ]


        self.create_buttons()





    def save_attendance(self):


        today = jdatetime.date.today().strftime(
            "%Y/%m/%d"
        )


        attendance = []


        if os.path.exists("attendance.json"):


            with open(
                "attendance.json",
                "r",
                encoding="utf-8"
            ) as file:


                try:

                    attendance = json.load(file)

                except:

                    attendance = []




        new_count = 0



        for person in self.selected_people:


            exists = False


            for item in attendance:


                if (

                    item.get("national_id")
                    ==
                    person.get("national_id")

                    and

                    item.get("date")
                    ==
                    today

                ):

                    exists = True

                    break



            if exists:

                continue



            attendance.append({

                "name":
                    person.get("name",""),

                "family":
                    person.get("family",""),

                "national_id":
                    person.get("national_id",""),

                "date":
                    today,

                "status":
                    "present"

            })


            new_count += 1





        with open(

            "attendance.json",

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                attendance,

                file,

                ensure_ascii=False,

                indent=4

            )



        print(
            fa(
                str(new_count)
                +
                " نفر ثبت شدند"
            )
        )


        self.update_info()





    def update_info(self):

        today = jdatetime.date.today().strftime(
            "%Y/%m/%d"
        )


        self.today_text = fa(

            "تاریخ امروز: "
            +
            today
            +
            "\n"
            +
            "تعداد اعضا: "
            +
            str(len(self.all_people))

        )


        if "today_info" in self.ids:

            self.ids.today_info.text = self.today_text





    def update_selected(self):

        self.selected_text = fa(

            "افراد حاضر: "
            +
            str(len(self.selected_people))
            +
            " نفر"

        )


        if "selected_info" in self.ids:

            self.ids.selected_info.text = self.selected_text