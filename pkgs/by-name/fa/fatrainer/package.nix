{ lib, stdenv, makeDesktopItem, curl, libGL, libx11, libxcursor, libxext, libxfixes, libxi, libxinerama, libxrandr, libxrender, frepo }:

let
  desktop = makeDesktopItem {
    name = "fatrainer";
    desktopName = "FaTrainer";
    genericName = "Dying Light trainer";
    comment = "Play Dying Light with FaTrainer";
    exec = "fatrainer";
    icon = "fatrainer";
    categories = [ "Game" ];
    keywords = [ "Dying Light" "trainer" "cheats" ];
    startupWMClass = "fatrainer";
  };
  loaded = [ libGL libx11 libxcursor libxext libxi libxinerama libxrandr libxrender ];
in
stdenv.mkDerivation {
  pname = "fatrainer";
  inherit (frepo) version src;
  buildInputs = loaded ++ [ libxfixes ];
  postPatch = ''
    substituteInPlace installer/ui.h --replace-fail 'installer_newer ? installer : ReleaseInfo{}' 'ReleaseInfo{}'
    substituteInPlace installer/platform.h --replace-fail '{"curl",' '{"${lib.getExe curl}",'
  '';
  buildPhase = ''
    runHook preBuild
    $CC -O2 -D_GLFW_X11 -D_DEFAULT_SOURCE -Ithird_party/glfw/include -c third_party/glfw/src/*.c
    $CXX -O2 -std=c++17 -o fatrainer installer/main_linux.cpp third_party/imgui/imgui*.cpp third_party/imgui/backends/imgui_impl_glfw.cpp third_party/imgui/backends/imgui_impl_opengl3.cpp *.o -Ithird_party/imgui -Isrc -Iinstaller -Ithird_party/glfw/include -DGLFW_INCLUDE_NONE -DIMGUI_DISABLE_DEMO_WINDOWS -DIMGUI_DISABLE_DEBUG_TOOLS -ldl -lpthread -lm
    runHook postBuild
  '';
  installPhase = ''
    runHook preInstall
    install -Dm755 fatrainer $out/bin/fatrainer
    install -Dm644 installer/icon.png $out/share/icons/hicolor/256x256/apps/fatrainer.png
    install -Dm644 ${desktop}/share/applications/fatrainer.desktop $out/share/applications/fatrainer.desktop
    runHook postInstall
  '';
  postFixup = ''
    patchelf --add-rpath ${lib.makeLibraryPath loaded} $out/bin/fatrainer
  '';
  meta = {
    description = "FaTrainer launcher: in-game trainer for Dying Light through Proton";
    homepage = "https://github.com/fatumorg/FaTrainer";
    license = lib.licenses.mit;
    platforms = [ "x86_64-linux" ];
    mainProgram = "fatrainer";
  };
}
