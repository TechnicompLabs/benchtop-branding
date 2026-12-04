#
# spec file for package tc-benchtop-branding
# Technicomp Benchtop Linux - branding: the Technicomp logos and wallpaper.
#
# Built directly from git (OBS scmsync). As in tc-benchtop-settings, the
# installed files are laid out in this repository as a filesystem tree (usr/)
# that mirrors their final paths, and the spec installs that tree verbatim.
# tools/make-logos generates usr/share/pixmaps/distribution-logos/ from
# source/TECHNICOMP-LABS-LOGO.svg, and tools/make-wallpaper the backgrounds in
# usr/share/backgrounds/tc-benchtop/ from source/TECHNICOMP-LABS-LOGO.png; see
# README.md. tools/make-logos also generates the images of the GRUB theme in
# usr/share/grub2/themes/openSUSE/.
#
Name:           tc-benchtop-branding
Version:        0.1.0
Release:        0
Summary:        Technicomp Benchtop Linux branding
License:        CC-BY-SA-4.0 AND MIT
URL:            https://github.com/TechnicompLabs/benchtop-branding
Source0:        LICENSE
Source1:        COPYING.artwork
BuildArch:      noarch
# the fonts of the GRUB theme are copied from openSUSE's. That package requires
# "grub2 or grub2-common", a choice the Build Service does not make by itself
# ("have choice"); grub2-common, the one without the boot loader, settles it
BuildRequires:  grub2-branding-openSUSE
BuildRequires:  grub2-common
Requires:       distribution-logos-tc-benchtop = %{version}

%description
Branding of Technicomp Benchtop Linux: the default GNOME desktop background,
the navy board, and an alternative with one image for the light style and one
for the dark style, all offered under Settings, Appearance. The Technicomp
logos are in distribution-logos-tc-benchtop, and the boot menu theme of the
installer medium is in grub2-branding-tc-benchtop.

%package -n distribution-logos-tc-benchtop
Summary:        Technicomp logos for Technicomp Benchtop Linux
License:        CC-BY-SA-4.0
# In place of openSUSE's logos (distribution-logos-openSUSE-Tumbleweed), with
# the same file names, so that openSUSE's own references show Technicomp's.
Provides:       distribution-logos
Conflicts:      distribution-logos

%description -n distribution-logos-tc-benchtop
The Technicomp logos, at the paths of openSUSE's distribution logos. openSUSE's
packages refer to them: the BGRT boot splash draws light-inline.png at the
bottom of the screen, the GDM login screen shows light-inline.svg, the
distributor-logo icons link to the square logos, and Cockpit uses the icons.

%package -n grub2-branding-tc-benchtop
Summary:        Technicomp boot menu theme for GRUB
License:        CC-BY-SA-4.0 AND CC-BY-SA-3.0
# In place of grub2-branding-openSUSE, at its path and under its theme name
# (openSUSE): the scripts that build Agama's installer image write a boot menu
# that uses the theme named SLE or the one named openSUSE (fix_bootconfig).
Provides:       grub2-branding = %{version}
Conflicts:      grub2-branding

%description -n grub2-branding-tc-benchtop
The boot menu theme of the Technicomp Benchtop Linux installer medium, whose
boot loader is GRUB: openSUSE's theme with the Technicomp logo and colors.
An installed system starts with systemd-boot and does not need this package.

%prep
cp %{SOURCE0} %{SOURCE1} .

%build
# nothing to build

%install
# The files are a filesystem tree (usr/) that mirrors their install paths.
# Under OBS scmsync the repository tree is exposed in the RPM source directory;
# copy it verbatim. The base is auto-detected, as in tc-benchtop-settings, so
# the build does not depend on the exact source layout of the scm bridge.
treeroot=
for base in "%{_sourcedir}" "%{_sourcedir}/%{name}-%{version}" "%{_topdir}/SOURCES" "%{_builddir}/%{name}-%{version}" "%{_builddir}" "$PWD"; do
    if [ -d "$base/usr/share/pixmaps/distribution-logos" ]; then
        treeroot="$base"
        break
    fi
done
if [ -z "$treeroot" ]; then
    echo "ERROR: file tree (usr/) not found under the build sources" >&2
    exit 1
fi
install -d "%{buildroot}"
( cd "$treeroot" && cp -a --no-preserve=ownership usr "%{buildroot}/" )
# The GRUB theme's fonts are openSUSE's, under the names by which the boot menu
# of Agama's installer image loads them, with the license they come under.
for font in ascii.pf2 DejaVuSans-Bold14.pf2 DejaVuSans10.pf2 DejaVuSans12.pf2; do
    install -m 0644 %{_datadir}/grub2/themes/openSUSE/$font \
        %{buildroot}%{_datadir}/grub2/themes/openSUSE/$font
done
cp %{_datadir}/grub2/themes/openSUSE/COPYING.CC-BY-SA-3.0 .

%files
%license LICENSE COPYING.artwork
# wallpapers
%dir %{_datadir}/backgrounds
%{_datadir}/backgrounds/tc-benchtop
# their entries in Settings, Appearance
%dir %{_datadir}/gnome-background-properties
%{_datadir}/gnome-background-properties/tc-benchtop.xml
# the default background
%dir %{_datadir}/glib-2.0
%dir %{_datadir}/glib-2.0/schemas
%{_datadir}/glib-2.0/schemas/90-tc-benchtop-branding.gschema.override

%files -n distribution-logos-tc-benchtop
%license COPYING.artwork
%{_datadir}/pixmaps/distribution-logos

%files -n grub2-branding-tc-benchtop
%license COPYING.artwork COPYING.CC-BY-SA-3.0
%dir %{_datadir}/grub2
%dir %{_datadir}/grub2/themes
%{_datadir}/grub2/themes/openSUSE

%changelog
