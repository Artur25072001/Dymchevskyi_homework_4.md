<!-- 1. Запуск -->

PS E:\NEOVERSITY\Dymchevskyi_homework_4.md\module7> docker build -t fastapi-lifecycle .
[+] Building 20.8s (10/10) FINISHED docker:desktop-linux
=> [internal] load build definition from Dockerfile 0.0s
=> => transferring dockerfile: 313B 0.0s
=> [internal] load metadata for docker.io/library/python:3.11-slim 0.3s
=> [internal] load .dockerignore 0.0s
=> => transferring context: 2B 0.0s
=> [1/5] FROM docker.io/library/python:3.11-slim@sha256:a3ab0b966bc4e91546a033e22093cb840908979487a9fc0e6e38295747e49ac0 6.5s
=> => resolve docker.io/library/python:3.11-slim@sha256:a3ab0b966bc4e91546a033e22093cb840908979487a9fc0e6e38295747e49ac0 0.0s
=> => sha256:45006ceeeea9e2ca59a046b6f4ac9a212e4b27b3d8d6e7d348b03f0aaccdac99 250B / 250B 0.2s
=> => sha256:8649771fee179d7c2590c94f533aaa5fceb70e36e25dec83672fe836d99577c5 0B / 1.29MB 20.3s
=> => sha256:797d495f2c68eb4664df918d39078ca04612d7ef47c57b5c784f7f6eedd42bf5 14.37MB / 14.37MB 3.6s
=> => sha256:5b4d6ff92fc4e14e911b7753c954fac965d48c40fe1075758d284148ccace970 29.78MB / 29.78MB 4.6s
=> => extracting sha256:5b4d6ff92fc4e14e911b7753c954fac965d48c40fe1075758d284148ccace970 1.0s
=> => extracting sha256:8649771fee179d7c2590c94f533aaa5fceb70e36e25dec83672fe836d99577c5 0.1s
=> => extracting sha256:797d495f2c68eb4664df918d39078ca04612d7ef47c57b5c784f7f6eedd42bf5 0.7s
=> => extracting sha256:45006ceeeea9e2ca59a046b6f4ac9a212e4b27b3d8d6e7d348b03f0aaccdac99 0.0s
=> [internal] load build context 0.0s
=> => transferring context: 616B 0.0s
=> [2/5] RUN apt-get update && apt-get install -y procps && rm -rf /var/lib/apt/lists/\* 4.4s
=> [3/5] WORKDIR /app 0.0s
=> [4/5] RUN pip install --no-cache-dir fastapi uvicorn 6.9s
=> [5/5] COPY main.py . 0.1s
=> exporting to image 1.9s
=> => exporting layers 1.3s
=> => exporting manifest sha256:78aea76187198517d0f7f55a7001c0c1ecb431339f2e0a212f2ae43a13dfbd34 0.0s
=> => exporting config sha256:61cea26ba3975ecccdb68070d9e833894e86363e861ddb5193a47bab683eb824 0.0s
=> => exporting attestation manifest sha256:49b198d9407b28751a99ea21c02f068946740164d999fe87e3108528888f066b 0.0s
=> => exporting manifest list sha256:e49177dee55027999949b87bd6e163463c89c476b46ba0a0275be4c44031e2ac 0.0s
=> => naming to docker.io/library/fastapi-lifecycle:latest 0.0s
=> => unpacking to docker.io/library/fastapi-lifecycle:latest 0.5s

View build details: docker-desktop://dashboard/build/desktop-linux/desktop-linux/knf25o2ocnucbgtv08x3ehu6n
PS E:\NEOVERSITY\Dymchevskyi_homework_4.md\module7> docker run -d -p 8080:8080 --name fastapi-container fastapi-lifecycle
bd56250586dce4f52fed7e5c683166f9df3108aad67b32dab292e5857d911d10

<!-- 2. Процес -->

PS E:\NEOVERSITY\Dymchevskyi_homework_4.md\module7> docker exec -it fastapi-container ps aux
USER PID %CPU %MEM VSZ RSS TTY STAT START TIME COMMAND
root 1 1.3 0.5 52792 43692 ? Ss 15:06 0:00 /usr/local/bin/python3.11 /usr/local/bin/uvicorn main:app --host 0.0.0.0 --port 8080
root 7 25.0 0.0 6788 3648 pts/0 Rs+ 15:06 0:00 ps aux

<!-- Пояснення -->

PID 1 всередині контейнера — це процес сервера uvicorn. Він став головним, оскільки в Dockerfile було використано exec-форму інструкції CMD ["uvicorn", "main:app", ...]. Це дозволило запустити бінарний файл напряму в ізольованому просторі імен без створення проміжної командної оболонки на кшталт /bin/sh.

<!-- 3. Завершення -->

PS E:\NEOVERSITY\Dymchevskyi_homework_4.md\module7> docker stop fastapi-container
fastapi-container

<!-- Пояснення -->

При виконанні команди docker stop головний процес отримує сигнал SIGTERM , який вимагає від програми коректно завершити роботу та звільнити ресурси . Якщо процес ігнорує цей сигнал, Docker чекає стандартний таймаут, після чого примусово знищує його жорстким сигналом SIGKILL на рівні ядра Linux.

<!-- 4. Логи -->

PS E:\NEOVERSITY\Dymchevskyi_homework_4.md\module7> docker logs fastapi-container
INFO: Started server process [1]
INFO: Waiting for application startup.
[FASTAPI] Сервер запущено.
INFO: Application startup complete.
INFO: Uvicorn running on http://0.0.0.0:8080 (Press CTRL+C to quit)
INFO: Shutting down

[FASTAPI] Сервер припиняє свою роботу.
INFO: Waiting for application shutdown.

<!-- Пояснення -->

Логи збираються безпосередньо через перехоплення демоном Docker стандартних потоків виводу stdout та stderr процесу з PID 1. Все, що сервер виводить у консоль, Docker логує на хост-машині.

Що визначає життя контейнера і чому він завершився:
Життя контейнера повністю еквівалентне життю процесу з PID 1. Контейнер існує лише доти, доки цей процес активний. Наш контейнер завершився, тому що uvicorn успішно перехопив сигнал SIGTERM від Docker, передав його у FastAPI , штатно завершив усі асинхронні завдання та самостійно зупинив виконання.
