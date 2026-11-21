[03:35:20] === LANE C GPU SMOKE TESTS v6 START ===
[03:35:20] $ nvidia-smi
[03:35:20]   -> rc=0
Sat Nov 21 03:35:20 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.178.04             Driver Version: 580.178.04     CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  Tesla T4                       Off |   00000000:00:04.0 Off |                    0 |
| N/A   36C    P8              9W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+
|   1  Tesla T4                       Off |   00000000:00:05.0 Off |                    0 |
| N/A   35C    P8              9W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
[03:35:20] $ uname -a; cat /etc/os-release | head -3; whoami; echo $HOME
[03:35:20]   -> rc=0
Linux 2a28258379b7 6.18.55+ #1 SMP Thu Oct 22 16:37:21 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
PRETTY_NAME="Ubuntu 24.04.4 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
root
/root
[03:35:20] $ which python3 node npm ffmpeg melt xvfb-run git curl; python3 --version
[03:35:20]   -> rc=0
/usr/bin/python3
/tools/node/bin/node
/tools/node/bin/npm
/usr/bin/ffmpeg
/usr/bin/xvfb-run
/usr/bin/git
/usr/bin/curl
Python 3.13.16
[03:35:20] $ ls -R /kaggle/input 2>&1 | head -30
[03:35:21]   -> rc=0
/kaggle/input:
smoke-test-inputs-20261120

/kaggle/input/smoke-test-inputs-20261120:
cut111-ozzie-poster-sfx.mp4
cut112-phone-screen-sfx.mp4
kdenlive-26.08.3-x86_64.AppImage
Rigby2D_0.5.1_amd64.AppImage
[03:35:21] $ apt-get update -qq && apt-get install -y -qq xvfb ffmpeg git curl xz-utils libgl1 libegl1 libglib2.0-0 libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 libcairo2 libatspi2.0-0 libxcb-cursor0 2>&1 | tail -5
[03:35:43]   -> rc=0
/sbin/ldconfig.real: /usr/local/lib/libhwloc.so.15 is not a symbolic link

Processing triggers for man-db (2.12.0-4build2) ...
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Setting up at-spi2-core (2.52.0-1build1) ...
W: Skipping acquire of configured file 'main/source/Sources' as repository 'https://r2u.stat.illinois.edu/ubuntu noble InRelease' does not seem to provide it (sources.list entry misspelt?)
[03:35:43] $ node --version; npm --version
[03:35:44]   -> rc=0
v22.23.4
10.8.2
[03:35:45] staged Rigby2D_0.5.1_amd64.AppImage: 96979448 B (from /kaggle/input/smoke-test-inputs-20261120/Rigby2D_0.5.1_amd64.AppImage)
[03:35:45] sha256 Rigby2D_0.5.1_amd64.AppImage: 27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee
[03:35:45] sha256 OK
[03:35:46] staged kdenlive-26.08.3-x86_64.AppImage: 214346232 B (from /kaggle/input/smoke-test-inputs-20261120/kdenlive-26.08.3-x86_64.AppImage)
[03:35:46] sha256 kdenlive-26.08.3-x86_64.AppImage: 2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671
[03:35:46] sha256 OK
[03:35:46] staged cut111-ozzie-poster-sfx.mp4: 17851513 B (from /kaggle/input/smoke-test-inputs-20261120/cut111-ozzie-poster-sfx.mp4)
[03:35:47] staged cut112-phone-screen-sfx.mp4: 12534932 B (from /kaggle/input/smoke-test-inputs-20261120/cut112-phone-screen-sfx.mp4)
[03:35:47] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 /kaggle/working/dl/cut111-ozzie-poster-sfx.mp4
[03:35:47]   -> rc=0
codec_name=h264
width=1920
height=1080
r_frame_rate=24/1
codec_name=aac
r_frame_rate=0/0
duration=20.000000
size=17851513
[03:35:47] === TEST 1: Rigby2D 0.5.1 on GPU ===
[03:35:47] $ chmod +x /kaggle/working/dl/Rigby2D_0.5.1_amd64.AppImage
[03:35:47]   -> rc=0 (no output)
[03:35:47] $ cd /kaggle/working/rigby-app && /kaggle/working/dl/Rigby2D_0.5.1_amd64.AppImage --appimage-extract 2>&1 | tail -3; ls squashfs-root/ | head
[03:35:48]   -> rc=0
AppRun
apprun-hooks
AppRun.wrapped
Rigby2D.desktop
rigby2d.png
Rigby2D.png
usr
[03:35:48] $ ls /kaggle/working/rigby-app/squashfs-root; ls /kaggle/working/rigby-app/squashfs-root/usr/bin 2>/dev/null | head -20; find /kaggle/working/rigby-app/squashfs-root -maxdepth 3 -name '*.rigby' 2>/dev/null | head
[03:35:48]   -> rc=0
AppRun
apprun-hooks
AppRun.wrapped
Rigby2D.desktop
rigby2d.png
Rigby2D.png
usr
rigby2d
[03:35:48] $ timeout 25 xvfb-run -a /kaggle/working/rigby-app/squashfs-root/AppRun --help 2>&1 | head -10; echo APPRUN_DONE
[03:36:13]   -> rc=0
libEGL warning: DRI3 error: Could not get DRI3 device
libEGL warning: Ensure your X server supports DRI3 to get accelerated rendering
APPRUN_DONE
[03:36:13] $ git clone --depth 1 https://github.com/jaisurya-dev-art/rigby2d.git /kaggle/working/rigby2d-src 2>&1 | tail -3
[03:36:18]   -> rc=0
Cloning into '/kaggle/working/rigby2d-src'...
[03:36:18] $ ls /kaggle/working/rigby2d-src/bin/ /kaggle/working/rigby2d-src/branding/nila/ 2>&1
[03:36:18]   -> rc=0
/kaggle/working/rigby2d-src/bin/:
rigby.js

