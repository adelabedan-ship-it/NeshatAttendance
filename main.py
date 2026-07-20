from kivy.lang import Builder
from kivy.core.text import LabelBase

from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager


from screens.home import HomeScreen
from screens.people import PeopleScreen
from screens.add_person import AddPersonScreen
from screens.attendance import AttendanceScreen
from screens.reports import ReportsScreen
from screens.person_detail import PersonDetailScreen



class NeshatApp(MDApp):


    def build(self):

        self.theme_cls.primary_palette = "Green"


        # ثبت فونت ساحل
        LabelBase.register(
            name="Sahel",
            fn_regular="assets/fonts/Sahel.ttf"
        )


        # بارگذاری تنظیمات ظاهری

        Builder.load_file("kv/style.kv")

        Builder.load_file("kv/rtl.kv")


        # بارگذاری صفحات

        Builder.load_file("kv/home.kv")

        Builder.load_file("kv/people.kv")

        Builder.load_file("kv/add_person.kv")

        Builder.load_file("kv/attendance.kv")

        Builder.load_file("kv/reports.kv")

        Builder.load_file("kv/person_detail.kv")

        Builder.load_file("kv/person_card.kv")



        sm = ScreenManager()



        sm.add_widget(
            HomeScreen(name="home")
        )


        sm.add_widget(
            PeopleScreen(name="people")
        )


        sm.add_widget(
            AddPersonScreen(name="add_person")
        )


        sm.add_widget(
            AttendanceScreen(name="attendance")
        )


        sm.add_widget(
            ReportsScreen(name="reports")
        )


        sm.add_widget(
            PersonDetailScreen(name="person_detail")
        )


        return sm




if __name__ == "__main__":

    NeshatApp().run()