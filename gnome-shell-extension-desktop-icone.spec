Name:           gnome-shell-extension-desktop-icone
Version:        50
Release:        3%{?dist}
Summary:        Adds icons to the desktop (Arrera Blue fork of Desktop Icons NG)

License:        GPL-3.0-or-later
URL:            https://github.com/Arrera-Blue/desktop-icone-linux.arrera-software.fr
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  meson >= 1.1
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  python3

Requires:       gnome-shell >= 50
Requires:       gjs
Requires:       gtk4

# Même schéma GSettings, même domaine de traduction et même nom D-Bus que
# l'extension d'origine : les deux ne peuvent pas être installées ensemble.
Conflicts:      gnome-shell-extension-desktop-icons-ng
Conflicts:      gnome-shell-extension-ding

%description
Adds icons to the desktop. Fork de l'extension Desktop Icons NG pour
l'environnement de bureau d'Arrera Blue.

%prep
%autosetup -n %{name}-%{version}

%build
%meson \
    -Dextension_uuid=desktop-icone@linux.arrera-software.fr \
    -Dextension_name="desktop icone"
%meson_build

%install
%meson_install
# Fedora utilise SELinux : le profil AppArmor est inutile
rm -rf %{buildroot}%{_sysconfdir}/apparmor.d
%find_lang ding

%files -f ding.lang
%license COPYING
%doc README.md HISTORY.md
%{_datadir}/gnome-shell/extensions/desktop-icone@linux.arrera-software.fr/
%{_datadir}/glib-2.0/schemas/*.gschema.xml

%changelog
* Sat Dec 19 2026 Arrera Blue <contact@arrera-software.fr> - 50-3
- Remove the unneeded dependency on Forge
- Conflict with the original Desktop Icons NG packages (same schema and D-Bus name)
- Do not ship the AppArmor profile
- Point the extension URL to the Arrera repository

* Tue Dec 01 2026 Arrera Blue <contact@arrera-software.fr> - 50-2
- Handle Forge compatibility directly in emulateX11WindowType.js (prevent always-on-top and hide focus border)
- Remove obsolete /etc/skel Forge windows.json override

* Sun Nov 29 2026 Arrera Blue <contact@arrera-software.fr> - 50-1
- Initial RPM package for Arrera Blue
