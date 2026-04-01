import flet as ft

# مهم: لازم تكون مثبت الإضافات الخاصة
from flet_flashlight import Flashlight
from flet_permission_handler import PermissionHandler


def main(page: ft.Page):
    # إعداد الصفحة
    page.title = "Flash Light RK"
    page.bgcolor = "white"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = "auto"

    # (اختياري - بس للكمبيوتر)
    #page.window_width = 390
    #page.window_height = 740

    # الفلاش + الأذونات
    flashlight = Flashlight()
    permission = PermissionHandler()

    page.overlay.append(flashlight)
    page.overlay.append(permission)

    # شريط علوي
    page.appbar = ft.AppBar(
        bgcolor="#e3113e",
        title=ft.Text("Flash Light RK", color="white"),
        center_title=True,
        actions=[
            ft.IconButton(
                icon=ft.icons.SETTINGS,
                on_click=lambda e: permission.open_app_settings()
            )
        ]
    )

    # دوال تشغيل وإيقاف
    def turn_on(e):
        flashlight.turn_on()

    def turn_off(e):
        flashlight.turn_off()

    # الواجهة
    page.add(
        ft.Column(
            [
                ft.Text(
                    "Flash Light Application",
                    size=28,
                    weight="bold",
                    color="black"
                ),

                ft.Image(
                    src="logo_f.png",  # لازم تكون داخل assets
                    width=250
                ),

                ft.Row(
                    [
                        ft.ElevatedButton(
                            "ON",
                            icon=ft.icons.PLAY_ARROW,
                            style=ft.ButtonStyle(
                                bgcolor="#e3113e",
                                color="white",
                                padding=15,
                                shape=ft.RoundedRectangleBorder(radius=100)
                            ),
                            on_click=turn_on
                        ),

                        ft.ElevatedButton(
                            "OFF",
                            icon=ft.icons.STOP,
                            style=ft.ButtonStyle(
                                bgcolor="#e3113e",
                                color="white",
                                padding=15,
                                shape=ft.RoundedRectangleBorder(radius=100)
                            ),
                            on_click=turn_off
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),

                ft.Text(
                    "Rakwan Python Apps 2025",
                    size=14,
                    color="black"
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            expand=True
        )
    )


ft.app(target=main)
