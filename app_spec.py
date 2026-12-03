"""Sidereal Enochian Chart's settings for sharedcore (the app's identity stays in the app's own modules)."""
from sharedcore.appspec import AppSpec

SPEC = AppSpec(
    app='Sidereal Enochian Chart', slug='sidereal_enochian', prefix='ENOCHIAN', port=8501,
    install_folder='SiderealEnochianApp', data_folder='SiderealEnochianChart',
    icon=r'assets\sidereal_enochian_icon.ico', shortcut='Sidereal Enochian Chart.lnk',
    data_dirs={'ENOCHIAN_PROFILE_DIR': ('profile',)},
    move_old=('profile',),
    clear_title='saved profile (name, picture, birth details and home place)',
    clear_text=('Your profile (name, picture, birth details and the place where you live) is saved on this computer '
                'so that it is there next time. Clear it before you lend or hand on this computer.'),
)
