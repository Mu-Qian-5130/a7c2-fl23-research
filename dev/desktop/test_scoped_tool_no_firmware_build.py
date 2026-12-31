"""Verify the dev desktop tool is strictly scoped to Trust, Looks, and Shutter Sound (no firmware generation)."""
import importlib
from pathlib import Path
import pytest
from PySide6 import QtWidgets as W
from desktopapp import worker
from desktopapp.actions import catalog
from desktopapp.window import NAVIGATION, Window


def test_navigation_excludes_firmware_generation_and_recovery(tmp_path, monkeypatch):
    monkeypatch.setenv('A7C2_DESKTOP_DATA', str(tmp_path))
    app = W.QApplication.instance() or W.QApplication([])
    keys = [item[0] for item in NAVIGATION]
    assert keys == ['drivers', 'trust', 'looks', 'sound', 'advanced']
    for forbidden in ('firmware', 'install', 'recovery'):
        assert forbidden not in keys

    win = Window(demo=True)
    try:
        assert set(win.page_widgets.keys()) == {'drivers', 'trust', 'looks', 'sound', 'advanced'}
        assert win.pages.currentWidget() is win.page_widgets['trust']
        assert not hasattr(win, 'firmware_page')
        assert not hasattr(win, 'install_guide')
        assert not hasattr(win, 'recovery_page')
        assert win.trust_install_button is not None
        assert win.trust_restore_button is not None
        assert win.look_editor is not None
        assert win.look_editor.slots == list(range(1, 19))
        assert win.sound_electronic is not None and win.sound_mechanical is not None
    finally:
        win.close()


@pytest.mark.parametrize('removed_action', [
    'firmware_build',
    'firmware_factory_build',
    'firmware_trust_prepare',
    'factory_prepare',
    'usb_restore_version',
    'ssh_restore_version',
])
def test_worker_rejects_removed_firmware_generation_actions(removed_action, tmp_path):
    assert removed_action not in catalog.CAMERA_ACTIONS
    assert removed_action not in catalog.POWER_ACTIONS
    with pytest.raises(ValueError, match='Unknown desktop action'):
        worker.run(removed_action, {}, tmp_path)


@pytest.mark.parametrize('removed_module', [
    'desktopapp.firmwarelocal',
    'desktopapp.firmwarefactory',
    'desktopapp.firmwarefeatures',
    'desktopapp.firmwarearchive',
    'desktopapp.firmwaresign',
    'desktopapp.firmwarewbi',
    'desktopapp.installguide',
])
def test_firmware_generation_modules_are_removed(removed_module):
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module(removed_module)
