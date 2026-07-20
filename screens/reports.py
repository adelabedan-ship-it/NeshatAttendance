import json
import os

from openpyxl import Workbook

from kivymd.uix.screen import MDScreen
from kivymd.uix.label import MDLabel

from utils.farsi import fa



class ReportsScreen(MDScreen):


    title = fa("گزارش حضور و غیاب")

    search_hint = fa("جستجوی نام")

    excel_button = fa("خروجی اکسل")


    all_reports = []



    def on_enter(self):

        self.load_report()



    def load_report(self):

        self.ids.report_list.clear_widgets()

        self.all_reports = []



        if not os.path.exists("attendance.json"):


            self.ids.report_list.add_widget(

                MDLabel(

                    text=fa(
                        "هنوز هیچ حضوری ثبت نشده است."
                    ),

                    font_name="Sahel",

                    halign="right",

                    valign="center",

                    size_hint_y=None,

                    height="80dp"

                )

            )

            return





        with open(

            "attendance.json",

            "r",

            encoding="utf-8"

        ) as file:

            data = json.load(file)





        people = {}



        for item in data:


            name = (

                item.get("name","")

                +

                " "

                +

                item.get("family","")

            )



            if name not in people:

                people[name] = {

                    "count":0,

                    "last_date":""

                }



            people[name]["count"] += 1

            people[name]["last_date"] = item.get(
                "date",
                ""
            )





        for name,info in people.items():


            self.all_reports.append({

                "name":name,

                "count":info["count"],

                "date":info["last_date"]

            })



        self.show_reports(self.all_reports)





    def show_reports(self, reports):


        self.ids.report_list.clear_widgets()



        for item in reports:


            text = (

                item["name"]

                +

                "\nتعداد حضور: "

                +

                str(item["count"])

                +

                "\nآخرین حضور: "

                +

                item["date"]

            )


            label = MDLabel(

                text=fa(text),

                font_name="Sahel",

                halign="right",

                valign="center",

                size_hint_y=None,

                height="120dp"

            )


            self.ids.report_list.add_widget(label)





    def search_report(self, text):


        text = text.strip()



        if text == "":

            self.show_reports(
                self.all_reports
            )

            return





        result = [

            item for item in self.all_reports

            if text in item["name"]

        ]



        self.show_reports(result)





    def export_excel(self):


        if not os.path.exists("attendance.json"):

            return




        with open(

            "attendance.json",

            "r",

            encoding="utf-8"

        ) as file:

            data = json.load(file)





        wb = Workbook()

        ws = wb.active

        ws.title = "حضور و غیاب"




        ws.append([

            "نام",

            "نام خانوادگی",

            "کد ملی",

            "تاریخ",

            "وضعیت"

        ])





        for item in data:


            ws.append([

                item.get("name",""),

                item.get("family",""),

                item.get("national_id",""),

                item.get("date",""),

                "حاضر"

            ])





        wb.save(
            "attendance_report.xlsx"
        )



        print(
            fa("فایل اکسل ساخته شد")
        )