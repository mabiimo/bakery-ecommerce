<template>
  <div class="max-w-4xl mx-auto px-4 py-10">
    <h1 class="font-display text-3xl font-bold text-amber-900 mb-8">Pesanan Saya</h1>

    <div v-if="loading" class="text-center py-20 text-gray-400">Memuat...</div>
    <div v-else-if="orders.length === 0" class="text-center py-20">
      <div class="text-6xl mb-4">📦</div>
      <p class="text-gray-500 mb-4">Belum ada pesanan</p>
      <router-link to="/products" class="btn-primary">Belanja Sekarang</router-link>
    </div>
    <div v-else class="space-y-4">
      <div v-for="order in orders" :key="order.id" class="card p-5">
        <div class="flex items-start justify-between mb-3">
          <div>
            <p class="font-semibold text-gray-800">Pesanan #{{ order.id }}</p>
            <p class="text-sm text-gray-500">{{ formatDate(order.created_at) }}</p>
          </div>
          <span :class="statusClass(order.status)" class="badge">{{ statusLabel(order.status) }}</span>
        </div>
        <div class="flex gap-2 flex-wrap mb-3">
          <span v-for="item in order.items" :key="item.id" class="text-sm text-gray-600 bg-gray-50 px-2 py-1 rounded">
            {{ item.product.name }} × {{ item.quantity }}
          </span>
        </div>
        <div class="flex items-center justify-between">
          <p class="font-bold text-amber-700">{{ formatPrice(order.total_amount) }}</p>
          <router-link :to="`/orders/${order.id}`" class="text-amber-600 hover:underline text-sm">Detail →</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '@/api'

const orders = ref([])
const loading = ref(true)

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}
function formatDate(d) {
  return new Date(d).toLocaleDateString('id-ID', { day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}
function statusClass(s) {
  const m = { pending: 'bg-yellow-100 text-yellow-700', paid: 'bg-blue-100 text-blue-700', processing: 'bg-purple-100 text-purple-700', completed: 'bg-green-100 text-green-700', cancelled: 'bg-red-100 text-red-700' }
  return m[s] || 'bg-gray-100 text-gray-700'
}
function statusLabel(s) {
  const m = { pending: 'Menunggu', paid: 'Dibayar', processing: 'Diproses', completed: 'Selesai', cancelled: 'Dibatalkan' }
  return m[s] || s
}

onMounted(async () => {
  const res = await api.get('/orders/my')
  orders.value = res.data
  loading.value = false
})
</script>
