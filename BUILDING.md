# Rebuild the Doom 3 U1 port

The corresponding-source asset contains the engine at its pinned revision, the U1 patch, the port's build scripts, the FrameRef producer files linked into the engine, and the Debian source packages for the separate runtime libraries. Extract that ZIP into a work directory.

1. Apply `d3es-u1.patch` to `upstream/d3es` with `git apply`. The unmodified revision is `be1fa3f04eb2618c94ab0d502ab72f9af6267a04`.
2. Cross-build `doom-u1-frame-bridge.o` with `python u1-port/build_frame_bridge.py --fluid-source frame-ref --sysroot <linux-arm64-sysroot> --llvm-bin <clang-and-lld-directory> --output <objects>`.
3. Use `python u1-port/build_engine.py --zig <zig> --oem-libs <u1-arm64-sdl2-and-zlib> --deps <arm64-openal-sdl2-and-gles-sysroot> --zlib-headers <zlib-include> --gles-headers <khronos-include> --output <engine-build> --offscreen --frame-object <objects>/doom-u1-frame-bridge.o --fluid-source frame-ref`. The engine build uses Linux ARM64, Cortex-A53, and glibc ABI 2.38 or earlier.
4. Build the USB entry with `zig cc -target aarch64-linux-gnu.2.38 -mcpu=cortex_a53 -std=c11 -O2 port/launch.c -o doom3-usb-entry`. The entry translates the portable Games environment into engine arguments and validates the expected local game data.
5. To rebuild the USB archive, prepare the ARM64 engine and the libraries listed in [Third-party notices](THIRD-PARTY.md). Run `python port/package_usb.py --help` for the tested packaging interface. The input archive has the trusted port's original module layout, with `bin/dhewm3-u1-offscreen`, `COPYING.txt` and `lib/` below `fluid-games/adapters/doom3/`. The output uses the general portable Games format.

The display receiver belongs to the portable Games platform in Fluid. This package uses the direct LCD path and does not include printer firmware or the retail game archives.
