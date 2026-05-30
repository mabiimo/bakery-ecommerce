<template>
  <div>
    <!-- Hero -->
    <section class="relative bg-gradient-to-br from-amber-50 to-orange-100 py-20">
      <div class="max-w-7xl mx-auto px-4 text-center">
        <div class="text-6xl mb-4">🎂</div>
        <h1 class="font-display text-5xl font-bold text-amber-900 mb-4">Sweet Bakery</h1>
        <p class="text-xl text-amber-700 mb-8 max-w-xl mx-auto">Kue lezat buatan tangan untuk setiap momen spesial.
          Dibuat dengan cinta dan bahan premium.</p>
        <router-link to="/products" class="btn-primary text-lg py-3 px-8 inline-block">
          Lihat Menu Kami
        </router-link>
      </div>
    </section>

    <!-- Categories -->
    <section class="max-w-7xl mx-auto px-4 py-12">
      <h2 class="font-display text-3xl font-bold text-center text-amber-900 mb-8">Kategori Produk</h2>
      <div class="grid grid-cols-3 gap-4 max-w-lg mx-auto">
        <button v-for="cat in categories" :key="cat.name" @click="goToCategory(cat.name)"
          class="card p-6 text-center hover:bg-amber-50 cursor-pointer transition-colors">
          <div class="text-4xl mb-2">{{ cat.icon }}</div>
          <div class="font-semibold text-gray-700">{{ cat.name }}</div>
        </button>
      </div>
    </section>

    <!-- Featured Products -->
    <section class="max-w-7xl mx-auto px-4 pb-16">
      <h2 class="font-display text-3xl font-bold text-center text-amber-900 mb-8">Produk Unggulan</h2>
      <div v-if="loading" class="text-center py-12 text-gray-400">Memuat produk...</div>
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <ProductCard v-for="p in products" :key="p.id" :product="p" />
      </div>
      <div class="text-center mt-8">
        <router-link to="/products" class="btn-secondary">Lihat Semua Produk</router-link>
      </div>
    </section>

    <!-- Features -->
    <section class="bg-amber-900 text-white py-12">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
        <div v-for="f in features" :key="f.title">
          <div class="text-4xl mb-3">{{ f.icon }}</div>
          <h3 class="font-semibold text-lg mb-1">{{ f.title }}</h3>
          <p class="text-amber-300 text-sm">{{ f.desc }}</p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/api'
import ProductCard from '@/components/user/ProductCard.vue'

const router = useRouter()
const products = ref([])
const loading = ref(true)

const categories = [
  { name: 'Cake', icon: '🎂' },
  { name: 'Pastry', icon: '🥐' },
  { name: 'Cookies', icon: '🍪' },
]

const features = [
  { icon: '🧁', title: 'Bahan Premium', desc: 'Hanya menggunakan bahan-bahan berkualitas tinggi' },
  { icon: '👩‍🍳', title: 'Buatan Tangan', desc: 'Setiap kue dibuat dengan penuh perhatian' },
  { icon: '🚚', title: 'Pengiriman Cepat', desc: 'Diantar segar ke pintu rumah Anda' },
]

onMounted(async () => {
  const res = await api.get('/products')
  products.value = res.data.slice(0, 8)
  loading.value = false
})

function goToCategory(name) {
  router.push({ path: '/products', query: { category: name } })
}
</script>
