import logging
import os
import sys

from agio.core.events import emit
from agio.core.plugins.base_service import ServicePlugin
from agio.core.actions import make_action
from agio.tools import launching

logger = logging.getLogger(__name__)


class DeskService(ServicePlugin):
    name = 'desk'

    @make_action()
    def show_message(self, text: str, title: str = None, *args, **kwargs):
        logger.info(f'Show message: {text}')
        # TODO send to desk by localhost
        emit('desk.tray.show_message', {'text': text, 'title': title})

    @make_action(label='Local Settings',
                 menu_name='tray_menu',
                 app_name='desk')
    def open_settings(self, *args, **kwargs):
        envs = {}
        if sys.platform.startswith('linux'):
            envs.setdefault('QT_QPA_PLATFORM', 'xcb')

        launching.exec_agio_command(
            args=['settings-ui'],
            workspace=None,
            detached=os.name != 'nt',  # fix for windows
            non_blocking=os.name == 'nt',
            new_console=False,
            envs=envs
        )