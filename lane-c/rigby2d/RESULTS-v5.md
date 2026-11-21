[02:02:55] === LANE C GPU SMOKE TESTS v5 START ===
[02:02:55] $ nvidia-smi
[02:02:56]   -> rc=0
Sat Nov 21 02:02:56 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.178.04             Driver Version: 580.178.04     CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  Tesla T4                       Off |   00000000:00:04.0 Off |                    0 |
| N/A   51C    P8             10W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+
|   1  Tesla T4                       Off |   00000000:00:05.0 Off |                    0 |
| N/A   46C    P8             10W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
[02:02:56] $ uname -a; cat /etc/os-release | head -3; whoami; echo $HOME
[02:02:56]   -> rc=0
Linux 5415afa5894d 6.18.55+ #1 SMP Thu Oct 22 16:37:21 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
PRETTY_NAME="Ubuntu 24.04.4 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
root
/root
[02:02:56] $ which python3 node npm ffmpeg melt xvfb-run git curl; python3 --version
[02:02:56]   -> rc=0
/usr/bin/python3
/tools/node/bin/node
/tools/node/bin/npm
/usr/bin/ffmpeg
/usr/bin/xvfb-run
/usr/bin/git
/usr/bin/curl
Python 3.13.16
[02:02:56] $ ls -R /kaggle/input 2>&1 | head -30
[02:02:56]   -> rc=0
/kaggle/input:
smoke-test-inputs-20261120

/kaggle/input/smoke-test-inputs-20261120:
cut111-ozzie-poster-sfx.mp4
cut112-phone-screen-sfx.mp4
kdenlive-26.08.3-x86_64.AppImage
Rigby2D_0.5.1_amd64.AppImage
[02:02:56] $ apt-get update -qq && apt-get install -y -qq xvfb ffmpeg git curl xz-utils libgl1 libegl1 libglib2.0-0 libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 libcairo2 libatspi2.0-0 2>&1 | tail -5
[02:03:17]   -> rc=0
/sbin/ldconfig.real: /usr/local/lib/libhwloc.so.15 is not a symbolic link

Processing triggers for man-db (2.12.0-4build2) ...
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Setting up at-spi2-core (2.52.0-1build1) ...
W: Skipping acquire of configured file 'main/source/Sources' as repository 'https://r2u.stat.illinois.edu/ubuntu noble InRelease' does not seem to provide it (sources.list entry misspelt?)
[02:03:17] $ node --version; npm --version
[02:03:18]   -> rc=0
v22.23.4
10.8.2
[02:03:18] staged Rigby2D_0.5.1_amd64.AppImage: 96979448 B (from /kaggle/input/smoke-test-inputs-20261120/Rigby2D_0.5.1_amd64.AppImage)
[02:03:18] sha256 Rigby2D_0.5.1_amd64.AppImage: 27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee
[02:03:18] sha256 OK
[02:03:19] staged kdenlive-26.08.3-x86_64.AppImage: 214346232 B (from /kaggle/input/smoke-test-inputs-20261120/kdenlive-26.08.3-x86_64.AppImage)
[02:03:20] sha256 kdenlive-26.08.3-x86_64.AppImage: 2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671
[02:03:20] sha256 OK
[02:03:20] staged cut111-ozzie-poster-sfx.mp4: 17851513 B (from /kaggle/input/smoke-test-inputs-20261120/cut111-ozzie-poster-sfx.mp4)
[02:03:20] staged cut112-phone-screen-sfx.mp4: 12534932 B (from /kaggle/input/smoke-test-inputs-20261120/cut112-phone-screen-sfx.mp4)
[02:03:20] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 /kaggle/working/dl/cut111-ozzie-poster-sfx.mp4
[02:03:20]   -> rc=0
codec_name=h264
width=1920
height=1080
r_frame_rate=24/1
codec_name=aac
r_frame_rate=0/0
duration=20.000000
size=17851513
[02:03:20] === TEST 1: Rigby2D 0.5.1 on GPU ===
[02:03:20] $ chmod +x /kaggle/working/dl/Rigby2D_0.5.1_amd64.AppImage
[02:03:20]   -> rc=0 (no output)
[02:03:20] $ cd /kaggle/working/rigby-app && /kaggle/working/dl/Rigby2D_0.5.1_amd64.AppImage --appimage-extract 2>&1 | tail -3; ls squashfs-root/ | head
[02:03:21]   -> rc=0
AppRun
apprun-hooks
AppRun.wrapped
Rigby2D.desktop
rigby2d.png
Rigby2D.png
usr
[02:03:21] $ ls /kaggle/working/rigby-app/squashfs-root; ls /kaggle/working/rigby-app/squashfs-root/usr/bin 2>/dev/null | head -20; find /kaggle/working/rigby-app/squashfs-root -maxdepth 3 -name '*.rigby' 2>/dev/null | head
[02:03:21]   -> rc=0
AppRun
apprun-hooks
AppRun.wrapped
Rigby2D.desktop
rigby2d.png
Rigby2D.png
usr
rigby2d
[02:03:21] $ timeout 25 xvfb-run -a /kaggle/working/rigby-app/squashfs-root/AppRun --help 2>&1 | head -10; echo APPRUN_DONE
[02:03:46]   -> rc=0
libEGL warning: DRI3 error: Could not get DRI3 device
libEGL warning: Ensure your X server supports DRI3 to get accelerated rendering
APPRUN_DONE
[02:03:46] $ git clone --depth 1 https://github.com/jaisurya-dev-art/rigby2d.git /kaggle/working/rigby2d-src 2>&1 | tail -3
[02:03:50]   -> rc=0
Cloning into '/kaggle/working/rigby2d-src'...
[02:03:50] $ ls /kaggle/working/rigby2d-src/bin/ /kaggle/working/rigby2d-src/branding/nila/ 2>&1
[02:03:50]   -> rc=0
/kaggle/working/rigby2d-src/bin/:
rigby.js

