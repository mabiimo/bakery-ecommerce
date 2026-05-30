<template>
  <div class="max-w-5xl mx-auto px-4 py-10">
    <div v-if="loading" class="text-center py-20 text-gray-400">Memuat...</div>
    <div v-else-if="product" class="grid grid-cols-1 md:grid-cols-2 gap-10">
      <div class="rounded-2xl overflow-hidden bg-amber-50 h-80">
        <img v-if="product.image_url" :src="product.image_url" :alt="product.name" class="w-full h-full object-cover" />
        <div v-else class="w-full h-full flex items-center justify-center text-8xl">🎂</div>
      </div>
      <div>
        <span class="badge bg-amber-100 text-amber-800 mb-3">{{ product.category }}</span>
        <h1 class="font-display text-4xl font-bold text-gray-900 mb-3">{{ product.name }}</h1>
        <p class="text-gray-600 mb-6">{{ product.description }}</p>
        <p class="text-3xl font-bold text-amber-700 mb-2">{{ formatPrice(product.price) }}</p>
        <p class="text-sm text-gray-500 mb-6">Stok: <span :class="product.stock > 5 ? 'text-green-600' : 'text-orange-500'" class="font-medium">{{ product.stock }} tersisa</span></p>

        <div class="flex items-center gap-4 mb-6">
          <div class="flex items-center border border-gray-200 rounded-lg overflow-hidden">
            <button @click="qty > 1 && qty--" class="px-3 py-2 hover:bg-gray-50 text-lg">−</button>
            <span class="px-4 py-2 font-medium">{{ qty }}</span>
            <button @click="qty < product.stock && qty++" class="px-3 py-2 hover:bg-gray-50 text-lg">+</button>
          </div>
        </div>

        <button @click="addToCart" :disabled="product.stock === 0 || loading" class="btn-primary py-3 px-8 w-full text-lg">
          {{ product.stock === 0 ? 'Stok Habis' : '🛒 Tambah ke Keranjang' }}
        </button>
        <router-link to="/products" class="block text-center text-amber-600 hover:underline mt-4 text-sm">
          ← Kembali ke Produk
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'
import api from '@/api'

const route = useRoute()
const router = useRouter()
const toast = useToast()
const auth = useAuthStore()
const cart = useCartStore()

const product = ref(null)
const loading = ref(true)
const qty = ref(1)

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

onMounted(async () => {
  const res = await api.get(`/products/${route.params.id}`)
  product.value = res.data
  loading.value = false
})

async function addToCart() {
  if (!auth.isLoggedIn) { router.push('/login'); return }
  try {
    await cart.addItem(product.value.id, qty.value)
    toast.success('Ditambahkan ke keranjang!')
  } catch (e) {
    toast.error(e.response?.data?.detail || 'Gagal menambahkan')
  }
}
</script>
