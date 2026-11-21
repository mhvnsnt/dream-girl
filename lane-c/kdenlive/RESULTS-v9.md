[05:26:25] === LANE C GPU SMOKE TESTS v9 START ===
[05:26:25] $ nvidia-smi
[05:26:26]   -> rc=0
Sat Nov 21 05:26:25 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 580.178.04             Driver Version: 580.178.04     CUDA Version: 13.0     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  Tesla T4                       Off |   00000000:00:04.0 Off |                    0 |
| N/A   50C    P8             11W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+
|   1  Tesla T4                       Off |   00000000:00:05.0 Off |                    0 |
| N/A   53C    P8             12W /   70W |       0MiB /  15360MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
[05:26:26] $ uname -a; cat /etc/os-release | head -3; whoami; echo $HOME
[05:26:26]   -> rc=0
Linux 2a482fecf56f 6.18.55+ #1 SMP Thu Oct 22 16:37:21 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux
PRETTY_NAME="Ubuntu 24.04.4 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
root
/root
[05:26:26] $ which python3 node npm ffmpeg melt xvfb-run git curl; python3 --version
[05:26:26]   -> rc=0
/usr/bin/python3
/tools/node/bin/node
/tools/node/bin/npm
/usr/bin/ffmpeg
/usr/bin/xvfb-run
/usr/bin/git
/usr/bin/curl
Python 3.13.16
[05:26:26] $ ls -R /kaggle/input 2>&1 | head -30
[05:26:26]   -> rc=0
/kaggle/input:
smoke-test-inputs-20261120

/kaggle/input/smoke-test-inputs-20261120:
cut111-ozzie-poster-sfx.mp4
cut112-phone-screen-sfx.mp4
kdenlive-26.08.3-x86_64.AppImage
Rigby2D_0.5.1_amd64.AppImage
[05:26:26] $ apt-get update -qq && apt-get install -y -qq xvfb ffmpeg git curl xz-utils libgl1 libegl1 libglib2.0-0 libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 libcairo2 libatspi2.0-0 libxcb-cursor0 2>&1 | tail -5
[05:26:43]   -> rc=0
/sbin/ldconfig.real: /usr/local/lib/libhwloc.so.15 is not a symbolic link

Processing triggers for man-db (2.12.0-4build2) ...
Processing triggers for libglib2.0-0t64:amd64 (2.80.0-6ubuntu3.10) ...
Setting up at-spi2-core (2.52.0-1build1) ...
W: Skipping acquire of configured file 'main/source/Sources' as repository 'https://r2u.stat.illinois.edu/ubuntu noble InRelease' does not seem to provide it (sources.list entry misspelt?)
[05:26:43] $ node --version; npm --version
[05:26:44]   -> rc=0
v22.23.4
10.8.2
[05:26:45] staged Rigby2D_0.5.1_amd64.AppImage: 96979448 B (from /kaggle/input/smoke-test-inputs-20261120/Rigby2D_0.5.1_amd64.AppImage)
[05:26:45] sha256 Rigby2D_0.5.1_amd64.AppImage: 27afa7de71a43e2fe45f27e605176a62b9a559db4b7f5f00f3a105870bdbd6ee
[05:26:45] sha256 OK
[05:26:46] staged kdenlive-26.08.3-x86_64.AppImage: 214346232 B (from /kaggle/input/smoke-test-inputs-20261120/kdenlive-26.08.3-x86_64.AppImage)
[05:26:46] sha256 kdenlive-26.08.3-x86_64.AppImage: 2c8322edfc86605e4c98a78a019310d9b4fc46bb8e94e6fe313dc7dd987e7671
[05:26:46] sha256 OK
[05:26:47] staged cut111-ozzie-poster-sfx.mp4: 17851513 B (from /kaggle/input/smoke-test-inputs-20261120/cut111-ozzie-poster-sfx.mp4)
[05:26:47] staged cut112-phone-screen-sfx.mp4: 12534932 B (from /kaggle/input/smoke-test-inputs-20261120/cut112-phone-screen-sfx.mp4)
[05:26:47] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 /kaggle/working/dl/cut111-ozzie-poster-sfx.mp4
[05:26:47]   -> rc=0
codec_name=h264
width=1920
height=1080
r_frame_rate=24/1
codec_name=aac
r_frame_rate=0/0
duration=20.000000
size=17851513
[05:26:47] === TEST 1: Rigby2D 0.5.1 on GPU ===
[05:26:47] $ chmod +x /kaggle/working/dl/Rigby2D_0.5.1_amd64.AppImage
[05:26:47]   -> rc=0 (no output)
[05:26:47] $ cd /kaggle/working/rigby-app && /kaggle/working/dl/Rigby2D_0.5.1_amd64.AppImage --appimage-extract 2>&1 | tail -3; ls squashfs-root/ | head
[05:26:48]   -> rc=0
AppRun
apprun-hooks
AppRun.wrapped
Rigby2D.desktop
rigby2d.png
Rigby2D.png
usr
[05:26:48] $ ls /kaggle/working/rigby-app/squashfs-root; ls /kaggle/working/rigby-app/squashfs-root/usr/bin 2>/dev/null | head -20; find /kaggle/working/rigby-app/squashfs-root -maxdepth 3 -name '*.rigby' 2>/dev/null | head
[05:26:48]   -> rc=0
AppRun
apprun-hooks
AppRun.wrapped
Rigby2D.desktop
rigby2d.png
Rigby2D.png
usr
rigby2d
[05:26:48] $ timeout 25 xvfb-run -a /kaggle/working/rigby-app/squashfs-root/AppRun --help 2>&1 | head -10; echo APPRUN_DONE
[05:27:13]   -> rc=0
libEGL warning: DRI3 error: Could not get DRI3 device
libEGL warning: Ensure your X server supports DRI3 to get accelerated rendering
APPRUN_DONE
[05:27:13] $ git clone --depth 1 https://github.com/jaisurya-dev-art/rigby2d.git /kaggle/working/rigby2d-src 2>&1 | tail -3
[05:27:16]   -> rc=0
Cloning into '/kaggle/working/rigby2d-src'...
[05:27:16] $ ls /kaggle/working/rigby2d-src/bin/ /kaggle/working/rigby2d-src/branding/nila/ 2>&1
[05:27:16]   -> rc=0
/kaggle/working/rigby2d-src/bin/:
rigby.js