/kaggle/working/rigby2d-src/branding/nila/:
export
nila.rigby
thumbnail.png
[02:03:50] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js --help 2>&1 | head -5
[02:03:50]   -> rc=0
Rigby2D command-line tool 0.6.0

Usage: rigby <command> [arguments] [--json]

Commands:
[02:03:50] $ cd /kaggle/working/rigby2d-src && npm install --no-audit --no-fund 2>&1 | tail -3
[02:04:10]   -> rc=0
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
[02:04:10] $ cd /kaggle/working/rigby2d-src && node -e "console.log('playwright pin:', (require('./package.json').devDependencies||{}).playwright || 'none')" 2>&1 | tail -2
[02:04:10]   -> rc=0
playwright pin: ^1.64.1
[02:04:10] $ cd /kaggle/working/rigby2d-src && npx playwright install chromium 2>&1 | tail -3
[02:04:28]   -> rc=0
|■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■        |  90% of 120 MiB
|■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■| 100% of 120 MiB
Chrome Headless Shell 156.0.8078.4 (playwright chromium-headless-shell v1248) downloaded to /root/.cache/ms-playwright/chromium_headless_shell-1248
[02:04:28] $ cd /kaggle/working/rigby2d-src && npx playwright --version 2>&1 | tail -1; ls /root/.cache/ms-playwright/ 2>&1 | head
[02:04:29]   -> rc=0
Version 1.64.1
chromium-1248
chromium_headless_shell-1248
ffmpeg-1013
[02:04:29] $ cd /kaggle/working/rigby2d-src && (npx playwright install-deps chromium 2>&1 | tail -3 || true)
[02:04:40]   -> rc=0
Setting up xfonts-scalable (1:1.0.3-1.3) ...
Setting up fonts-unifont (1:15.1.01-1build1) ...
Processing triggers for fontconfig (2.15.0-1.1ubuntu2) ...
[02:04:40] NILA demo project: /kaggle/working/rigby2d-src/branding/nila/nila.rigby (2355401 B)
[02:04:40] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js inspect /kaggle/working/rigby2d-src/branding/nila/nila.rigby --json > /tmp/nila-inspect.json 2>/tmp/nila-inspect.err; echo INSPECT_RC=$?; wc -c /tmp/nila-inspect.json
[02:04:40]   -> rc=0
INSPECT_RC=0
2999 /tmp/nila-inspect.json
[02:04:40] NILA animations: ['idle', 'wave', 'promo']
[02:04:40] $ ldconfig -p 2>/dev/null | grep -i -E 'libEGL|libGLES|libnvidia' | head -15; echo ---; ls /usr/lib/x86_64-linux-gnu/ 2>/dev/null | grep -i -E 'nvidia|EGL' | head -10; echo ---; ls /usr/local/nvidia 2>/dev/null | head
[02:04:40]   -> rc=0
	libnvidia-wayland-client.so.580.178.04 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-wayland-client.so.580.178.04
	libnvidia-vksc-core.so.1 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-vksc-core.so.1
	libnvidia-tls.so.580.178.04 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-tls.so.580.178.04
	libnvidia-sandboxutils.so.1 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-sandboxutils.so.1
	libnvidia-sandboxutils.so (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-sandboxutils.so
	libnvidia-rtcore.so.580.178.04 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-rtcore.so.580.178.04
	libnvidia-ptxjitcompiler.so.1 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-ptxjitcompiler.so.1
	libnvidia-ptxjitcompiler.so (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-ptxjitcompiler.so
	libnvidia-present.so.580.178.04 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-present.so.580.178.04
	libnvidia-pkcs11.so.580.178.04 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-pkcs11.so.580.178.04
	libnvidia-pkcs11-openssl3.so.580.178.04 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-pkcs11-openssl3.so.580.178.04
	libnvidia-opticalflow.so.1 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-opticalflow.so.1
	libnvidia-opticalflow.so (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-opticalflow.so
	libnvidia-opencl.so.1 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-opencl.so.1
	libnvidia-nvvm70.so.4 (libc6,x86-64) => /usr/local/nvidia/lib64/libnvidia-nvvm70.so.4
---
libEGL_mesa.so.0
libEGL_mesa.so.0.0.0
libEGL.so.1
libEGL.so.1.1.0
libwayland-egl.so.1
libwayland-egl.so.1.22.0
---
lib64
[02:04:40] $ apt-cache policy libnvidia-gl-580 2>&1 | head -8; apt-get install -y -qq libnvidia-gl-580 2>&1 | tail -3; echo ---; ldconfig -p 2>/dev/null | grep -i 'libEGL_nvidia' | head -5; ls /usr/share/vulkan/icd.d/ 2>/dev/null; ls /usr/share/glvnd/egl_vendor.d/ 2>/dev/null
[02:05:14]   -> rc=0
libnvidia-gl-580:
  Installed: (none)
  Candidate: 580.196.07-1ubuntu1
  Version table:
     580.196.07-1ubuntu1 600
        600 https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2404/x86_64  Packages
     580.178.04-1ubuntu1 600
        600 https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2404/x86_64  Packages
/sbin/ldconfig.real: /usr/local/lib/libhwloc.so.15 is not a symbolic link

Processing triggers for man-db (2.12.0-4build2) ...
---
	libEGL_nvidia.so.0 (libc6,x86-64) => /usr/local/nvidia/lib64/libEGL_nvidia.so.0
	libEGL_nvidia.so.0 (libc6,x86-64) => /lib/x86_64-linux-gnu/libEGL_nvidia.so.0
nvidia_icd.json
10_nvidia.json
50_mesa.json
[02:05:14] $ cd /kaggle/working/rigby2d-src && git checkout -- src/cli/render.js && sed -i "s/--use-angle=d3d11/--use-angle=gl-egl/" src/cli/render.js && grep -n 'GPU_ARGS =' src/cli/render.js
[02:05:14]   -> rc=0
26:export const GPU_ARGS = ['--use-angle=gl-egl', '--enable-gpu', '--ignore-gpu-blocklist', '--force_high_performance_gpu'];
[02:05:14] $ rm -f /kaggle/working/out/rigby-nila-frames/*.png
[02:05:14]   -> rc=0 (no output)
[02:05:14] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js render /kaggle/working/rigby2d-src/branding/nila/nila.rigby --animation idle --out /kaggle/working/out/rigby-nila-frames --format png --engine chromium --width 1280 --height 720 --fps 24 2>&1 | tail -20
[02:05:19]   -> rc=0
GPU: ANGLE (NVIDIA Corporation, Tesla T4/PCIe/SSE2, OpenGL ES 3.2)
Rendering idle: 73 frame(s) at 1280×720, 24 fps → png
  frame 1/73
  frame 30/73
  frame 68/73
  frame 73/73
Rendered with Chromium on ANGLE (NVIDIA Corporation, Tesla T4/PCIe/SSE2, OpenGL ES 3.2)
idle: 73 frame(s), 73 file(s) → /kaggle/working/out/rigby-nila-frames/NILA_idle_0000.png
[02:05:19] angle gl-egl: frames=73
[02:05:19] GPU RENDER OK with angle gl-egl
[02:05:19] assembling 73 frames from /kaggle/working/out/rigby-nila-frames -> /kaggle/working/out/rigby2d-nila-gpu.mp4
[02:05:19]   frame NILA_idle_0000.png 125353 B
[02:05:19]   frame NILA_idle_0001.png 126890 B
[02:05:19]   frame NILA_idle_0072.png 125459 B
[02:05:19] mid-frame mean brightness (0-255): 12.6
[02:05:19] ffmpeg image pattern: NILA_idle_%04d.png
[02:05:19] $ ffmpeg -y -v error -framerate 24 -i /kaggle/working/out/rigby-nila-frames/NILA_idle_%04d.png -c:v libx264 -pix_fmt yuv420p /kaggle/working/out/rigby2d-nila-gpu.mp4
[02:05:20]   -> rc=0 (no output)
[02:05:20] PRODUCT: /kaggle/working/out/rigby2d-nila-gpu.mp4 151112 B sha256=e40f67f512cee4e08a091db1618f6cc4dc52ff17d8fe1e2c5e83c82dcf8536df
[02:05:20] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=noprint_wrappers=1 /kaggle/working/out/rigby2d-nila-gpu.mp4
[02:05:20]   -> rc=0
codec_name=h264
width=1280
height=720
duration=3.041667
size=151112
[02:05:20] $ nvidia-smi --query-gpu=name,utilization.gpu,memory.used --format=csv
[02:05:20]   -> rc=0
name, utilization.gpu [%], memory.used [MiB]
Tesla T4, 0 %, 0 MiB
Tesla T4, 0 %, 0 MiB
[02:05:20] TEST 1 Rigby2D GPU: PASS (angle=gl-egl); CPU-fallback product: NO
[02:05:20] === TEST 2: Kdenlive 26.08.3 OpenGL effects on GPU ===
[02:05:20] $ chmod +x /kaggle/working/dl/kdenlive-26.08.3-x86_64.AppImage
[02:05:20]   -> rc=0 (no output)
[02:05:20] $ cd /kaggle/working/kdenlive-app && /kaggle/working/dl/kdenlive-26.08.3-x86_64.AppImage --appimage-extract 2>&1 | tail -3; ls squashfs-root/usr/bin/ | head -30
[02:05:22]   -> rc=0
ffmpeg
ffplay
ffprobe
kdenlive
kdenlive_render
melt
melt-7
qt.conf
update-mime-database
[02:05:22] $ ls -la /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt 2>&1; /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -version 2>&1 | head -5
[02:05:22]   -> rc=0
lrwxrwxrwx 1 root root 6 Nov 21 02:05 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -> melt-7
melt 7.43.0
Copyright (C) 2002-2026 Meltytech, LLC
<https://www.mltframework.org/>
This is free software; see the source for copying conditions.  There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
[02:05:22] $ /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -query filters 2>&1 | grep -i movit
[02:05:23]   -> rc=0
  - movit.blur
  - movit.crop
  - movit.diffusion
  - movit.flip
  - movit.glow
  - movit.lift_gamma_gain
  - movit.mirror
  - movit.opacity
  - movit.overlay_mode
  - movit.rect
  - movit.saturation
  - movit.sharpen
  - movit.vignette
  - movit.white_balance
[02:05:23] $ timeout 45 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/kdenlive --version 2>&1 | head -5; echo RC=$?
[02:05:23]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

RC=0
[02:05:23] $ find /kaggle/working/kdenlive-app/squashfs-root -iname '*movit*' 2>/dev/null | head -20
[02:05:23]   -> rc=0
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/libmovit.so.8
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7/libmltmovit.so
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/libmovit.so.8.0.3
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/libmovit.so
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_lift_gamma_gain.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_diffusion.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_glow.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_opacity.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_mirror.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_white_balance.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_saturation.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_rect.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_unsharp_mask.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_vignette.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_flip.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_blur.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_deconvolution_sharpen.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/filter/movit.opacity
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/filter/movit.blur
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit
[02:05:23] $ cd /tmp && curl -L --retry 2 -o movit-orig.tar.gz http://deb.debian.org/debian/pool/main/m/movit/movit_1.7.1.orig.tar.gz 2>&1 | tail -2; ls -lh movit-orig.tar.gz
[02:05:23]   -> rc=0
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100  592k  100  592k    0     0  17.4M      0 --:--:-- --:--:-- --:--:-- 18.0M
-rw-r--r-- 1 root root 593K Nov 21 02:05 movit-orig.tar.gz
[02:05:23] $ cd /tmp && rm -rf movitsrc && mkdir movitsrc && tar -xzf movit-orig.tar.gz -C movitsrc --strip-components=1 2>&1 | tail -2; find movitsrc \( -name '*.frag' -o -name '*.vert' -o -name '*.comp' \) | wc -l; find movitsrc -name '*.frag' | head -5
[02:05:24]   -> rc=0
53
movitsrc/ycbcr_conversion_effect.frag
movitsrc/blur_effect.frag
movitsrc/lift_gamma_gain_effect.frag
movitsrc/footer.frag
movitsrc/gamma_expansion_effect.frag
[02:05:24] $ mkdir -p /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit && find /tmp/movitsrc \( -name '*.frag' -o -name '*.vert' -o -name '*.comp' \) -exec cp {} /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ \; ; ls /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ | wc -l; ls /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ | head -8
[02:05:24]   -> rc=0
53
add.frag
alpha_division_effect.frag
alpha_multiplication_effect.frag
blue.frag
blur_effect.frag
colorspace_conversion_effect.frag
complex_modulate_effect.frag
deconvolution_sharpen_effect.frag
[02:05:24] hook env: MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ 
[02:05:24] melt env variant: (plain)
[02:05:24] $ cd /kaggle/working/dl && timeout 570 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.glow -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[02:05:24]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: minimal, vnc, linuxfb, minimalegl, vkkhrdisplay, eglfs, offscreen, wayland-brcm, wayland-egl, wayland, xcb.

Aborted (core dumped)
[02:05:24] filter movit.glow did not produce output (rc=0); trying next
[02:05:24] $ cd /kaggle/working/dl && timeout 570 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.blur -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[02:05:25]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: minimal, vnc, linuxfb, minimalegl, vkkhrdisplay, eglfs, offscreen, wayland-brcm, wayland-egl, wayland, xcb.

Aborted (core dumped)
[02:05:25] filter movit.blur did not produce output (rc=0); trying next
[02:05:25] $ cd /kaggle/working/dl && timeout 570 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.saturation -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[02:05:26]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: minimal, vnc, linuxfb, minimalegl, vkkhrdisplay, eglfs, offscreen, wayland-brcm, wayland-egl, wayland, xcb.

Aborted (core dumped)
[02:05:26] filter movit.saturation did not produce output (rc=0); trying next
[02:05:26] melt env variant: MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ 
[02:05:26] $ cd /kaggle/working/dl && MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ timeout 570 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.glow -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[02:05:26]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: minimal, vnc, linuxfb, minimalegl, vkkhrdisplay, eglfs, offscreen, wayland-brcm, wayland-egl, wayland, xcb.

Aborted (core dumped)
[02:05:26] filter movit.glow did not produce output (rc=0); trying next
[02:05:26] $ cd /kaggle/working/dl && MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ timeout 570 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.blur -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[02:05:27]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: minimal, vnc, linuxfb, minimalegl, vkkhrdisplay, eglfs, offscreen, wayland-brcm, wayland-egl, wayland, xcb.

Aborted (core dumped)
[02:05:27] filter movit.blur did not produce output (rc=0); trying next
[02:05:27] $ cd /kaggle/working/dl && MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ timeout 570 xvfb-run -a /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.saturation -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[02:05:28]   -> rc=0
qt.qpa.xcb: could not connect to display :109
qt.qpa.plugin: From 6.5.0, xcb-cursor0 or libxcb-cursor0 is needed to load the Qt xcb platform plugin.
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: minimal, vnc, linuxfb, minimalegl, vkkhrdisplay, eglfs, offscreen, wayland-brcm, wayland-egl, wayland, xcb.

Aborted (core dumped)
[02:05:28] filter movit.saturation did not produce output (rc=0); trying next
[02:05:28] melt movit variants failed; filters tried: ['movit.glow [plain]', 'movit.blur [plain]', 'movit.saturation [plain]', 'movit.glow [hook-env]', 'movit.blur [hook-env]', 'movit.saturation [hook-env]']
[02:05:28] $ nvidia-smi --query-gpu=name,utilization.gpu,memory.used --format=csv
[02:05:28]   -> rc=0
name, utilization.gpu [%], memory.used [MiB]
Tesla T4, 0 %, 0 MiB
Tesla T4, 0 %, 0 MiB
[02:05:28] TEST 2 Kdenlive OpenGL: FAIL
[02:05:28] $ rm -rf /kaggle/working/rigby-app /kaggle/working/kdenlive-app /kaggle/working/rigby2d-src /kaggle/working/dl /tmp/movitpkg /tmp/movitsrc /tmp/movit-orig.tar.gz; du -sh /kaggle/working 2>&1 | tail -2
[02:05:29]   -> rc=0
9.4M	/kaggle/working
[02:05:29] === SUMMARY ===
[02:05:29] Rigby2D 0.5.1 GPU render: PASS (angle=gl-egl)
[02:05:29] Rigby2D CPU-fallback product: NO
[02:05:29] Kdenlive 26.08.3 OpenGL render: FAIL
[02:05:29] OUT: rigby2d-nila-gpu.mp4 151112 B
[02:05:29] === LANE C DONE ===
