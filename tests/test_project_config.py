from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


class ProjectConfigTests(unittest.TestCase):
    def test_build_config_targets_debian_stable_amd64_and_live_installer(self):
        script = (ROOT / "scripts/build.sh").read_text(encoding="utf-8")
        for option in (
            "--mode debian",
            '--distribution "$suite"',
            "--architectures amd64",
            "--linux-packages linux-image",
            "--linux-flavours amd64",
            "--initsystem systemd",
            "--binary-images iso-hybrid",
            "--mirror-bootstrap https://deb.debian.org/debian/",
            "--mirror-chroot https://deb.debian.org/debian/",
            "--security false",
            "--firmware-chroot false",
            "--firmware-binary false",
            "--debian-installer live",
            '--iso-application "Lyell Linux"',
        ):
            with self.subTest(option=option):
                self.assertIn(option, script)

    def test_package_list_has_mate_and_essential_desktop_apps(self):
        packages = {
            line.strip()
            for line in (ROOT / "config/package-lists/lyell.list.chroot")
            .read_text(encoding="utf-8")
            .splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        }
        self.assertIn("mate-desktop-environment-core", packages)
        self.assertIn("lightdm", packages)
        self.assertIn("firefox-esr", packages)
        self.assertIn("debian-installer-launcher", packages)

    def test_custom_security_archive_uses_current_trixie_suite(self):
        archive = (ROOT / "config/archives/lyell-security.list.chroot").read_text(
            encoding="utf-8"
        )
        self.assertIn("trixie-security", archive)

    def test_logo_is_valid_svg_with_lyell_identity(self):
        logo = ROOT / "assets/lyell-logo.svg"
        root = ET.parse(logo).getroot()
        self.assertTrue(root.tag.endswith("svg"))
        self.assertIn("Lyell Linux mark", " ".join(root.itertext()))
        installed_logo = ROOT / "config/includes.chroot/usr/share/pixmaps/lyell-logo.svg"
        self.assertEqual(logo.read_bytes(), installed_logo.read_bytes())

    def test_readme_discloses_snapshot_rollback_is_not_implemented(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        self.assertRegex(readme, re.compile(r"does\s+\*\*not\*\*\s+yet\s+provide"))


if __name__ == "__main__":
    unittest.main()
