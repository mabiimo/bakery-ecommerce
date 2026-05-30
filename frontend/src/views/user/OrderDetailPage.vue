<template>
  <div class="max-w-2xl mx-auto px-4 py-10">
    <div v-if="loading" class="text-center py-20 text-gray-400">Memuat...</div>
    <div v-else-if="order">
      <div class="flex items-center gap-3 mb-6">
        <router-link to="/orders" class="text-amber-600 hover:underline text-sm">← Kembali</router-link>
      </div>
      <div class="card p-6">
        <div class="flex justify-between items-start mb-6">
          <div>
            <h1 class="font-display text-2xl font-bold text-gray-900">Pesanan #{{ order.id }}</h1>
            <p class="text-gray-500 text-sm">{{ formatDate(order.created_at) }}</p>
          </div>
          <span :class="statusClass(order.status)" class="badge text-sm">{{ statusLabel(order.status) }}</span>
        </div>

        <div class="border-t border-b py-4 mb-4">
          <h2 class="font-semibold text-gray-700 mb-3">Item Pesanan</h2>
          <div v-for="item in order.items" :key="item.id" class="flex justify-between items-center py-2">
            <div class="flex items-center gap-3">
              <div class="w-12 h-12 rounded-lg overflow-hidden bg-amber-50">
                <img v-if="item.product.image_url" :src="item.product.image_url" class="w-full h-full object-cover" />
                <div v-else class="w-full h-full flex items-center justify-center text-xl">🎂</div>
              </div>
              <div>
                <p class="font-medium text-gray-800">{{ item.product.name }}</p>
                <p class="text-sm text-gray-500">{{ formatPrice(item.unit_price) }} × {{ item.quantity }}</p>
              </div>
            </div>
            <p class="font-semibold">{{ formatPrice(item.unit_price * item.quantity) }}</p>
          </div>
        </div>

        <div class="space-y-2 mb-4">
          <div class="flex justify-between text-gray-600">
            <span>Alamat Pengiriman</span>
            <span class="text-right max-w-xs">{{ order.shipping_address }}</span>
          </div>
          <div v-if="order.notes" class="flex justify-between text-gray-600">
            <span>Catatan</span>
            <span>{{ order.notes }}</span>
          </div>
        </div>

        <div class="bg-amber-50 rounded-lg p-4 flex justify-between items-center">
          <span class="font-semibold text-gray-700">Total Pembayaran</span>
          <span class="text-2xl font-bold text-amber-700">{{ formatPrice(order.total_amount) }}</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/api'

const route = useRoute()
const order = ref(null)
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
  const res = await api.get(`/orders/${route.params.id}`)
  order.value = res.data
  loading.value = false
})
</script>
