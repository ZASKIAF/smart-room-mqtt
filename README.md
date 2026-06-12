# Smart Room Monitoring menggunakan MQTT, Python, dan Mosquitto Broker

## Deskripsi Proyek

Proyek ini merupakan implementasi komunikasi MQTT pada sistem Cyber Physical System (CPS) menggunakan Python dan Mosquitto Broker. Studi kasus yang digunakan adalah **Smart Room Monitoring**, yaitu sistem pemantauan kondisi ruangan yang mensimulasikan pengiriman data sensor seperti suhu, kelembaban, cahaya, dan gerakan menggunakan pola komunikasi **publish-subscribe**.

Implementasi mencakup lima skenario pengujian:

1. Komunikasi dasar Publisher–Subscriber
2. Pengiriman data dengan QoS 0, QoS 1, dan QoS 2
3. Penggunaan beberapa topik MQTT
4. Penggunaan wildcard topic (+)
5. Penggunaan wildcard topic (#)

---

## Prasyarat

Pastikan perangkat telah terpasang:

* Python 3.x
* Mosquitto Broker
* Library paho-mqtt

---

## Instalasi

### 1. Install Mosquitto Broker

Download Mosquitto Broker dari:

https://mosquitto.org/download/

Tambahkan konfigurasi berikut pada file `mosquitto.conf`:

```conf
listener 1883
allow_anonymous true
```

Restart Mosquitto setelah konfigurasi disimpan.

### 2. Install Library MQTT untuk Python

```bash
pip install paho-mqtt
```

### 3. Menjalankan Mosquitto Broker

```bash
net start mosquitto
```

Untuk memastikan broker berjalan dengan baik:

CMD 1:

```bash
mosquitto_sub -h localhost -t test/topic
```

CMD 2:

```bash
mosquitto_pub -h localhost -t test/topic -m "Hello MQTT"
```

Jika pesan "Hello MQTT" muncul pada subscriber, maka broker telah berjalan dengan benar.

---

## Struktur Folder

```text
smart-room-mqtt/
├── publisher.py
├── subscriber.py
├── scenario2_publisher.py
├── scenario2_subscriber.py
├── scenario3_publisher.py
├── scenario3_subscriber.py
├── scenario4_publisher.py
├── scenario4_subscriber.py
├── scenario5_publisher.py
├── scenario5_subscriber.py
└── README.md
```

---

## Cara Menjalankan Program

Buka dua jendela Command Prompt (CMD).

Jalankan subscriber terlebih dahulu, kemudian jalankan publisher.

---

### Skenario 1 – Komunikasi Dasar

Topik:

```text
smartroom/temperature
```

CMD 1:

```bash
python subscriber.py
```

CMD 2:

```bash
python publisher.py
```

---

### Skenario 2 – Pengiriman Data dengan QoS 0, QoS 1, dan QoS 2

Topik:

```text
smartroom/temperature
smartroom/humidity
smartroom/motion
```

CMD 1:

```bash
python scenario2_subscriber.py
```

CMD 2:

```bash
python scenario2_publisher.py
```

---

### Skenario 3 – Penggunaan Beberapa Topik

Topik:

```text
smartroom/livingroom/temperature
smartroom/bedroom/light
smartroom/kitchen/gas
```

CMD 1:

```bash
python scenario3_subscriber.py
```

CMD 2:

```bash
python scenario3_publisher.py
```

---

### Skenario 4 – Penggunaan Wildcard (+)

Topik Subscribe:

```text
smartroom/+/temperature
```

CMD 1:

```bash
python scenario4_subscriber.py
```

CMD 2:

```bash
python scenario4_publisher.py
```

Wildcard (+) digunakan untuk menerima pesan dari satu level topik yang berbeda.

---

### Skenario 5 – Penggunaan Wildcard (#)

Topik Subscribe:

```text
smartroom/#
```

CMD 1:

```bash
python scenario5_subscriber.py
```

CMD 2:

```bash
python scenario5_publisher.py
```

Wildcard (#) digunakan untuk menerima seluruh pesan yang berada di bawah hierarki topik `smartroom`.

---

## Struktur Topik MQTT

```text
smartroom/
├── livingroom/
│   └── temperature
├── bedroom/
│   └── light
├── kitchen/
│   └── gas
├── humidity
├── motion
└── temperature
```

---

## Hasil Pengujian

Setiap skenario diuji menggunakan Mosquitto Broker lokal (`localhost`) dengan dua terminal terpisah sebagai publisher dan subscriber.

Hasil pengujian menunjukkan bahwa:

* Publisher berhasil mengirim pesan ke broker.
* Subscriber berhasil menerima pesan sesuai topik yang didaftarkan.
* QoS 0, QoS 1, dan QoS 2 menunjukkan mekanisme pengiriman yang berbeda.
* Wildcard (+) dapat menerima pesan pada satu level topik.
* Wildcard (#) dapat menerima seluruh topik turunan dari `smartroom`.

---

## Author

Nama: Zaskia Fitri Nur Azizh

Mata Kuliah: Cyber Physical System

Tahun: 2026