/kaggle/working/rigby2d-src/branding/nila/:
export
nila.rigby
thumbnail.png
[03:36:18] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js --help 2>&1 | head -5
[03:36:18]   -> rc=0
Rigby2D command-line tool 0.6.0

Usage: rigby <command> [arguments] [--json]

Commands:
[03:36:18] $ cd /kaggle/working/rigby2d-src && npm install --no-audit --no-fund 2>&1 | tail -3
[03:36:35]   -> rc=0
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
[03:36:35] $ cd /kaggle/working/rigby2d-src && node -e "console.log('playwright pin:', (require('./package.json').devDependencies||{}).playwright || 'none')" 2>&1 | tail -2
[03:36:35]   -> rc=0
playwright pin: ^1.64.1
[03:36:35] $ cd /kaggle/working/rigby2d-src && npx playwright install chromium 2>&1 | tail -3
[03:37:06]   -> rc=0
|■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■        |  90% of 120 MiB
|■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■| 100% of 120 MiB
Chrome Headless Shell 156.0.8078.4 (playwright chromium-headless-shell v1248) downloaded to /root/.cache/ms-playwright/chromium_headless_shell-1248
[03:37:06] $ cd /kaggle/working/rigby2d-src && npx playwright --version 2>&1 | tail -1; ls /root/.cache/ms-playwright/ 2>&1 | head
[03:37:07]   -> rc=0
Version 1.64.1
chromium-1248
chromium_headless_shell-1248
ffmpeg-1013
[03:37:07] $ cd /kaggle/working/rigby2d-src && (npx playwright install-deps chromium 2>&1 | tail -3 || true)
[03:37:18]   -> rc=0
Setting up xfonts-scalable (1:1.0.3-1.3) ...
Setting up fonts-unifont (1:15.1.01-1build1) ...
Processing triggers for fontconfig (2.15.0-1.1ubuntu2) ...
[03:37:18] NILA demo project: /kaggle/working/rigby2d-src/branding/nila/nila.rigby (2355401 B)
[03:37:18] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js inspect /kaggle/working/rigby2d-src/branding/nila/nila.rigby --json > /tmp/nila-inspect.json 2>/tmp/nila-inspect.err; echo INSPECT_RC=$?; wc -c /tmp/nila-inspect.json
[03:37:18]   -> rc=0
INSPECT_RC=0
2999 /tmp/nila-inspect.json
[03:37:18] NILA animations: ['idle', 'wave', 'promo']
[03:37:18] $ ldconfig -p 2>/dev/null | grep -i -E 'libEGL|libGLES|libnvidia' | head -15; echo ---; ls /usr/lib/x86_64-linux-gnu/ 2>/dev/null | grep -i -E 'nvidia|EGL' | head -10; echo ---; ls /usr/local/nvidia 2>/dev/null | head
[03:37:18]   -> rc=0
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
[03:37:18] $ apt-cache policy libnvidia-gl-580 2>&1 | head -8; apt-get install -y -qq libnvidia-gl-580 2>&1 | tail -3; echo ---; ldconfig -p 2>/dev/null | grep -i 'libEGL_nvidia' | head -5; ls /usr/share/vulkan/icd.d/ 2>/dev/null; ls /usr/share/glvnd/egl_vendor.d/ 2>/dev/null
[03:38:40]   -> rc=0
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
[03:38:40] $ cd /kaggle/working/rigby2d-src && git checkout -- src/cli/render.js && sed -i "s/--use-angle=d3d11/--use-angle=gl-egl/" src/cli/render.js && grep -n 'GPU_ARGS =' src/cli/render.js
[03:38:40]   -> rc=0
26:export const GPU_ARGS = ['--use-angle=gl-egl', '--enable-gpu', '--ignore-gpu-blocklist', '--force_high_performance_gpu'];
[03:38:40] $ rm -f /kaggle/working/out/rigby-nila-frames/*.png
[03:38:40]   -> rc=0 (no output)
[03:38:40] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js render /kaggle/working/rigby2d-src/branding/nila/nila.rigby --animation idle --out /kaggle/working/out/rigby-nila-frames --format png --engine chromium --width 1280 --height 720 --fps 24 2>&1 | tail -20
[03:38:46]   -> rc=0
GPU: ANGLE (NVIDIA Corporation, Tesla T4/PCIe/SSE2, OpenGL ES 3.2)
Rendering idle: 73 frame(s) at 1280×720, 24 fps → png
  frame 1/73
  frame 25/73
  frame 64/73
  frame 73/73
Rendered with Chromium on ANGLE (NVIDIA Corporation, Tesla T4/PCIe/SSE2, OpenGL ES 3.2)
idle: 73 frame(s), 73 file(s) → /kaggle/working/out/rigby-nila-frames/NILA_idle_0000.png
[03:38:46] angle gl-egl: frames=73
[03:38:46] GPU RENDER OK with angle gl-egl
[03:38:46] assembling 73 frames from /kaggle/working/out/rigby-nila-frames -> /kaggle/working/out/rigby2d-nila-gpu.mp4
[03:38:46]   frame NILA_idle_0000.png 125353 B
[03:38:46]   frame NILA_idle_0001.png 126890 B
[03:38:46]   frame NILA_idle_0072.png 125459 B
[03:38:46] mid-frame mean brightness (0-255): 12.6
[03:38:46] ffmpeg image pattern: NILA_idle_%04d.png
[03:38:46] $ ffmpeg -y -v error -framerate 24 -i /kaggle/working/out/rigby-nila-frames/NILA_idle_%04d.png -c:v libx264 -pix_fmt yuv420p /kaggle/working/out/rigby2d-nila-gpu.mp4
[03:38:47]   -> rc=0 (no output)
[03:38:47] PRODUCT: /kaggle/working/out/rigby2d-nila-gpu.mp4 150920 B sha256=2b1c1acd0eebaf682d561a4ebcda43ddcff43517bfd804e1ea652d6eeebfacbb
[03:38:47] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=noprint_wrappers=1 /kaggle/working/out/rigby2d-nila-gpu.mp4
[03:38:47]   -> rc=0
codec_name=h264
width=1280
height=720
duration=3.041667
size=150920
[03:38:47] $ nvidia-smi --query-gpu=name,utilization.gpu,memory.used --format=csv
[03:38:47]   -> rc=0
name, utilization.gpu [%], memory.used [MiB]
Tesla T4, 0 %, 0 MiB
Tesla T4, 0 %, 0 MiB
[03:38:47] TEST 1 Rigby2D GPU: PASS (angle=gl-egl); CPU-fallback product: NO
[03:38:47] === TEST 2: Kdenlive 26.08.3 OpenGL effects on GPU ===
[03:38:47] $ chmod +x /kaggle/working/dl/kdenlive-26.08.3-x86_64.AppImage
[03:38:47]   -> rc=0 (no output)
[03:38:47] $ cd /kaggle/working/kdenlive-app && /kaggle/working/dl/kdenlive-26.08.3-x86_64.AppImage --appimage-extract 2>&1 | tail -3; ls squashfs-root/usr/bin/ | head -30
[03:38:49]   -> rc=0
ffmpeg
ffplay
ffprobe
kdenlive
kdenlive_render
melt
melt-7
qt.conf
update-mime-database
[03:38:49] $ ls -la /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt 2>&1; /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -version 2>&1 | head -5
[03:38:49]   -> rc=0
lrwxrwxrwx 1 root root 6 Nov 21 03:38 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -> melt-7
melt 7.43.0
Copyright (C) 2002-2026 Meltytech, LLC
<https://www.mltframework.org/>
This is free software; see the source for copying conditions.  There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
[03:38:49] $ /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -query filters 2>&1 | grep -i movit
[03:38:50]   -> rc=0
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
[03:38:50] $ QT_QPA_PLATFORM=offscreen timeout 45 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/kdenlive --version 2>&1 | head -5; echo RC=$?
[03:38:50]   -> rc=0
kdenlive 26.08.3
RC=0
[03:38:50] $ QT_QPA_PLATFORM=offscreen /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -version 2>&1 | head -3
[03:38:50]   -> rc=0
melt 7.43.0
Copyright (C) 2002-2026 Meltytech, LLC
<https://www.mltframework.org/>
[03:38:50] $ find /kaggle/working/kdenlive-app/squashfs-root -iname '*movit*' 2>/dev/null | head -20
[03:38:50]   -> rc=0
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_rect.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_diffusion.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_saturation.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_lift_gamma_gain.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_unsharp_mask.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_mirror.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_white_balance.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_blur.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_opacity.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_deconvolution_sharpen.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_glow.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_vignette.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_flip.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit/filter_movit_convert.yml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit/filter_movit_crop.yml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit/filter_movit_resize.yml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit/filter_movit_vignette.yml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit/filter_movit_mirror.yml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit/filter_movit_overlay_mode.yml
[03:38:50] $ cd /tmp && curl -L --retry 2 -o movit-orig.tar.gz http://deb.debian.org/debian/pool/main/m/movit/movit_1.7.1.orig.tar.gz 2>&1 | tail -2; ls -lh movit-orig.tar.gz
[03:38:50]   -> rc=0
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100  592k  100  592k    0     0  44.6M      0 --:--:-- --:--:-- --:--:-- 48.2M
-rw-r--r-- 1 root root 593K Nov 21 03:38 movit-orig.tar.gz
[03:38:50] $ cd /tmp && rm -rf movitsrc && mkdir movitsrc && tar -xzf movit-orig.tar.gz -C movitsrc --strip-components=1 2>&1 | tail -2; find movitsrc \( -name '*.frag' -o -name '*.vert' -o -name '*.comp' \) | wc -l; find movitsrc -name '*.frag' | head -5
[03:38:50]   -> rc=0
53
movitsrc/ycbcr_conversion_effect.frag
movitsrc/blur_effect.frag
movitsrc/lift_gamma_gain_effect.frag
movitsrc/footer.frag
movitsrc/gamma_expansion_effect.frag
[03:38:50] $ mkdir -p /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit && find /tmp/movitsrc \( -name '*.frag' -o -name '*.vert' -o -name '*.comp' \) -exec cp {} /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ \; ; ls /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ | wc -l; ls /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ | head -8
[03:38:50]   -> rc=0
53
add.frag
alpha_division_effect.frag
alpha_multiplication_effect.frag
blue.frag
blur_effect.frag
colorspace_conversion_effect.frag
complex_modulate_effect.frag
deconvolution_sharpen_effect.frag
[03:38:50] hook env: MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ 
[03:38:50] melt env variant: (plain)
[03:38:50] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt cut111-ozzie-poster-sfx.mp4 -filter movit.glow -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[03:39:03]   -> rc=0
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
Current Frame:        479, percentage:         99
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl

imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
imageconvert: no conversion from yuv420p to glsl
[03:39:03] OpenGL filter engaged: movit.glow with env plain
[03:39:03] PRODUCT: /kaggle/working/out/kdenlive-opengl-cut111.mp4 874671 B sha256=8f9919a2170257f9b89073801b0d2ffc97510d095873e49b252a8f2fe16a1aed
[03:39:03] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=noprint_wrappers=1 /kaggle/working/out/kdenlive-opengl-cut111.mp4
[03:39:04]   -> rc=0
codec_name=h264
width=1920
height=1080
codec_name=aac
duration=20.010000
size=874671
[03:39:04] $ ffmpeg -y -v error -ss 1 -i /kaggle/working/dl/cut111-ozzie-poster-sfx.mp4 -frames:v 1 /kaggle/working/out/src.png
[03:39:04]   -> rc=0 (no output)
[03:39:04] $ ffmpeg -y -v error -ss 1 -i /kaggle/working/out/kdenlive-opengl-cut111.mp4 -frames:v 1 /kaggle/working/out/gl.png
[03:39:04]   -> rc=0 (no output)
[03:39:05] frame mean brightness: source 40.1 vs OpenGL-effect 52.5 (delta 12.4)
[03:39:05] $ nvidia-smi --query-gpu=name,utilization.gpu,memory.used --format=csv
[03:39:05]   -> rc=0
name, utilization.gpu [%], memory.used [MiB]
Tesla T4, 0 %, 0 MiB
Tesla T4, 0 %, 0 MiB
[03:39:05] TEST 2 Kdenlive OpenGL: PASS
[03:39:05] $ rm -rf /kaggle/working/rigby-app /kaggle/working/kdenlive-app /kaggle/working/rigby2d-src /kaggle/working/dl /tmp/movitpkg /tmp/movitsrc /tmp/movit-orig.tar.gz; du -sh /kaggle/working 2>&1 | tail -2
[03:39:05]   -> rc=0
11M	/kaggle/working
[03:39:05] === SUMMARY ===
[03:39:05] Rigby2D 0.5.1 GPU render: PASS (angle=gl-egl)
[03:39:05] Rigby2D CPU-fallback product: NO
[03:39:05] Kdenlive 26.08.3 OpenGL render: PASS
[03:39:05] OUT: kdenlive-opengl-cut111.mp4 874671 B
[03:39:05] OUT: rigby2d-nila-gpu.mp4 150920 B
[03:39:05] === LANE C DONE ===
