# Praktikum CI/CD Container

> [!NOTE]
> This is an academic project created to fulfill a university
> coursework requirement. It is intended for educational
> purposes, not production use or active open-source development.
Repository ini merupakan hasil pengerjaan Modul 11 mata kuliah Pengembangan dan Operasi di Universitas Mikroskil.

Praktikum ini bertujuan untuk memahami implementasi Continuous Integration (CI), Continuous Delivery (CD), deployment otomatis, serta mekanisme rollback pada aplikasi berbasis container.

## Teknologi yang Digunakan

- Python dan Flask
- Gunicorn
- Docker dan Docker Compose
- GitHub Actions
- Docker Hub
- Trivy
- Pytest
- Windows Task Scheduler

## Tahapan Implementasi

### Level 1: Continuous Integration

- Pengujian aplikasi secara otomatis.
- Pembuatan container image.
- Smoke test melalui endpoint `/health`.
- Pemindaian kerentanan menggunakan Trivy.
- Simulasi kegagalan unit test untuk memverifikasi quality gate.

### Level 2: Continuous Delivery

- Publikasi container image ke Docker Hub.
- Penggunaan tag `latest` dan SHA commit Git.
- Pengelolaan kredensial melalui GitHub Actions Secrets.
- Simulasi penggunaan base image yang memiliki kerentanan.

### Level 3: Automatic Deployment dan Rollback

- Deployment otomatis dengan interval dua menit.
- Pembaruan aplikasi dari versi 1 ke versi 2.
- Simulasi kegagalan aplikasi pada versi 3.
- Quick rollback menggunakan image versi sebelumnya.
- Permanent rollback melalui Git revert dan pull request.
- Penambahan regression test untuk mencegah kegagalan serupa.

## Menjalankan Aplikasi

Clone repository:

```bash
git clone https://github.com/Yoruxyv/ci-cd-mikroskill.git
cd ci-cd-mikroskill
```

Build container image:

```bash
docker build -f Containerfile -t myapp .
```

Jalankan container:

```bash
docker run --rm -p 8081:8080 myapp
```

Aplikasi dapat diakses melalui:

| Endpoint | Keterangan |
| --- | --- |
| `http://localhost:8081/` | Halaman utama aplikasi |
| `http://localhost:8081/health` | Pemeriksaan kesehatan aplikasi |

## Hasil Pengujian

| Pengujian | Hasil |
| --- | --- |
| Unit test | Berhasil |
| Container build | Berhasil |
| Smoke test | Berhasil |
| Security scan | Berhasil |
| Simulasi kegagalan unit test | Terdeteksi |
| Simulasi kerentanan container | Terdeteksi |
| Publikasi image | Berhasil |
| Automatic deployment | Berhasil |
| Quick rollback | Berhasil |
| Permanent rollback | Berhasil |
| Pencegahan regresi melalui CI | Berhasil |
| Verifikasi deployment akhir | Berhasil |

## Dokumentasi

- [GitHub Actions](https://github.com/Yoruxyv/ci-cd-mikroskill/actions)
- [Pull Requests](https://github.com/Yoruxyv/ci-cd-mikroskill/pulls?q=is%3Apr)
- [Docker Hub](https://hub.docker.com/r/dendroculus/myapp/tags)

Dokumentasi screenshot dan bukti pengerjaan setiap tahapan disertakan secara terpisah dalam pengumpulan tugas.

## Catatan Implementasi

Praktikum ini menggunakan Docker sebagai alternatif Podman sesuai izin dosen. Mekanisme deployment otomatis yang pada modul menggunakan Quadlet dan systemd diadaptasi menggunakan Docker Compose, PowerShell, dan Windows Task Scheduler pada lingkungan Windows.

Scheduled task dinonaktifkan setelah seluruh pengujian dan verifikasi selesai.

## Identitas Mahasiswa

- **Nama:** Hans Valerie
- **NIM:** 241110035
- **Program Studi:** S-1 Teknik Informatika
- **Mata Kuliah:** Pengembangan dan Operasi
- **Institusi:** Universitas Mikroskil
