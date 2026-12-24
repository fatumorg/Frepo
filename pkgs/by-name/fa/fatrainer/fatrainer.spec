%global debug_package %{nil}

Name:           fatrainer
Version:        @pkgver@
Release:        1%{?dist}
Summary:        FaTrainer launcher: in-game trainer for Dying Light through Proton
License:        MIT
URL:            https://github.com/fatumorg/FaTrainer
Source0:        @url@
ExclusiveArch:  x86_64
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXext-devel
BuildRequires:  libXfixes-devel
BuildRequires:  libXi-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXrender-devel
Requires:       libglvnd-glx
Requires:       libX11
Requires:       libXcursor
Requires:       libXext
Requires:       libXi
Requires:       libXinerama
Requires:       libXrandr
Requires:       libXrender
Requires:       curl

%description
The FaTrainer launcher finds Dying Light in your Steam libraries, puts the
trainer next to the game and starts it through Proton.

%prep
%autosetup -n @srcdir@

%build
sed -i 's/installer_newer ? installer : ReleaseInfo{}/ReleaseInfo{}/' installer/ui.h
grep -q 'installer_update = ReleaseInfo{};' installer/ui.h
gcc -O2 -D_GLFW_X11 -D_DEFAULT_SOURCE -Ithird_party/glfw/include -c third_party/glfw/src/*.c
g++ -O2 -std=c++17 -o fatrainer installer/main_linux.cpp third_party/imgui/imgui*.cpp third_party/imgui/backends/imgui_impl_glfw.cpp third_party/imgui/backends/imgui_impl_opengl3.cpp *.o -Ithird_party/imgui -Isrc -Iinstaller -Ithird_party/glfw/include -DGLFW_INCLUDE_NONE -DIMGUI_DISABLE_DEMO_WINDOWS -DIMGUI_DISABLE_DEBUG_TOOLS -ldl -lpthread -lm

%install
install -Dpm755 fatrainer %{buildroot}%{_bindir}/fatrainer
install -Dpm644 installer/icon.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/fatrainer.png
install -d %{buildroot}%{_datadir}/applications
printf '%s\n' '[Desktop Entry]' 'Type=Application' 'Name=FaTrainer' 'GenericName=Dying Light trainer' 'Comment=Play Dying Light with FaTrainer' 'Exec=fatrainer' 'Icon=fatrainer' 'Categories=Game;' 'Keywords=Dying Light;trainer;cheats;' 'StartupWMClass=fatrainer' > %{buildroot}%{_datadir}/applications/fatrainer.desktop

%files
%license LICENSE
%{_bindir}/fatrainer
%{_datadir}/applications/fatrainer.desktop
%{_datadir}/icons/hicolor/256x256/apps/fatrainer.png