/kaggle/working/rigby2d-src/branding/nila/:
export
nila.rigby
thumbnail.png
[05:27:16] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js --help 2>&1 | head -5
[05:27:16]   -> rc=0
Rigby2D command-line tool 0.6.0

Usage: rigby <command> [arguments] [--json]

Commands:
[05:27:16] $ cd /kaggle/working/rigby2d-src && npm install --no-audit --no-fund 2>&1 | tail -3
[05:27:32]   -> rc=0
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
[05:27:32] $ cd /kaggle/working/rigby2d-src && node -e "console.log('playwright pin:', (require('./package.json').devDependencies||{}).playwright || 'none')" 2>&1 | tail -2
[05:27:32]   -> rc=0
playwright pin: ^1.64.1
[05:27:32] $ cd /kaggle/working/rigby2d-src && npx playwright install chromium 2>&1 | tail -3
[05:27:45]   -> rc=0
|■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■        |  90% of 120 MiB
|■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■| 100% of 120 MiB
Chrome Headless Shell 156.0.8078.4 (playwright chromium-headless-shell v1248) downloaded to /root/.cache/ms-playwright/chromium_headless_shell-1248
[05:27:45] $ cd /kaggle/working/rigby2d-src && npx playwright --version 2>&1 | tail -1; ls /root/.cache/ms-playwright/ 2>&1 | head
[05:27:46]   -> rc=0
Version 1.64.1
chromium-1248
chromium_headless_shell-1248
ffmpeg-1013
[05:27:46] $ cd /kaggle/working/rigby2d-src && (npx playwright install-deps chromium 2>&1 | tail -3 || true)
[05:27:59]   -> rc=0
Setting up xfonts-scalable (1:1.0.3-1.3) ...
Setting up fonts-unifont (1:15.1.01-1build1) ...
Processing triggers for fontconfig (2.15.0-1.1ubuntu2) ...
[05:27:59] NILA demo project: /kaggle/working/rigby2d-src/branding/nila/nila.rigby (2355401 B)
[05:27:59] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js inspect /kaggle/working/rigby2d-src/branding/nila/nila.rigby --json > /tmp/nila-inspect.json 2>/tmp/nila-inspect.err; echo INSPECT_RC=$?; wc -c /tmp/nila-inspect.json
[05:27:59]   -> rc=0
INSPECT_RC=0
2999 /tmp/nila-inspect.json
[05:27:59] NILA animations: ['idle', 'wave', 'promo']
[05:27:59] $ ldconfig -p 2>/dev/null | grep -i -E 'libEGL|libGLES|libnvidia' | head -15; echo ---; ls /usr/lib/x86_64-linux-gnu/ 2>/dev/null | grep -i -E 'nvidia|EGL' | head -10; echo ---; ls /usr/local/nvidia 2>/dev/null | head
[05:27:59]   -> rc=0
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
[05:27:59] $ apt-cache policy libnvidia-gl-580 2>&1 | head -8; apt-get install -y -qq libnvidia-gl-580 2>&1 | tail -3; echo ---; ldconfig -p 2>/dev/null | grep -i 'libEGL_nvidia' | head -5; ls /usr/share/vulkan/icd.d/ 2>/dev/null; ls /usr/share/glvnd/egl_vendor.d/ 2>/dev/null
[05:28:23]   -> rc=0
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
[05:28:23] $ cd /kaggle/working/rigby2d-src && git checkout -- src/cli/render.js && sed -i "s/--use-angle=d3d11/--use-angle=gl-egl/" src/cli/render.js && grep -n 'GPU_ARGS =' src/cli/render.js
[05:28:23]   -> rc=0
26:export const GPU_ARGS = ['--use-angle=gl-egl', '--enable-gpu', '--ignore-gpu-blocklist', '--force_high_performance_gpu'];
[05:28:23] $ rm -f /kaggle/working/out/rigby-nila-frames/*.png
[05:28:23]   -> rc=0 (no output)
[05:28:23] $ cd /kaggle/working/rigby2d-src && node bin/rigby.js render /kaggle/working/rigby2d-src/branding/nila/nila.rigby --animation idle --out /kaggle/working/out/rigby-nila-frames --format png --engine chromium --width 1280 --height 720 --fps 24 2>&1 | tail -20
[05:28:29]   -> rc=0
GPU: ANGLE (NVIDIA Corporation, Tesla T4/PCIe/SSE2, OpenGL ES 3.2)
Rendering idle: 73 frame(s) at 1280×720, 24 fps → png
  frame 1/73
  frame 27/73
  frame 62/73
  frame 73/73
Rendered with Chromium on ANGLE (NVIDIA Corporation, Tesla T4/PCIe/SSE2, OpenGL ES 3.2)
idle: 73 frame(s), 73 file(s) → /kaggle/working/out/rigby-nila-frames/NILA_idle_0000.png
[05:28:29] angle gl-egl: frames=73
[05:28:29] GPU RENDER OK with angle gl-egl
[05:28:29] assembling 73 frames from /kaggle/working/out/rigby-nila-frames -> /kaggle/working/out/rigby2d-nila-gpu.mp4
[05:28:29]   frame NILA_idle_0000.png 125353 B
[05:28:29]   frame NILA_idle_0001.png 126890 B
[05:28:29]   frame NILA_idle_0072.png 125459 B
[05:28:29] mid-frame mean brightness (0-255): 12.6
[05:28:29] ffmpeg image pattern: NILA_idle_%04d.png
[05:28:29] $ ffmpeg -y -v error -framerate 24 -i /kaggle/working/out/rigby-nila-frames/NILA_idle_%04d.png -c:v libx264 -pix_fmt yuv420p /kaggle/working/out/rigby2d-nila-gpu.mp4
[05:28:30]   -> rc=0 (no output)
[05:28:30] PRODUCT: /kaggle/working/out/rigby2d-nila-gpu.mp4 151206 B sha256=eff2bdce81f49d4fcb8b3ded7746e78c6f6a9c8e84f17c7a8438f2ec3a865e0f
[05:28:30] $ ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of default=noprint_wrappers=1 /kaggle/working/out/rigby2d-nila-gpu.mp4
[05:28:30]   -> rc=0
codec_name=h264
width=1280
height=720
duration=3.041667
size=151206
[05:28:30] $ nvidia-smi --query-gpu=name,utilization.gpu,memory.used --format=csv
[05:28:30]   -> rc=0
name, utilization.gpu [%], memory.used [MiB]
Tesla T4, 0 %, 0 MiB
Tesla T4, 0 %, 0 MiB
[05:28:30] TEST 1 Rigby2D GPU: PASS (angle=gl-egl); CPU-fallback product: NO
[05:28:30] === TEST 2: Kdenlive 26.08.3 OpenGL effects on GPU ===
[05:28:30] $ chmod +x /kaggle/working/dl/kdenlive-26.08.3-x86_64.AppImage
[05:28:30]   -> rc=0 (no output)
[05:28:30] $ cd /kaggle/working/kdenlive-app && /kaggle/working/dl/kdenlive-26.08.3-x86_64.AppImage --appimage-extract 2>&1 | tail -3; ls squashfs-root/usr/bin/ | head -30
[05:28:32]   -> rc=0
ffmpeg
ffplay
ffprobe
kdenlive
kdenlive_render
melt
melt-7
qt.conf
update-mime-database
[05:28:32] $ ls -la /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt 2>&1; /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -version 2>&1 | head -5
[05:28:32]   -> rc=0
lrwxrwxrwx 1 root root 6 Nov 21 05:28 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -> melt-7
melt 7.43.0
Copyright (C) 2002-2026 Meltytech, LLC
<https://www.mltframework.org/>
This is free software; see the source for copying conditions.  There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
[05:28:32] $ /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -query filters 2>&1 | grep -i movit
[05:28:33]   -> rc=0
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
[05:28:33] $ QT_QPA_PLATFORM=offscreen timeout 45 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/kdenlive --version 2>&1 | head -5; echo RC=$?
[05:28:33]   -> rc=0
kdenlive 26.08.3
RC=0
[05:28:33] $ QT_QPA_PLATFORM=offscreen /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -version 2>&1 | head -3
[05:28:33]   -> rc=0
melt 7.43.0
Copyright (C) 2002-2026 Meltytech, LLC
<https://www.mltframework.org/>
[05:28:33] $ find /kaggle/working/kdenlive-app/squashfs-root -iname '*movit*' 2>/dev/null | head -20
[05:28:33]   -> rc=0
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/libmovit.so
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7/libmltmovit.so
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/libmovit.so.8.0.3
/kaggle/working/kdenlive-app/squashfs-root/usr/lib/libmovit.so.8
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_vignette.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_diffusion.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_white_balance.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_rect.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_opacity.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_mirror.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_lift_gamma_gain.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_unsharp_mask.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_flip.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_deconvolution_sharpen.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_blur.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_saturation.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/kdenlive/effects/movit_glow.xml
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/filter/movit.opacity
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/filter/movit.blur
/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/movit
[05:28:33] $ cd /tmp && curl -L --retry 2 -o movit-orig.tar.gz http://deb.debian.org/debian/pool/main/m/movit/movit_1.7.1.orig.tar.gz 2>&1 | tail -2; ls -lh movit-orig.tar.gz
[05:28:33]   -> rc=0
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100  592k  100  592k    0     0  43.9M      0 --:--:-- --:--:-- --:--:-- 44.5M
-rw-r--r-- 1 root root 593K Nov 21 05:28 movit-orig.tar.gz
[05:28:33] $ cd /tmp && rm -rf movitsrc && mkdir movitsrc && tar -xzf movit-orig.tar.gz -C movitsrc --strip-components=1 2>&1 | tail -2; find movitsrc \( -name '*.frag' -o -name '*.vert' -o -name '*.comp' \) | wc -l; find movitsrc -name '*.frag' | head -5
[05:28:33]   -> rc=0
53
movitsrc/ycbcr_conversion_effect.frag
movitsrc/blur_effect.frag
movitsrc/lift_gamma_gain_effect.frag
movitsrc/footer.frag
movitsrc/gamma_expansion_effect.frag
[05:28:33] $ mkdir -p /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit && find /tmp/movitsrc \( -name '*.frag' -o -name '*.vert' -o -name '*.comp' \) -exec cp {} /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ \; ; ls /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ | wc -l; ls /kaggle/working/kdenlive-app/squashfs-root/usr/share/movit/ | head -8
[05:28:33]   -> rc=0
53
add.frag
alpha_division_effect.frag
alpha_multiplication_effect.frag
blue.frag
blur_effect.frag
colorspace_conversion_effect.frag
complex_modulate_effect.frag
deconvolution_sharpen_effect.frag
[05:28:33] hook env: MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ 
[05:28:33] $ cat /kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/rgb24a
[05:28:33]   -> rc=0
width=1920
height=1080
display_aspect_num=16
display_aspect_den=9
frame_rate_num=24
frame_rate_den=1
progressive=1
sample_aspect_num=1
sample_aspect_den=1
colorspace=709
mlt_image_format=rgb24a
[05:28:33] melt variant: profile-rgb24a [plain]
[05:28:33] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -profile rgb24a cut111-ozzie-poster-sfx.mp4  -filter movit.glow -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:33]   -> rc=0
timeout: the monitored command dumped core
Segmentation fault
[05:28:33] filter movit.glow profile-rgb24a did not produce output (rc=0)
[05:28:33] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -profile rgb24a cut111-ozzie-poster-sfx.mp4  -filter movit.blur -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:33]   -> rc=0
timeout: the monitored command dumped core
Segmentation fault
[05:28:33] filter movit.blur profile-rgb24a did not produce output (rc=0)
[05:28:33] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -profile rgb24a cut111-ozzie-poster-sfx.mp4  -filter movit.saturation -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:34]   -> rc=0
timeout: the monitored command dumped core
Segmentation fault
[05:28:34] filter movit.saturation profile-rgb24a did not produce output (rc=0)
[05:28:34] melt variant: profile-rgb24a [hook-env]
[05:28:34] $ cd /kaggle/working/dl && MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -profile rgb24a cut111-ozzie-poster-sfx.mp4  -filter movit.glow -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:34]   -> rc=0
timeout: the monitored command dumped core
Segmentation fault
[05:28:34] filter movit.glow profile-rgb24a did not produce output (rc=0)
[05:28:34] $ cd /kaggle/working/dl && MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -profile rgb24a cut111-ozzie-poster-sfx.mp4  -filter movit.blur -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:34]   -> rc=0
timeout: the monitored command dumped core
Segmentation fault
[05:28:34] filter movit.blur profile-rgb24a did not produce output (rc=0)
[05:28:34] $ cd /kaggle/working/dl && MLT_DATA=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7 MLT_REPOSITORY=/kaggle/working/kdenlive-app/squashfs-root/usr/lib/mlt-7 MLT_ROOT_DIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_APPDIR=/kaggle/working/kdenlive-app/squashfs-root/usr MLT_PROFILES_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/profiles/ MLT_PRESETS_PATH=/kaggle/working/kdenlive-app/squashfs-root/usr/share/mlt-7/presets/ QT_QPA_PLATFORM=offscreen timeout 570 /kaggle/working/kdenlive-app/squashfs-root/usr/bin/melt -profile rgb24a cut111-ozzie-poster-sfx.mp4  -filter movit.saturation -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:34]   -> rc=0
timeout: the monitored command dumped core
Segmentation fault
[05:28:34] filter movit.saturation profile-rgb24a did not produce output (rc=0)
[05:28:34] $ apt-get install -y -qq melt 2>&1 | tail -3; which melt; QT_QPA_PLATFORM=offscreen melt -version 2>&1 | head -3
[05:28:56]   -> rc=0

/sbin/ldconfig.real: /usr/local/lib/libhwloc.so.15 is not a symbolic link

/usr/bin/melt
melt 7.22.0
Copyright (C) 2002-2022 Meltytech, LLC
<https://www.mltframework.org/>
[05:28:56] $ QT_QPA_PLATFORM=offscreen melt -query filters 2>&1 | grep -i movit
[05:28:56]   -> rc=0
  - movit.blur
  - movit.crop
  - movit.diffusion
  - movit.flip
  - movit.glow
  - movit.lift_gamma_gain
  - movit.mirror
  - movit.opacity
  - movit.rect
  - movit.saturation
  - movit.sharpen
  - movit.vignette
  - movit.white_balance
[05:28:56] melt variant: sys-melt [plain]
[05:28:56] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /usr/bin/melt  cut111-ozzie-poster-sfx.mp4  -filter movit.glow -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111-sysmelt.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:57]   -> rc=0
ALSA lib confmisc.c:855:(parse_card) cannot find card '0'
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_card_inum returned error: No such file or directory
ALSA lib confmisc.c:422:(snd_func_concat) error evaluating strings
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_concat returned error: No such file or directory
ALSA lib confmisc.c:1342:(snd_func_refer) error evaluating name
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_refer returned error: No such file or directory
ALSA lib conf.c:5731:(snd_config_expand) Evaluate error: No such file or directory
ALSA lib pcm.c:2721:(snd_pcm_open_noupdate) Unknown PCM default
[filter avcolor_space] Invalid format glsl
[filter avcolor_space] Invalid format glsl
Current Frame:          4, percentage:          0
ALSA lib confmisc.c:165:(snd_config_get_card) Cannot get card index for 0
couldn't open play stream: No such file or directory
[consumer sdl2] SDL failed to open audio
[filter avcolor_space] Invalid format glsl
timeout: the monitored command dumped core
Segmentation fault
[05:28:57] filter movit.glow sys-melt did not produce output (rc=0)
[05:28:57] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /usr/bin/melt  cut111-ozzie-poster-sfx.mp4  -filter movit.blur -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111-sysmelt.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:57]   -> rc=0
ALSA lib confmisc.c:855:(parse_card) cannot find card '0'
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_card_inum returned error: No such file or directory
ALSA lib confmisc.c:422:(snd_func_concat) error evaluating strings
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_concat returned error: No such file or directory
ALSA lib confmisc.c:1342:(snd_func_refer) error evaluating name
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_refer returned error: No such file or directory
ALSA lib conf.c:5731:(snd_config_expand) Evaluate error: No such file or directory
ALSA lib pcm.c:2721:(snd_pcm_open_noupdate) Unknown PCM default
[filter avcolor_space] Invalid format glsl
[filter avcolor_space] Invalid format glsl
Current Frame:          4, percentage:          0
ALSA lib confmisc.c:165:(snd_config_get_card) Cannot get card index for 0
couldn't open play stream: No such file or directory
[consumer sdl2] SDL failed to open audio
[filter avcolor_space] Invalid format glsl
timeout: the monitored command dumped core
Segmentation fault
[05:28:57] filter movit.blur sys-melt did not produce output (rc=0)
[05:28:57] $ cd /kaggle/working/dl && QT_QPA_PLATFORM=offscreen timeout 570 /usr/bin/melt  cut111-ozzie-poster-sfx.mp4  -filter movit.saturation -consumer avformat:/kaggle/working/out/kdenlive-opengl-cut111-sysmelt.mp4 vcodec=libx264 preset=medium crf=20 acodec=aac progress=1 2>&1 | tail -15
[05:28:58]   -> rc=0
ALSA lib confmisc.c:855:(parse_card) cannot find card '0'
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_card_inum returned error: No such file or directory
ALSA lib confmisc.c:422:(snd_func_concat) error evaluating strings
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_concat returned error: No such file or directory
ALSA lib confmisc.c:1342:(snd_func_refer) error evaluating name
ALSA lib conf.c:5208:(_snd_config_evaluate) function snd_func_refer returned error: No such file or directory
ALSA lib conf.c:5731:(snd_config_expand) Evaluate error: No such file or directory
ALSA lib pcm.c:2721:(snd_pcm_open_noupdate) Unknown PCM default
[filter avcolor_space] Invalid format glsl
[filter avcolor_space] Invalid format glsl
Current Frame:          4, percentage:          0
ALSA lib confmisc.c:165:(snd_config_get_card) Cannot get card index for 0
couldn't open play stream: No such file or directory
[consumer sdl2] SDL failed to open audio
[filter avcolor_space] Invalid format glsl
timeout: the monitored command dumped core
Segmentation fault
[05:28:58] filter movit.saturation sys-melt did not produce output (rc=0)
[05:28:58] melt movit variants failed; filters tried: ['movit.glow profile-rgb24a [plain]', 'movit.blur profile-rgb24a [plain]', 'movit.saturation profile-rgb24a [plain]', 'movit.glow profile-rgb24a [hook-env]', 'movit.blur profile-rgb24a [hook-env]', 'movit.saturation profile-rgb24a [hook-env]', 'movit.glow sys-melt [plain]', 'movit.blur sys-melt [plain]', 'movit.saturation sys-melt [plain]']
[05:28:58] $ nvidia-smi --query-gpu=name,utilization.gpu,memory.used --format=csv
[05:28:58]   -> rc=0
name, utilization.gpu [%], memory.used [MiB]
Tesla T4, 0 %, 0 MiB
Tesla T4, 0 %, 0 MiB
[05:28:58] TEST 2 Kdenlive OpenGL: FAIL
[05:28:58] $ rm -rf /kaggle/working/rigby-app /kaggle/working/kdenlive-app /kaggle/working/rigby2d-src /kaggle/working/dl /tmp/movitpkg /tmp/movitsrc /tmp/movit-orig.tar.gz; du -sh /kaggle/working 2>&1 | tail -2
[05:28:59]   -> rc=0
9.4M	/kaggle/working
[05:28:59] === SUMMARY ===
[05:28:59] Rigby2D 0.5.1 GPU render: PASS (angle=gl-egl)
[05:28:59] Rigby2D CPU-fallback product: NO
[05:28:59] Kdenlive 26.08.3 OpenGL render: FAIL
[05:28:59] OUT: rigby2d-nila-gpu.mp4 151206 B
[05:28:59] === LANE C DONE ===
