from kivymd.uix.screen import MDScreen

from utils.farsi import fa


class HomeScreen(MDScreen):

    title = fa("نشاط صبحگاهی")
    subtitle = fa("مدیریت اعضا و حضور و غیاب")

    people_title = fa("افراد")
    people_subtitle = fa("ثبت و مدیریت اعضا")

    attendance_title = fa("حضور و غیاب")
    attendance_subtitle = fa("ثبت حضور روزانه")

    reports_title = fa("گزارش‌ها")
    reports_subtitle = fa("آمار حضور اعضا")

    settings_title = fa("تنظیمات")
    settings_subtitle = fa("تنظیمات برنامه")