<template>
  <div class="card overflow-hidden group">
    <router-link :to="`/products/${product.id}`">
      <div class="relative h-48 overflow-hidden bg-amber-50">
        <img
          v-if="product.image_url"
          :src="product.image_url"
          :alt="product.name"
          class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
        />
        <div v-else class="w-full h-full flex items-center justify-center text-5xl">🎂</div>
        <span class="absolute top-2 left-2 badge bg-amber-100 text-amber-800">{{ product.category }}</span>
        <span v-if="product.stock <= 5 && product.stock > 0" class="absolute top-2 right-2 badge bg-orange-100 text-orange-700">Sisa {{ product.stock }}</span>
        <span v-if="product.stock === 0" class="absolute top-2 right-2 badge bg-red-100 text-red-700">Habis</span>
      </div>
    </router-link>
    <div class="p-4">
      <router-link :to="`/products/${product.id}`">
        <h3 class="font-semibold text-gray-800 hover:text-amber-700 transition-colors">{{ product.name }}</h3>
      </router-link>
      <p class="text-gray-500 text-sm mt-1 line-clamp-2">{{ product.description }}</p>
      <div class="flex items-center justify-between mt-3">
        <span class="text-amber-700 font-bold text-lg">{{ formatPrice(product.price) }}</span>
        <button
          @click="addToCart"
          :disabled="product.stock === 0 || loading"
          class="btn-primary py-1.5 px-4 text-sm disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {{ loading ? '...' : '+ Keranjang' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useToast } from 'vue-toastification'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'
import { useRouter } from 'vue-router'

const props = defineProps({ product: Object })
const toast = useToast()
const auth = useAuthStore()
const cart = useCartStore()
const router = useRouter()
const loading = ref(false)

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

async function addToCart() {
  if (!auth.isLoggedIn) { router.push('/login'); return }
  loading.value = true
  try {
    await cart.addItem(props.product.id)
    toast.success(`${props.product.name} ditambahkan ke keranjang!`)
  } catch (e) {
    toast.error(e.response?.data?.detail || 'Gagal menambahkan ke keranjang')
  } finally {
    loading.value = false
  }
}
</script>
