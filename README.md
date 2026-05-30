# 🎂 Sweet Bakery E-Commerce

Fullstack e-commerce toko kue dengan FastAPI (Python) + Vue.js + PostgreSQL lokal.

## 🏗️ Arsitektur

```
bakery-ecommerce/
├── backend/          # FastAPI (Python)
├── frontend/         # Vue.js 3 + Tailwind CSS
├── nginx/            # Reverse proxy config
├── docker-compose.yml
└── README.md
```

## ✅ Fitur

### User
- Register / Login dengan email & password
- Login dengan Google OAuth
- Browse produk (filter kategori, search)
- Tambah ke keranjang
- Checkout dengan alamat pengiriman
- Pembayaran via Stripe (+ mode demo tanpa Stripe)
- Riwayat & detail pesanan

### Admin
- Dashboard dengan statistik revenue
- Manajemen produk (CRUD + stok)
- Manajemen pesanan (update status)
- Revenue analytics & produk terlaris

---

## 🚀 Cara Menjalankan

### 1. Persiapkan Database PostgreSQL Lokal

Buat database baru di PostgreSQL lokal Anda:

```sql
CREATE DATABASE bakery_db;
```

### 2. Konfigurasi Environment

**Backend** — salin `.env.example` ke `.env`:
```bash
cd backend
cp .env.example .env
```

Edit `backend/.env`:
```env
# Sesuaikan dengan PostgreSQL lokal Anda
DATABASE_URL=postgresql://postgres:PASSWORD_ANDA@host.docker.internal:5432/bakery_db

SECRET_KEY=ganti-dengan-random-string-panjang

# Google OAuth (opsional - bisa skip jika tidak pakai Google login)
GOOGLE_CLIENT_ID=your-client-id
GOOGLE_CLIENT_SECRET=your-client-secret

# Stripe (opsional - ada mode demo jika tidak dikonfigurasi)
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLISHABLE_KEY=pk_test_...
```

**Frontend** — salin `.env.example` ke `.env`:
```bash
cd frontend
cp .env.example .env
```

Edit `frontend/.env`:
```env
VITE_API_URL=/api
VITE_STRIPE_PK=pk_test_...   # Opsional
```

### 3. Jalankan Docker

```bash
# Di root folder bakery-ecommerce
docker-compose up --build
```

Tunggu hingga semua container berjalan. Lalu seed database:

```bash
docker exec bakery_backend python seed.py
```

### 4. Akses Aplikasi

| URL | Deskripsi |
|-----|-----------|
| http://localhost | Toko (via Nginx) |
| http://localhost:3000 | Frontend langsung |
| http://localhost:8000/docs | API Swagger docs |

### 5. Login Admin

```
Email   : admin@bakery.com
Password: admin123
```

---

## 🔧 Google OAuth Setup (Opsional)

1. Buka [Google Cloud Console](https://console.cloud.google.com/)
2. Buat project baru → APIs & Services → Credentials
3. Buat **OAuth 2.0 Client ID** (tipe: Web Application)
4. Tambahkan Authorized redirect URI:
   ```
   http://localhost:8000/api/auth/google/callback
   ```
5. Salin Client ID & Secret ke `backend/.env`

---

## 💳 Stripe Setup (Opsional)

1. Daftar di [stripe.com](https://stripe.com)
2. Dapatkan API keys dari dashboard Stripe (mode Test)
3. Isi `STRIPE_SECRET_KEY` dan `STRIPE_PUBLISHABLE_KEY` di `.env`

> **Tanpa Stripe**: Aplikasi tetap berjalan dalam **mode demo** — tombol "Konfirmasi Pembayaran" akan langsung menandai pesanan sebagai dibayar.

---

## 🛑 Menghentikan Docker

```bash
docker-compose down
```

---

## 📡 API Endpoints

| Method | Endpoint | Deskripsi |
|--------|----------|-----------|
| POST | `/api/auth/register` | Daftar akun baru |
| POST | `/api/auth/login` | Login |
| GET | `/api/auth/google` | URL Google OAuth |
| GET | `/api/products` | List produk aktif |
| POST | `/api/products` | Tambah produk (admin) |
| PUT | `/api/products/:id` | Edit produk (admin) |
| DELETE | `/api/products/:id` | Hapus produk (admin) |
| GET | `/api/cart` | Lihat keranjang |
| POST | `/api/cart` | Tambah ke keranjang |
| POST | `/api/orders/checkout` | Checkout & buat order |
| POST | `/api/orders/:id/confirm-payment` | Konfirmasi bayar |
| GET | `/api/orders/my` | Pesanan saya |
| GET | `/api/orders` | Semua pesanan (admin) |
| GET | `/api/orders/admin/revenue` | Statistik revenue (admin) |

Dokumentasi lengkap: **http://localhost:8000/docs**

---

## 🗂️ Struktur Database

- **users** — data user & autentikasi
- **products** — produk kue
- **cart_items** — keranjang belanja
- **orders** — pesanan
- **order_items** — item dalam pesanan
