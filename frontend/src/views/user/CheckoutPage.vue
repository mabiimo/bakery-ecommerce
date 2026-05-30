<template>
  <div class="max-w-4xl mx-auto px-4 py-10">
    <h1 class="font-display text-3xl font-bold text-amber-900 mb-8">Checkout</h1>

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- Form -->
      <div class="lg:col-span-2">
        <div class="card p-6">
          <h2 class="font-semibold text-lg mb-4">Informasi Pengiriman</h2>
          <form @submit.prevent="handleCheckout" class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Alamat Lengkap</label>
              <textarea v-model="form.shipping_address" class="input-field" rows="3"
                placeholder="Jl. Contoh No. 123, Kelurahan, Kecamatan, Kota, Kode Pos" required></textarea>
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Catatan (opsional)</label>
              <textarea v-model="form.notes" class="input-field" rows="2" placeholder="Catatan untuk pesanan Anda..."></textarea>
            </div>
            <p v-if="error" class="text-red-500 text-sm">{{ error }}</p>
            <button type="submit" :disabled="loading" class="btn-primary w-full py-3 text-lg">
              {{ loading ? 'Memproses...' : '💳 Lanjut ke Pembayaran' }}
            </button>
          </form>
        </div>
      </div>

      <!-- Order Summary -->
      <div class="card p-6 h-fit">
        <h2 class="font-semibold text-lg mb-4">Pesanan</h2>
        <div v-for="item in cart.items" :key="item.id" class="flex justify-between text-sm text-gray-600 mb-2">
          <span>{{ item.product.name }} × {{ item.quantity }}</span>
          <span>{{ formatPrice(item.product.price * item.quantity) }}</span>
        </div>
        <hr class="my-3" />
        <div class="flex justify-between font-bold text-lg">
          <span>Total</span>
          <span class="text-amber-700">{{ formatPrice(cart.totalPrice) }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import { useCartStore } from '@/store/cart'
import api from '@/api'

const cart = useCartStore()
const router = useRouter()
const toast = useToast()

const form = ref({ shipping_address: '', notes: '' })
const loading = ref(false)
const error = ref('')

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

async function handleCheckout() {
  loading.value = true
  error.value = ''
  try {
    const res = await api.post('/orders/checkout', form.value)
    await cart.fetchCart()
    router.push(`/payment/${res.data.order_id}?client_secret=${res.data.client_secret || ''}&total=${res.data.total_amount}`)
  } catch (e) {
    error.value = e.response?.data?.detail || 'Checkout gagal'
  } finally {
    loading.value = false
  }
}
</script>
