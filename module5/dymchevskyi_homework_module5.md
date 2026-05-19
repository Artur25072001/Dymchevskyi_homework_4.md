<!-- Завдання 1. Мережева діагностика  -->
<!-- 1. Виведи IP-адреси та інтерфейси: -->

artyr@Arhivar:~$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
inet 127.0.0.1/8 scope host lo
valid_lft forever preferred_lft forever
inet 10.255.255.254/32 brd 10.255.255.254 scope global lo
valid_lft forever preferred_lft forever
inet6 ::1/128 scope host
valid_lft forever preferred_lft forever
2: eth0: <BROADCAST,MULTICAST> mtu 1500 qdisc mq state DOWN group default qlen 1000
link/ether 0a:00:27:00:00:15 brd ff:ff:ff:ff:ff:ff
3: eth1: <BROADCAST,MULTICAST> mtu 1500 qdisc mq state DOWN group default qlen 1000
link/ether 10:ff:e0:01:5e:5c brd ff:ff:ff:ff:ff:ff
4: loopback0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc mq state UP group default qlen 1000
link/ether 00:15:5d:2b:19:90 brd ff:ff:ff:ff:ff:ff
5: eth2: <BROADCAST,MULTICAST> mtu 1500 qdisc mq state DOWN group default qlen 1000
link/ether 1c:ce:51:33:5f:13 brd ff:ff:ff:ff:ff:ff
6: eth3: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc mq state UP group default qlen 1000
link/ether ec:75:0c:42:86:e5 brd ff:ff:ff:ff:ff:ff
inet 192.168.40.211/24 brd 192.168.40.255 scope global noprefixroute eth3
valid_lft forever preferred_lft forever
inet6 fe80::e1c0:1921:72c5:1e5/64 scope link nodad noprefixroute
valid_lft forever preferred_lft forever

<!-- 2.Перевір доступність публічного вузла: -->

artyr@Arhivar:~$ ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=115 time=101 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=115 time=24.5 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=115 time=39.4 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=115 time=22.1 ms
64 bytes from 8.8.8.8: icmp_seq=5 ttl=115 time=23.1 ms
64 bytes from 8.8.8.8: icmp_seq=6 ttl=115 time=21.7 ms
64 bytes from 8.8.8.8: icmp_seq=7 ttl=115 time=22.3 ms
64 bytes from 8.8.8.8: icmp_seq=8 ttl=115 time=23.5 ms
^C
--- 8.8.8.8 ping statistics ---
8 packets transmitted, 8 received, 0% packet loss, time 6997ms
rtt min/avg/max/mdev = 21.655/34.678/100.976/25.650 ms

<!-- 3. Перевір відкриті listening-порти: -->

artyr@Arhivar:~$ ss -tulpn
Netid State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
udp UNCONN 0 0 127.0.0.54:53 0.0.0.0:_
udp UNCONN 0 0 127.0.0.53%lo:53 0.0.0.0:_
udp UNCONN 0 0 10.255.255.254:53 0.0.0.0:_
udp UNCONN 0 0 127.0.0.1:323 0.0.0.0:_
udp UNCONN 0 0 [::1]:323 [::]:_
tcp LISTEN 0 4096 127.0.0.54:53 0.0.0.0:_
tcp LISTEN 0 511 0.0.0.0:80 0.0.0.0:_
tcp LISTEN 0 4096 0.0.0.0:22 0.0.0.0:_
tcp LISTEN 0 1000 10.255.255.254:53 0.0.0.0:_
tcp LISTEN 0 4096 127.0.0.53%lo:53 0.0.0.0:_
tcp LISTEN 0 511 [::]:80 [::]:_
tcp LISTEN 0 4096 [::]:22 [::]:_

<!-- Завдання 2. SSH-доступ з ключами та config  -->
<!-- 1. Згенеруй SSH-ключ -->

artyr@Arhivar:~$ ssh-keygen -t rsa -b 4096
Generating public/private rsa key pair.
Enter file in which to save the key (/home/artyr/.ssh/id_rsa):
/home/artyr/.ssh/id_rsa already exists.
Overwrite (y/n)? y
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /home/artyr/.ssh/id_rsa
Your public key has been saved in /home/artyr/.ssh/id_rsa.pub
The key fingerprint is:
SHA256:fH3O8QOBRxyaUJ0M1ePSaAru1d7DrNL0HhFSiT72R3A artyr@Arhivar
The key's randomart image is:
+---[RSA 4096]----+
| ..o*+=..|
| . =*o+E|
| +.+++.|
| . . ..Booo|
| S o *.*o |
| o o *.+o|
| . . + Boo|
| . . o *o|
| ..o..|

<!-- 2.Скопіюй ключ на сервер: -->

artyr@Arhivar:~$ ssh-copy-id -p 2233 student@127.0.0.1
/usr/bin/ssh-copy-id: INFO: Source of key(s) to be installed: "/home/artyr/.ssh/id_rsa.pub"
The authenticity of host '[127.0.0.1]:2233 ([127.0.0.1]:2233)' can't be established.
ED25519 key fingerprint is SHA256:CGnCuERi2HQILQtMrzdWNxfq/MVENIhBfUqhkwQwXAk.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
/usr/bin/ssh-copy-id: INFO: attempting to log in with the new key(s), to filter out any that are already installed
/usr/bin/ssh-copy-id: INFO: 1 key(s) remain to be installed -- if you are prompted now it is to install the new keys
student@127.0.0.1's password:

Number of key(s) added: 1

