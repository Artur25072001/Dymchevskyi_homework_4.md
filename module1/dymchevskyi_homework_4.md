<!-- Завдання 1. Менеджери пакетів -->
<!-- Онови список пакетів у вашій системі. -->

artyr@Arhivar:~$ sudo apt update && sudo apt upgrade
[sudo] password for artyr:
Hit:1 http://archive.ubuntu.com/ubuntu noble InRelease
Hit:2 http://archive.ubuntu.com/ubuntu noble-updates InRelease
Hit:3 http://archive.ubuntu.com/ubuntu noble-backports InRelease
Hit:4 http://security.ubuntu.com/ubuntu noble-security InRelease
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
41 packages can be upgraded. Run 'apt list --upgradable' to see them.
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 0Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 1Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 2Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 3Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 4Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 5Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 6Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 7Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)... 8Waiting for cache lock: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 457 (unattended-upgr)  
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
Calculating upgrade... Done
The following packages were automatically installed and are no longer required:
libcmark0.30.2 libdrm-nouveau2 libdrm-radeon1 libgl1-amber-dri libglapi-mesa libllvm19 libwayland-server0
libxcb-dri2-0 tldr-hs
Use 'sudo apt autoremove' to remove them.
Get another security update through Ubuntu Pro with 'esm-apps' enabled:
python3-wheel
Learn more about Ubuntu Pro at https://ubuntu.com/pro
The following packages have been kept back:
libgl1-amber-dri
The following packages will be upgraded:
apparmor binutils binutils-common binutils-x86-64-linux-gnu coreutils iproute2 libapparmor1 libbinutils
libctf-nobfd0 libctf0 libgprofng0 libnetplan1 libnss-systemd libpam-systemd libsframe1 libsystemd-shared libsystemd0
libudev1 linux-libc-dev lshw netplan-generator netplan.io python3-netplan rsyslog snapd systemd systemd-dev
systemd-resolved systemd-sysv systemd-timesyncd ubuntu-pro-client ubuntu-pro-client-l10n udev
33 upgraded, 0 newly installed, 0 to remove and 1 not upgraded.
Need to get 54.6 MB of archives.
After this operation, 1427 kB of additional disk space will be used.
Do you want to continue? [Y/n] y
Get:1 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 coreutils amd64 9.4-3ubuntu6.2 [1412 kB]
Get:2 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libnss-systemd amd64 255.4-1ubuntu8.15 [159 kB]
Get:3 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 systemd-dev all 255.4-1ubuntu8.15 [106 kB]
Get:4 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 systemd-timesyncd amd64 255.4-1ubuntu8.15 [35.3 kB]
Get:5 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 systemd-resolved amd64 255.4-1ubuntu8.15 [296 kB]
Get:6 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libsystemd-shared amd64 255.4-1ubuntu8.15 [2076 kB]
Get:7 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libsystemd0 amd64 255.4-1ubuntu8.15 [435 kB]
Get:8 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 systemd-sysv amd64 255.4-1ubuntu8.15 [11.9 kB]
Get:9 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libpam-systemd amd64 255.4-1ubuntu8.15 [235 kB]
Get:10 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 systemd amd64 255.4-1ubuntu8.15 [3475 kB]
Get:11 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 udev amd64 255.4-1ubuntu8.15 [1875 kB]
Get:12 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libudev1 amd64 255.4-1ubuntu8.15 [177 kB]
Get:13 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libapparmor1 amd64 4.0.1really4.0.1-0ubuntu0.24.04.6 [51.2 kB]
Get:14 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 iproute2 amd64 6.1.0-1ubuntu6.3 [1120 kB]
Get:15 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 netplan-generator amd64 1.1.2-8ubuntu1~24.04.2 [61.2 kB]
Get:16 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 python3-netplan amd64 1.1.2-8ubuntu1~24.04.2 [24.3 kB]
Get:17 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 netplan.io amd64 1.1.2-8ubuntu1~24.04.2 [69.8 kB]
Get:18 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libnetplan1 amd64 1.1.2-8ubuntu1~24.04.2 [133 kB]
Get:19 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 rsyslog amd64 8.2312.0-3ubuntu9.2 [511 kB]
Get:20 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 ubuntu-pro-client-l10n amd64 37.2ubuntu~24.04 [19.8 kB]
Get:21 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 ubuntu-pro-client amd64 37.2ubuntu~24.04 [259 kB]
Get:22 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 apparmor amd64 4.0.1really4.0.1-0ubuntu0.24.04.6 [639 kB]
Get:23 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 lshw amd64 02.19.git.2021.06.19.996aaad9c7-2ubuntu0.24.04.1 [334 kB]
Get:24 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libgprofng0 amd64 2.42-4ubuntu2.10 [849 kB]
Get:25 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libctf0 amd64 2.42-4ubuntu2.10 [94.5 kB]
Get:26 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libctf-nobfd0 amd64 2.42-4ubuntu2.10 [98.0 kB]
Get:27 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 binutils-x86-64-linux-gnu amd64 2.42-4ubuntu2.10 [2463 kB]
Get:28 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libbinutils amd64 2.42-4ubuntu2.10 [577 kB]
Get:29 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 binutils amd64 2.42-4ubuntu2.10 [18.2 kB]
Get:30 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 binutils-common amd64 2.42-4ubuntu2.10 [240 kB]
Get:31 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 libsframe1 amd64 2.42-4ubuntu2.10 [15.7 kB]
Get:32 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 linux-libc-dev amd64 6.8.0-111.111 [1586 kB]
Get:33 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 snapd amd64 2.74.1+ubuntu24.04.4 [35.2 MB]
Fetched 54.6 MB in 15s (3721 kB/s)
Extracting templates from packages: 100%
Preconfiguring packages ...
(Reading database ... 48261 files and directories currently installed.)
Preparing to unpack .../coreutils_9.4-3ubuntu6.2_amd64.deb ...
Unpacking coreutils (9.4-3ubuntu6.2) over (9.4-3ubuntu6.1) ...
Setting up coreutils (9.4-3ubuntu6.2) ...
(Reading database ... 48261 files and directories currently installed.)
Preparing to unpack .../0-libnss-systemd_255.4-1ubuntu8.15_amd64.deb ...
Unpacking libnss-systemd:amd64 (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../1-systemd-dev_255.4-1ubuntu8.15_all.deb ...
Unpacking systemd-dev (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../2-systemd-timesyncd_255.4-1ubuntu8.15_amd64.deb ...
Unpacking systemd-timesyncd (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../3-systemd-resolved_255.4-1ubuntu8.15_amd64.deb ...
Unpacking systemd-resolved (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../4-libsystemd-shared_255.4-1ubuntu8.15_amd64.deb ...
Unpacking libsystemd-shared:amd64 (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../5-libsystemd0_255.4-1ubuntu8.15_amd64.deb ...
Unpacking libsystemd0:amd64 (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Setting up libsystemd0:amd64 (255.4-1ubuntu8.15) ...
(Reading database ... 48261 files and directories currently installed.)
Preparing to unpack .../systemd-sysv_255.4-1ubuntu8.15_amd64.deb ...
Unpacking systemd-sysv (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../libpam-systemd_255.4-1ubuntu8.15_amd64.deb ...
Unpacking libpam-systemd:amd64 (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../systemd_255.4-1ubuntu8.15_amd64.deb ...
Unpacking systemd (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../udev_255.4-1ubuntu8.15_amd64.deb ...
Unpacking udev (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Preparing to unpack .../libudev1_255.4-1ubuntu8.15_amd64.deb ...
Unpacking libudev1:amd64 (255.4-1ubuntu8.15) over (255.4-1ubuntu8.14) ...
Setting up libudev1:amd64 (255.4-1ubuntu8.15) ...
(Reading database ... 48261 files and directories currently installed.)
Preparing to unpack .../00-libapparmor1_4.0.1really4.0.1-0ubuntu0.24.04.6_amd64.deb ...
Unpacking libapparmor1:amd64 (4.0.1really4.0.1-0ubuntu0.24.04.6) over (4.0.1really4.0.1-0ubuntu0.24.04.5) ...
Preparing to unpack .../01-iproute2_6.1.0-1ubuntu6.3_amd64.deb ...
Unpacking iproute2 (6.1.0-1ubuntu6.3) over (6.1.0-1ubuntu6.2) ...
Preparing to unpack .../02-netplan-generator_1.1.2-8ubuntu1~24.04.2_amd64.deb ...
Adding 'diversion of /lib/systemd/system-generators/netplan to /lib/systemd/system-generators/netplan.usr-is-merged by netplan-generator'
Unpacking netplan-generator (1.1.2-8ubuntu1~24.04.2) over (1.1.2-8ubuntu1~24.04.1) ...
Preparing to unpack .../03-python3-netplan_1.1.2-8ubuntu1~24.04.2_amd64.deb ...
Unpacking python3-netplan (1.1.2-8ubuntu1~24.04.2) over (1.1.2-8ubuntu1~24.04.1) ...
Preparing to unpack .../04-netplan.io_1.1.2-8ubuntu1~24.04.2_amd64.deb ...
Unpacking netplan.io (1.1.2-8ubuntu1~24.04.2) over (1.1.2-8ubuntu1~24.04.1) ...
Preparing to unpack .../05-libnetplan1_1.1.2-8ubuntu1~24.04.2_amd64.deb ...
Unpacking libnetplan1:amd64 (1.1.2-8ubuntu1~24.04.2) over (1.1.2-8ubuntu1~24.04.1) ...
Preparing to unpack .../06-rsyslog_8.2312.0-3ubuntu9.2_amd64.deb ...
Unpacking rsyslog (8.2312.0-3ubuntu9.2) over (8.2312.0-3ubuntu9.1) ...
Preparing to unpack .../07-ubuntu-pro-client-l10n_37.2ubuntu~24.04_amd64.deb ...
Unpacking ubuntu-pro-client-l10n (37.2ubuntu~24.04) over (37.1ubuntu0~24.04) ...
Preparing to unpack .../08-ubuntu-pro-client_37.2ubuntu~24.04_amd64.deb ...
Unpacking ubuntu-pro-client (37.2ubuntu~24.04) over (37.1ubuntu0~24.04) ...
Preparing to unpack .../09-apparmor_4.0.1really4.0.1-0ubuntu0.24.04.6_amd64.deb ...
Unpacking apparmor (4.0.1really4.0.1-0ubuntu0.24.04.6) over (4.0.1really4.0.1-0ubuntu0.24.04.5) ...
Preparing to unpack .../10-lshw_02.19.git.2021.06.19.996aaad9c7-2ubuntu0.24.04.1_amd64.deb ...
Unpacking lshw (02.19.git.2021.06.19.996aaad9c7-2ubuntu0.24.04.1) over (02.19.git.2021.06.19.996aaad9c7-2build3) ...
Preparing to unpack .../11-libgprofng0_2.42-4ubuntu2.10_amd64.deb ...
Unpacking libgprofng0:amd64 (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../12-libctf0_2.42-4ubuntu2.10_amd64.deb ...
Unpacking libctf0:amd64 (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../13-libctf-nobfd0_2.42-4ubuntu2.10_amd64.deb ...
Unpacking libctf-nobfd0:amd64 (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../14-binutils-x86-64-linux-gnu_2.42-4ubuntu2.10_amd64.deb ...
Unpacking binutils-x86-64-linux-gnu (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../15-libbinutils_2.42-4ubuntu2.10_amd64.deb ...
Unpacking libbinutils:amd64 (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../16-binutils_2.42-4ubuntu2.10_amd64.deb ...
Unpacking binutils (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../17-binutils-common_2.42-4ubuntu2.10_amd64.deb ...
Unpacking binutils-common:amd64 (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../18-libsframe1_2.42-4ubuntu2.10_amd64.deb ...
Unpacking libsframe1:amd64 (2.42-4ubuntu2.10) over (2.42-4ubuntu2.8) ...
Preparing to unpack .../19-linux-libc-dev_6.8.0-111.111_amd64.deb ...
Unpacking linux-libc-dev:amd64 (6.8.0-111.111) over (6.8.0-110.110) ...
Preparing to unpack .../20-snapd_2.74.1+ubuntu24.04.4_amd64.deb ...
Unpacking snapd (2.74.1+ubuntu24.04.4) over (2.73+ubuntu24.04.2) ...
Setting up libapparmor1:amd64 (4.0.1really4.0.1-0ubuntu0.24.04.6) ...
Setting up iproute2 (6.1.0-1ubuntu6.3) ...
Setting up rsyslog (8.2312.0-3ubuntu9.2) ...
Installing new version of config file /etc/apparmor.d/usr.sbin.rsyslogd ...
info: The user `syslog' is already a member of `adm'.
Setting up binutils-common:amd64 (2.42-4ubuntu2.10) ...
Setting up linux-libc-dev:amd64 (6.8.0-111.111) ...
Setting up libctf-nobfd0:amd64 (2.42-4ubuntu2.10) ...
Setting up systemd-dev (255.4-1ubuntu8.15) ...
Setting up libnetplan1:amd64 (1.1.2-8ubuntu1~24.04.2) ...
Setting up lshw (02.19.git.2021.06.19.996aaad9c7-2ubuntu0.24.04.1) ...
Setting up libsframe1:amd64 (2.42-4ubuntu2.10) ...
Setting up apparmor (4.0.1really4.0.1-0ubuntu0.24.04.6) ...
Removing obsolete conffile /etc/apparmor.d/busybox ...
Removing obsolete conffile /etc/apparmor.d/nautilus ...
Setting up libsystemd-shared:amd64 (255.4-1ubuntu8.15) ...
Setting up python3-netplan (1.1.2-8ubuntu1~24.04.2) ...
Setting up libbinutils:amd64 (2.42-4ubuntu2.10) ...
Setting up ubuntu-pro-client (37.2ubuntu~24.04) ...
Installing new version of config file /etc/apparmor.d/ubuntu_pro_esm_cache ...
Setting up libctf0:amd64 (2.42-4ubuntu2.10) ...
Setting up ubuntu-pro-client-l10n (37.2ubuntu~24.04) ...
Setting up systemd (255.4-1ubuntu8.15) ...
Setting up libgprofng0:amd64 (2.42-4ubuntu2.10) ...
Setting up systemd-timesyncd (255.4-1ubuntu8.15) ...
Setting up udev (255.4-1ubuntu8.15) ...
Setting up netplan-generator (1.1.2-8ubuntu1~24.04.2) ...
Removing 'diversion of /lib/systemd/system-generators/netplan to /lib/systemd/system-generators/netplan.usr-is-merged by netplan-generator'
Setting up systemd-resolved (255.4-1ubuntu8.15) ...
Setting up binutils-x86-64-linux-gnu (2.42-4ubuntu2.10) ...
Setting up snapd (2.74.1+ubuntu24.04.4) ...
snapd.failure.service is a disabled or a static unit not running, not starting it.
snapd.gpio-chardev-setup.target is a disabled or a static unit not running, not starting it.
snapd.snap-repair.service is a disabled or a static unit not running, not starting it.
Setting up systemd-sysv (255.4-1ubuntu8.15) ...
Setting up libnss-systemd:amd64 (255.4-1ubuntu8.15) ...
Setting up binutils (2.42-4ubuntu2.10) ...
Setting up netplan.io (1.1.2-8ubuntu1~24.04.2) ...
Setting up libpam-systemd:amd64 (255.4-1ubuntu8.15) ...
Processing triggers for libc-bin (2.39-0ubuntu8.7) ...
Processing triggers for man-db (2.12.0-4build2) ...
Processing triggers for dbus (1.14.10-4ubuntu4.1) ...
Processing triggers for install-info (7.1-3build2) ...

<!-- Встанови утиліту tree (або htop, якщо її немає). -->

artyr@Arhivar:~$ sudo apt install tree
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following packages were automatically installed and are no longer required:
libcmark0.30.2 libdrm-nouveau2 libdrm-radeon1 libgl1-amber-dri libglapi-mesa libllvm19 libwayland-server0
libxcb-dri2-0 tldr-hs
Use 'sudo apt autoremove' to remove them.
The following NEW packages will be installed:
tree
0 upgraded, 1 newly installed, 0 to remove and 1 not upgraded.
Need to get 47.4 kB of archives.
After this operation, 111 kB of additional disk space will be used.
Get:1 http://archive.ubuntu.com/ubuntu noble-updates/universe amd64 tree amd64 2.1.1-2ubuntu3.24.04.2 [47.4 kB]
Fetched 47.4 kB in 2s (29.2 kB/s)
Selecting previously unselected package tree.
(Reading database ... 48259 files and directories currently installed.)
Preparing to unpack .../tree_2.1.1-2ubuntu3.24.04.2_amd64.deb ...
Unpacking tree (2.1.1-2ubuntu3.24.04.2) ...
Setting up tree (2.1.1-2ubuntu3.24.04.2) ...
Processing triggers for man-db (2.12.0-4build2) ...

<!-- Перевір, чи встановлено пакет, і виведіть його версію.. -->

artyr@Arhivar:~$ apt list --installed | grep tree

WARNING: apt does not have a stable CLI interface. Use with caution in scripts.

tree/noble-updates,now 2.1.1-2ubuntu3.24.04.2 amd64 [installed]

<!-- Видали встановлений пакет. -->

artyr@Arhivar:~$ sudo apt purge tree
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following packages were automatically installed and are no longer required:
libcmark0.30.2 libdrm-nouveau2 libdrm-radeon1 libgl1-amber-dri libglapi-mesa libllvm19 libwayland-server0
libxcb-dri2-0 tldr-hs
Use 'sudo apt autoremove' to remove them.
The following packages will be REMOVED:
tree\*
0 upgraded, 0 newly installed, 1 to remove and 1 not upgraded.
After this operation, 111 kB disk space will be freed.
Do you want to continue? [Y/n] y
(Reading database ... 48266 files and directories currently installed.)
Removing tree (2.1.1-2ubuntu3.24.04.2) ...
Processing triggers for man-db (2.12.0-4build2) ...

<!-- Завдання 2. Керування сервісами через systemctl -->
<!-- Перевір статус сервісу ssh (або cron, або nginx, якщо є). -->

artyr@Arhivar:~$ systemctl status ssh
○ ssh.service - OpenBSD Secure Shell server
Loaded: loaded (/usr/lib/systemd/system/ssh.service; disabled; preset: enabled)
Active: inactive (dead)
TriggeredBy: ● ssh.socket
Docs: man:sshd(8)
man:sshd_config(5)

<!-- Зупини сервіс та переконайтеся, що він не активний. -->

artyr@Arhivar:~$ sudo systemctl stop ssh
Stopping 'ssh.service', but its triggering units are still active:
ssh.socket
artyr@Arhivar:~$ systemctl status ssh
○ ssh.service - OpenBSD Secure Shell server
Loaded: loaded (/usr/lib/systemd/system/ssh.service; disabled; preset: enabled)
Active: inactive (dead) since Sat 2026-05-02 19:33:19 EDT; 3s ago
Duration: 6.727s
TriggeredBy: ● ssh.socket
Docs: man:sshd(8)
man:sshd_config(5)
Process: 5100 ExecStartPre=/usr/sbin/sshd -t (code=exited, status=0/SUCCESS)
Process: 5102 ExecStart=/usr/sbin/sshd -D $SSHD_OPTS (code=exited, status=0/SUCCESS)
Main PID: 5102 (code=exited, status=0/SUCCESS)

May 02 19:33:12 Arhivar systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
May 02 19:33:12 Arhivar sshd[5102]: Server listening on 0.0.0.0 port 22.
May 02 19:33:12 Arhivar sshd[5102]: Server listening on :: port 22.
May 02 19:33:12 Arhivar systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
May 02 19:33:19 Arhivar sshd[5102]: Received signal 15; terminating.
May 02 19:33:19 Arhivar systemd[1]: Stopping ssh.service - OpenBSD Secure Shell server...
May 02 19:33:19 Arhivar systemd[1]: ssh.service: Deactivated successfully.
May 02 19:33:19 Arhivar systemd[1]: Stopped ssh.service - OpenBSD Secure Shell server.

<!-- Запусти сервіс знову. -->

artyr@Arhivar:~$ sudo systemctl start ssh
artyr@Arhivar:~$ systemctl status ssh
● ssh.service - OpenBSD Secure Shell server
Loaded: loaded (/usr/lib/systemd/system/ssh.service; disabled; preset: enabled)
Active: active (running) since Sat 2026-05-02 19:33:32 EDT; 2s ago
TriggeredBy: ● ssh.socket
Docs: man:sshd(8)
man:sshd_config(5)
Process: 5114 ExecStartPre=/usr/sbin/sshd -t (code=exited, status=0/SUCCESS)
Main PID: 5116 (sshd)
Tasks: 1 (limit: 9443)
Memory: 1.2M ()
CGroup: /system.slice/ssh.service
└─5116 "sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups"

May 02 19:33:32 Arhivar systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
May 02 19:33:32 Arhivar sshd[5116]: Server listening on 0.0.0.0 port 22.
May 02 19:33:32 Arhivar sshd[5116]: Server listening on :: port 22.
May 02 19:33:32 Arhivar systemd[1]: Started ssh.service - OpenBSD Secure Shell server.

<!-- Додай сервіс в автозавантаження (щоб він запускався разом із системою). -->

artyr@Arhivar:~$ sudo systemctl enable ssh
Synchronizing state of ssh.service with SysV service script with /usr/lib/systemd/systemd-sysv-install.
Executing: /usr/lib/systemd/systemd-sysv-install enable ssh
Created symlink /etc/systemd/system/sshd.service → /usr/lib/systemd/system/ssh.service.
Created symlink /etc/systemd/system/multi-user.target.wants/ssh.service → /usr/lib/systemd/system/ssh.service.

<!-- Завдання 3. Робота з логами -->
<!-- Перейди в директорію /var/log і виведіть останні 10 рядків файлу syslog (або messages). -->

artyr@Arhivar:~$ cd /var/log
artyr@Arhivar:/var/log$ tail /var/log/syslog
2026-05-02T19:34:42.938523-04:00 Arhivar systemd[1]: Reloading finished in 164 ms.
2026-05-02T19:34:42.958706-04:00 Arhivar systemd[1]: Reloading requested from client PID 5228 ('systemctl') (unit init.scope)...
2026-05-02T19:34:42.958795-04:00 Arhivar systemd[1]: Reloading...
2026-05-02T19:34:43.133504-04:00 Arhivar systemd[1]: Reloading finished in 174 ms.
2026-05-02T19:34:42.424804-04:00 Arhivar systemd-resolved[3782]: Clock change detected. Flushing caches.
2026-05-02T19:34:48.047580-04:00 Arhivar systemd[1]: Stopping ssh.service - OpenBSD Secure Shell server...
2026-05-02T19:34:48.048345-04:00 Arhivar systemd[1]: ssh.service: Deactivated successfully.
2026-05-02T19:34:48.048607-04:00 Arhivar systemd[1]: Stopped ssh.service - OpenBSD Secure Shell server.
2026-05-02T19:35:01.430118-04:00 Arhivar CRON[5336]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
2026-05-02T19:35:13.023919-04:00 Arhivar systemd-resolved[3782]: Clock change detected. Flushing caches.

<!-- Використовуй journalctl, щоб переглянути тільки помилки (рівень priority "err") у вашій системі. -->

artyr@Arhivar:/var/log$ journalctl -p err -b
May 02 16:15:44 Arhivar kernel: #2 #3 #4 #5 #6 #7 #8 #9 #10 #11 #12 #13 #14 #15
May 02 16:15:44 Arhivar kernel: PCI: Fatal: No config space access function found
May 02 16:15:44 Arhivar kernel: kvm: no hardware support
May 02 16:15:44 Arhivar kernel: ip_local_port_range: prefer different parity for start/end values.
May 02 16:15:44 Arhivar kernel: FS-Cache: Duplicate cookie detected
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie c=00000005 [p=00000002 fl=222 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie d=000000000baef064{9P.session} n=00000000588dafd7
May 02 16:15:44 Arhivar kernel: FS-Cache: O-key=[10] '34323934393337343436'
May 02 16:15:44 Arhivar kernel: FS-Cache: N-cookie c=00000006 [p=00000002 fl=2 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: N-cookie d=000000000baef064{9P.session} n=0000000045e44b49
May 02 16:15:44 Arhivar kernel: FS-Cache: N-key=[10] '34323934393337343436'
May 02 16:15:44 Arhivar kernel: FS-Cache: Duplicate cookie detected
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie c=00000008 [p=00000007 fl=226 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie d=0000000057e5e16b{9p.inode} n=00000000699e7726
May 02 16:15:44 Arhivar kernel: FS-Cache: O-key=[8] '51f7080000000800'
May 02 16:15:44 Arhivar kernel: FS-Cache: N-cookie c=00000009 [p=00000007 fl=2 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: N-cookie d=0000000057e5e16b{9p.inode} n=00000000a9dc79e9
May 02 16:15:44 Arhivar kernel: FS-Cache: N-key=[8] '51f7080000000800'
May 02 16:15:44 Arhivar kernel: FS-Cache: Duplicate cookie detected
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie c=00000008 [p=00000007 fl=226 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie d=0000000057e5e16b{9p.inode} n=00000000699e7726
May 02 16:15:44 Arhivar kernel: FS-Cache: O-key=[8] '51f7080000000800'
May 02 16:15:44 Arhivar kernel: FS-Cache: N-cookie c=0000000a [p=00000007 fl=2 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: N-cookie d=0000000057e5e16b{9p.inode} n=00000000fdcb2bca
May 02 16:15:44 Arhivar kernel: FS-Cache: N-key=[8] '51f7080000000800'
May 02 16:15:44 Arhivar kernel: FS-Cache: Duplicate cookie detected
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie c=0000000c [p=00000007 fl=226 nc=0 na=1]
May 02 16:15:44 Arhivar kernel: FS-Cache: O-cookie d=0000000057e5e16b{9p.inode} n=0000000054715c54
May 02 16:15:44 Arhivar kernel: FS-Cache: O-key=[8] '58f7080000000500'
lines 1-29

<!-- Знайди у журналах запис про запуск або зупинку сервісу, з яким ви працювали у Завданні 2. -->

artyr@Arhivar:/var/log$ journalctl -u ssh -b | grep -E "Started|Stopped|Starting|Stopping"
May 02 19:33:12 Arhivar systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
May 02 19:33:12 Arhivar systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
May 02 19:33:19 Arhivar systemd[1]: Stopping ssh.service - OpenBSD Secure Shell server...
May 02 19:33:19 Arhivar systemd[1]: Stopped ssh.service - OpenBSD Secure Shell server.
May 02 19:33:32 Arhivar systemd[1]: Starting ssh.service - OpenBSD Secure Shell server...
May 02 19:33:32 Arhivar systemd[1]: Started ssh.service - OpenBSD Secure Shell server.
May 02 19:34:48 Arhivar systemd[1]: Stopping ssh.service - OpenBSD Secure Shell server...
May 02 19:34:48 Arhivar systemd[1]: Stopped ssh.service - OpenBSD Secure Shell server.
artyr@Arhivar:/var/log$

<!-- Завдання 4. Створення власного сервісу -->

<!-- Створи простий bash-скрипт у своєму домашньому каталозі, який щосекунди записує поточну дату в текстовий файл. -->

artyr@Arhivar:/var/log$ cd ~
artyr@Arhivar:~$ nano timer.sh
artyr@Arhivar:~$ chmod +x timer.sh
artyr@Arhivar:~$

<!-- Створи файл конфігурації сервісу /etc/systemd/system/myscript.service. -->

artyr@Arhivar:~$ sudo nano /etc/systemd/system/myscript.service

<!-- Налаштуй його так, щоб він запускав ваш скрипт. -->

artyr@Arhivar:~$ sudo systemctl daemon-reload

<!-- Запусти сервіс, перевірте його статус та переконайтеся, що дані записуються у файл. -->

artyr@Arhivar:~$ sudo systemctl start myscript.service
artyr@Arhivar:~$ systemctl status myscript.service
● myscript.service - My Simple Timer Service
Loaded: loaded (/etc/systemd/system/myscript.service; disabled; preset: enabled)
Active: active (running) since Sat 2026-05-02 19:46:47 EDT; 4s ago
Main PID: 5397 (timer.sh)
Tasks: 2 (limit: 9443)
Memory: 880.0K ()
CGroup: /system.slice/myscript.service
├─5397 /bin/bash /home/artyr/timer.sh
└─5409 sleep 1

May 02 19:46:47 Arhivar systemd[1]: Started myscript.service - My Simple Timer Service.
May 02 19:46:47 Arhivar timer.sh[5397]: Скрипт запущено. Натисніть [CTRL+C] для зупинки.
artyr@Arhivar:~$ tail -f /home/artyr/date_log.txt
Sat May 2 19:46:56 EDT 2026
Sat May 2 19:46:57 EDT 2026
Sat May 2 19:46:58 EDT 2026
Sat May 2 19:46:57 EDT 2026
Sat May 2 19:46:58 EDT 2026
Sat May 2 19:46:59 EDT 2026
Sat May 2 19:47:00 EDT 2026
Sat May 2 19:47:01 EDT 2026
Sat May 2 19:47:02 EDT 2026
Sat May 2 19:47:03 EDT 2026
Sat May 2 19:47:04 EDT 2026
Sat May 2 19:47:05 EDT 2026
Sat May 2 19:47:06 EDT 2026
Sat May 2 19:47:07 EDT 2026
Sat May 2 19:47:08 EDT 2026
Sat May 2 19:47:09 EDT 2026
Sat May 2 19:47:10 EDT 2026
Sat May 2 19:47:11 EDT 2026
