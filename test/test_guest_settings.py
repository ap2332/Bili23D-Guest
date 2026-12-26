"""Guest fork settings, navigation and About are exercised without network calls."""
from urllib.parse import urlsplit, parse_qs
from pathlib import Path

from util.common.config import config

def test_guest_hd_setting_changes_only_guest_request(monkeypatch):
    from util.parse.parser import base
    old = config.get(config.guest_hd_enabled), config.get(config.is_login)
    try:
        config.set(config.is_login, False)
        config.set(config.guest_hd_enabled, False)
        monkeypatch.setattr(base, "enc_wbi", lambda params: "signed=1")
        normal = urlsplit(base.build_video_info_url("BVtest", 123, 127))
        assert normal.path.endswith("/wbi/playurl")
        config.set(config.guest_hd_enabled, True)
        guest = urlsplit(base.build_video_info_url("BVtest", 123, 127))
        assert guest.path.endswith("/player/playurl")
        assert parse_qs(guest.query)["qn"] == ["80"]
        config.set(config.is_login, True)
        assert urlsplit(base.build_video_info_url("BVtest", 123, 127)).path.endswith("/wbi/playurl")
    finally:
        config.set(config.guest_hd_enabled, old[0])
        config.set(config.is_login, old[1])

def test_guest_cdn_setting_disables_mid_transfer_fallback():
    from util.download.downloader.downloader import ChunkWorker
    from types import SimpleNamespace
    import httpx
    old = config.get(config.guest_cdn_fallback_enabled)
    try:
        config.set(config.guest_cdn_fallback_enabled, False)
        worker = SimpleNamespace(url="https://primary.example/media", backup_urls=["https://backup.example/media"])
        assert not ChunkWorker._switch_backup(worker, httpx.ReadError("connection lost"))
        assert worker.backup_urls == ["https://backup.example/media"]
    finally:
        config.set(config.guest_cdn_fallback_enabled, old)

def test_guest_ui_navigation_and_settings():
    import subprocess
    import sys
    import textwrap
    result = subprocess.run(
        [sys.executable, "-c", textwrap.dedent("""
            import sys
            sys.path[:0] = ["test", "src"]
            import conftest
            import main
            app = main.Application([])
            app.setup_app()
            from gui.interface.main_window import MainWindow
            from gui.dialog.main_window.about import AboutDialog
            from util.common.config import config
            from unittest.mock import Mock
            import os
            w = MainWindow()
            assert w.windowTitle() == "Bili23 Downloader Guest"
            assert not hasattr(w, "avatar_widget")
            assert not hasattr(w, "favorite_btn")
            w.on_avatar_click = Mock()
            w.show_favorites_flyout_menu = Mock()
            w.ensure_setting_interface()
            s = w.setting_interface
            assert s.guest_group.titleLabel.text() == "Bili23 Downloader Guest"
            assert s.account_group.titleLabel.text() == "Account and Favorites"
            s.guest_hd_card.setChecked(False)
            assert config.get(config.guest_hd_enabled) is False
            s.guest_cdn_card.setChecked(False)
            assert config.get(config.guest_cdn_fallback_enabled) is False
            s.account_card.button.click()
            s.favorites_card.button.click()
            w.on_avatar_click.assert_called_once()
            w.show_favorites_flyout_menu.assert_called_once()
            from PySide6.QtGui import QPixmap
            w.on_update_avatar(QPixmap(":/bili23/image/noface.jpg"))
            assert not s.account_card.button.icon().isNull()
            about = AboutDialog(w)
            assert "2332" in about.fork_copyright_lab.text()
            assert "PiliPlus" in about.credit_lab.text()
            assert "Scott Sloan" in about.sponsor_lab.text()
            assert "Scott Sloan" in about.copyright_lab.text()
            config.set(config.guest_hd_enabled, True)
            config.set(config.guest_cdn_fallback_enabled, True)
            print("guest UI verified", flush=True)
            os._exit(0)
        """)],
        cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0 and "guest UI verified" in result.stdout, result.stdout + result.stderr


def test_download_entrypoints_no_longer_show_login_warning():
    root = Path(__file__).resolve().parents[1] / "src"
    for relative in ("gui/interface/parse.py", "gui/component/parse_list/tree_view.py", "gui/dialog/misc/multi_part_lists.py"):
        assert "confirm_download_without_login" not in (root / relative).read_text()
    assert "show_login_teaching_tip" not in (root / "gui/interface/main_window.py").read_text()
