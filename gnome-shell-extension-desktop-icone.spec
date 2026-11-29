Name:           gnome-shell-extension-desktop-icone
Version:        50
Release:        1%{?dist}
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
Requires:       gnome-shell-extension-forge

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
%find_lang ding
install -d %{buildroot}%{_sysconfdir}/skel/.config/forge/config
cat << 'EOF' > %{buildroot}%{_sysconfdir}/skel/.config/forge/config/windows.json
{
    "overrides": [
        {
            "wmTitle": "Desktop Icons",
            "mode": "float"
        }
    ]
}
EOF

%files -f ding.lang
%license COPYING
%doc README.md HISTORY.md
%{_datadir}/gnome-shell/extensions/desktop-icone@linux.arrera-software.fr/
%{_datadir}/glib-2.0/schemas/*.gschema.xml
%{_sysconfdir}/apparmor.d/*
%dir %{_sysconfdir}/skel/.config
%dir %{_sysconfdir}/skel/.config/forge
%dir %{_sysconfdir}/skel/.config/forge/config
%config(noreplace) %{_sysconfdir}/skel/.config/forge/config/windows.json

%changelog
* Sun Nov 29 2026 Arrera Blue <contact@arrera-software.fr> - 50-1
- Initial RPM package for Arrera Blue