Now try logging into the machine, with: "ssh -p 2233 'student@127.0.0.1'"
and check to make sure that only the key(s) you wanted were added.

<!-- 3. Створи або онови файл ~/.ssh/config і додай Host-запис для сервера: -->

artyr@Arhivar:~$ nano ~/.ssh/config

<!-- 4. Підключися до сервера короткою командою: -->

artyr@Arhivar:~$ ssh myserver

<!-- 5. Перевір, що пароль не запитується. -->

Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.167.4-microsoft-standard-WSL2 x86_64)

- Documentation: https://help.ubuntu.com
- Management: https://landscape.canonical.com
- Support: https://ubuntu.com/pro

This system has been minimized by removing packages and content that are
not required on a system that users do not log into.

To restore this content, you can run the 'unminimize' command.
student@119980f7969d:~$

<!-- Завдання 3. Копіювання файлів між машинами  -->
<!-- 1. Створи локальний тестовий файл: -->

artyr@Arhivar:~$ echo "test" > test.txt
artyr@Arhivar:~$ ls -la
total 88
drwxr-x--- 11 artyr artyr 4096 May 19 13:49 .
drwxr-xr-x 5 root root 4096 Mar 23 19:55 ..
lrwxrwxrwx 1 artyr artyr 23 Mar 12 11:04 .aws -> /mnt/c/Users/artyr/.aws
lrwxrwxrwx 1 artyr artyr 25 Mar 12 11:04 .azure -> /mnt/c/Users/artyr/.azure
-rw------- 1 artyr artyr 6529 May 8 12:10 .bash_history
-rw-r--r-- 1 artyr artyr 220 Mar 4 12:20 .bash_logout
-rw-r--r-- 1 artyr artyr 3858 Mar 8 12:05 .bashrc
drwx------ 6 artyr artyr 4096 Mar 20 07:01 .cache
drwx------ 3 artyr artyr 4096 Mar 20 08:26 .config
drwxr-xr-x 5 artyr artyr 4096 Mar 12 11:04 .docker
drwxr-xr-x 2 artyr artyr 4096 Mar 20 07:01 .landscape
-rw------- 1 artyr artyr 20 May 6 14:39 .lesshst
drwxr-xr-x 5 artyr artyr 4096 Mar 8 12:05 .local
-rw-r--r-- 1 artyr artyr 0 May 19 12:19 .motd_shown
-rw-r--r-- 1 artyr artyr 894 Mar 8 12:05 .profile
drwx------ 2 artyr artyr 4096 May 19 13:48 .ssh
-rw-r--r-- 1 artyr artyr 0 Mar 20 07:04 .sudo_as_admin_successful
-rw-r--r-- 1 artyr artyr 162 Mar 8 12:02 .wget-hsts
-rw-r--r-- 1 artyr artyr 783 May 2 19:47 date_log.txt
-rw-r--r-- 3 artyr artyr 0 Mar 23 19:42 hard_link
drwxr-xr-x 2 artyr artyr 4096 Mar 19 10:28 new_Dir
drwxr-xr-x 2 artyr artyr 4096 Apr 30 20:11 new_dir
-rw-r--r-- 3 artyr artyr 0 Mar 23 19:42 new_file
-rw------- 1 artyr artyr 0 Apr 8 10:52 nohup.out
drwx------ 2 artyr artyr 4096 Mar 19 10:53 secure
lrwxrwxrwx 1 artyr artyr 8 Mar 23 19:45 soft_link -> new_file
-rwxr--r-- 1 artyr artyr 13 Mar 19 10:50 test.sh
-rw-r--r-- 1 artyr artyr 5 May 19 13:49 test.txt
-rwxr-xr-x 1 artyr artyr 188 May 2 19:44 timer.sh

<!-- 2. Передай файл на сервер через scp. -->

artyr@Arhivar:~$ scp test.txt myserver:/home/student/
test.txt

<!-- 3. Створи на сервері директорію для синхронізації. -->

artyr@Arhivar:~$ ssh myserver "mkdir -p /home/student/sync_folder"

<!-- 4. Синхронізуй локальну папку з сервером через rsync. -->

artyr@Arhivar:~/my_data$ rsync -avz ./ myserver:/home/student/sync_folder/
sending incremental file list
./
data.txt

sent 145 bytes received 38 bytes 366.00 bytes/sec
total size is 13 speedup is 0.07

<!-- 5. Підключися через sftp та перевір, що файли присутні. -->

artyr@Arhivar:~/my_data$ sftp myserver
Connected to myserver.
sftp> pwd
Remote working directory: /home/student
sftp> ls -la
drwxr-x--- 5 student student 4096 May 19 17:54 .
drwxr-xr-x 1 root root 4096 May 19 17:47 ..
-rw------- 1 student student 5 May 19 17:49 .bash_history
-rw-r--r-- 1 student student 220 Jan 6 2022 .bash_logout
-rw-r--r-- 1 student student 3771 Jan 6 2022 .bashrc
drwx------ 2 student student 4096 May 19 17:47 .cache
-rw-r--r-- 1 student student 807 Jan 6 2022 .profile
drwx------ 2 student student 4096 May 19 17:47 .ssh
drwxr-xr-x 2 student student 4096 May 19 17:55 sync_folder
-rw-r--r-- 1 student student 5 May 19 17:53 test.txt
sftp> cd sync_folder/
sftp> ls -la
drwxr-xr-x 2 student student 4096 May 19 17:55 .
drwxr-x--- 5 student student 4096 May 19 17:54 ..
-rw-r--r-- 1 student student 13 May 19 17:55 data.txt
