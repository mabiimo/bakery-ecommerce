<template>
  <div class="max-w-lg mx-auto px-4 py-10">
    <h1 class="font-display text-3xl font-bold text-amber-900 mb-8 text-center">Pembayaran</h1>

    <div class="card p-8">
      <div class="text-center mb-6">
        <div class="text-5xl mb-3">💳</div>
        <p class="text-gray-600">Pesanan #{{ orderId }}</p>
        <p class="text-2xl font-bold text-amber-700 mt-1">{{ formatPrice(total) }}</p>
      </div>

      <!-- Stripe Card Element -->
      <div v-if="clientSecret" id="payment-form" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Detail Kartu</label>
          <div id="card-element" class="input-field py-3"></div>
          <div id="card-errors" class="text-red-500 text-sm mt-1"></div>
        </div>
        <button @click="handleStripePayment" :disabled="paymentLoading" class="btn-primary w-full py-3">
          {{ paymentLoading ? 'Memproses...' : 'Bayar Sekarang' }}
        </button>
      </div>

      <!-- Fallback: Manual confirm (for demo/testing without Stripe) -->
      <div v-else class="space-y-4">
        <div class="bg-amber-50 border border-amber-200 rounded-lg p-4 text-sm text-amber-800">
          <p class="font-semibold mb-1">⚙️ Mode Demo</p>
          <p>Stripe belum dikonfigurasi. Klik tombol di bawah untuk simulasi pembayaran berhasil.</p>
        </div>
        <div class="border border-gray-200 rounded-lg p-4 space-y-3">
          <p class="text-sm font-medium text-gray-600">Informasi Pembayaran:</p>
          <div class="grid grid-cols-2 gap-2 text-sm">
            <div class="bg-gray-50 rounded p-2"><span class="text-gray-500">No. Pesanan</span><br /><strong>#{{ orderId }}</strong></div>
            <div class="bg-gray-50 rounded p-2"><span class="text-gray-500">Total</span><br /><strong>{{ formatPrice(total) }}</strong></div>
          </div>
        </div>
        <button @click="confirmPayment" :disabled="paymentLoading" class="btn-primary w-full py-3">
          {{ paymentLoading ? 'Memproses...' : '✅ Konfirmasi Pembayaran' }}
        </button>
      </div>

      <router-link to="/orders" class="block text-center text-amber-600 hover:underline mt-4 text-sm">
        Lihat semua pesanan
      </router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import api from '@/api'

const route = useRoute()
const router = useRouter()
const toast = useToast()

const orderId = route.params.orderId
const clientSecret = route.query.client_secret || ''
const total = parseFloat(route.query.total || '0')
const paymentLoading = ref(false)
let stripe = null
let cardElement = null

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

onMounted(async () => {
  if (clientSecret) {
    // Load Stripe.js
    const { loadStripe } = await import('@stripe/stripe-js')
    const stripeKey = import.meta.env.VITE_STRIPE_PK || 'pk_test_placeholder'
    stripe = await loadStripe(stripeKey)
    if (stripe) {
      const elements = stripe.elements()
      cardElement = elements.create('card', {
        style: { base: { fontSize: '16px', color: '#374151' } }
      })
      cardElement.mount('#card-element')
      cardElement.on('change', e => {
        const el = document.getElementById('card-errors')
        el.textContent = e.error ? e.error.message : ''
      })
    }
  }
})

async function handleStripePayment() {
  if (!stripe || !cardElement) return
  paymentLoading.value = true
  const { error, paymentIntent } = await stripe.confirmCardPayment(clientSecret, {
    payment_method: { card: cardElement }
  })
  if (error) {
    toast.error(error.message)
    paymentLoading.value = false
  } else if (paymentIntent.status === 'succeeded') {
    await confirmPayment()
  }
}

async function confirmPayment() {
  paymentLoading.value = true
  try {
    await api.post(`/orders/${orderId}/confirm-payment`)
    toast.success('Pembayaran berhasil! Terima kasih 🎂')
    router.push(`/orders/${orderId}`)
  } catch (e) {
    toast.error('Gagal konfirmasi pembayaran')
  } finally {
    paymentLoading.value = false
  }
}
</script>
