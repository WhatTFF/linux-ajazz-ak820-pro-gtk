%global __provides_exclude_from ^(%{_bindir}/ak820-(gtk|ctl))
%global _missing_build_ids_terminate_build 0
%global _build_id_links none

Name:           ak820-gtk
Version:        1.0.4
Release:        1%{?dist}
Summary:        GTK3 control app for the AJAZZ / Epomaker AK820 Pro TFT screen

License:        GPL-3.0-only
URL:            https://github.com/WhatTFF/linux-ajazz-ak820-pro-gtk
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  cargo rust
BuildRequires:  gcc gcc-c++ make pkgconf-pkg-config
BuildRequires:  gtk3-devel glib2-devel
BuildRequires:  libpng-devel libjpeg-turbo-devel libwebp-devel

Requires:       gtk3 glib2 gdk-pixbuf2

%description
GTK3 control app for the AJAZZ / Epomaker AK820 Pro keyboard screen. Reads device
info, syncs the keyboard clock, uploads images/GIFs with a live preview, manages
upload history and settings. Talks to the keyboard directly over hidraw; the
included udev rule grants non-root access.

%prep
%setup -q

%build
cargo build --release -p ak820-gtk -p ak820-cli

%install
install -Dm755 target/release/ak820-gtk   %{buildroot}%{_bindir}/ak820-gtk
install -Dm755 target/release/ak820ctl   %{buildroot}%{_bindir}/ak820ctl

install -Dm644 udev/70-ak820.rules %{buildroot}/usr/lib/udev/rules.d/70-ak820.rules

install -d %{buildroot}%{_userunitdir}
install -m644 systemd/ak820-clock.service %{buildroot}%{_userunitdir}/ak820-clock.service
install -m644 systemd/ak820-clock.timer %{buildroot}%{_userunitdir}/ak820-clock.timer
install -m644 systemd/ak820-connect.service %{buildroot}%{_userunitdir}/ak820-connect.service
install -m644 systemd/ak820-resume.service %{buildroot}%{_userunitdir}/ak820-resume.service

install -Dm644 packaging/linux/ak820-gtk.desktop %{buildroot}%{_datadir}/applications/ak820-gtk.desktop
install -Dm644 packaging/linux/ak820-gtk.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ak820-gtk.png

install -Dm644 LICENSE %{buildroot}%{_datadir}/licenses/ak820-gtk/LICENSE
install -Dm644 LICENSE-MIT %{buildroot}%{_datadir}/licenses/ak820-gtk/LICENSE-MIT
install -Dm644 NOTICE %{buildroot}%{_datadir}/doc/ak820-gtk/NOTICE
install -Dm644 PROTOCOL.md %{buildroot}%{_datadir}/doc/ak820-gtk/PROTOCOL.md
install -Dm644 README.md %{buildroot}%{_datadir}/doc/ak820-gtk/README.md
install -Dm644 docs/UPSTREAM.md %{buildroot}%{_datadir}/doc/ak820-gtk/UPSTREAM.md

%check
cargo test --workspace

%clean
rm -rf %{buildroot}

%files
%{_bindir}/ak820-gtk
%{_bindir}/ak820ctl
/usr/lib/udev/rules.d/70-ak820.rules
%{_userunitdir}/ak820-clock.service
%{_userunitdir}/ak820-clock.timer
%{_userunitdir}/ak820-connect.service
%{_userunitdir}/ak820-resume.service
%{_datadir}/applications/ak820-gtk.desktop
%{_datadir}/icons/hicolor/256x256/apps/ak820-gtk.png
%{_datadir}/licenses/ak820-gtk/LICENSE
%{_datadir}/licenses/ak820-gtk/LICENSE-MIT
%{_datadir}/doc/ak820-gtk/NOTICE
%{_datadir}/doc/ak820-gtk/PROTOCOL.md
%{_datadir}/doc/ak820-gtk/README.md
%{_datadir}/doc/ak820-gtk/UPSTREAM.md

%changelog
* Wed Dec 16 2026 Emin G. <emin.by@outlook.com> - 1.0.4-1
- App and tray icon now have a transparent background instead of an
  opaque dark square.

* Mon Dec 14 2026 Emin G. <emin.by@outlook.com> - 1.0.3-1
- Start hidden in the tray only on an autostart launch; opening the app
  manually always shows the window.
- Lower idle memory use: stop the preview animation while hidden in the
  tray, cap the draw undo history, and bound glibc malloc arenas.

* Sun Dec 13 2026 Emin G. <emin.by@outlook.com> - 1.0.2-1
- Add a one-off support nudge shown a week after first launch, plus a
  Support card in Settings (Settings -> Support -> Donate), both linking
  to ko-fi.com/whattff. Nothing is unlocked by donating and nothing is
  taken away for skipping it.

* Mon Nov 02 2026 Emin G. <emin.by@outlook.com> - 1.0.1-1
- Clock sync on connection is now a visible setting ("Sync the clock when
  the keyboard connects") and also runs when the keyboard is already
  attached at app start. Avoids a duplicate sync when the start-up sync is
  enabled as well.

* Sat Oct 31 2026 Emin G. <emin.by@outlook.com> - 1.0.0-1
- First stable release. The app starts hidden in the tray reliably at login
  even when the desktop's StatusNotifier watcher appears late, and the clock
  is pushed three times on startup so a keyboard still waking up at boot is
  caught. Includes everything from the 0.2.x series: GTK3 screen studio,
  clock autosync, tray, history, GIPHY search and in-app updates.

* Thu Oct 29 2026 Emin G. <emin.by@outlook.com> - 0.2.0-beta-1
- Reworked GTK3 UI: dark cards, reference layout, system fonts, working
  effects and animations, fixed sidebar, responsive wide-screen layout,
  background keep-running mode.

* Wed Oct 28 2026 Emin G. <emin.by@outlook.com> - 0.1.0-beta-1
- Initial GTK3 release
