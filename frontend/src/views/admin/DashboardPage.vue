<template>
  <div class="p-8">
    <h1 class="font-display text-3xl font-bold text-gray-800 mb-8">Dashboard</h1>

    <div v-if="loading" class="text-center py-20 text-gray-400">Memuat data...</div>
    <div v-else>
      <!-- Stats cards -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div v-for="stat in stats" :key="stat.label" class="bg-white rounded-2xl shadow-sm p-6">
          <p class="text-gray-500 text-sm mb-1">{{ stat.label }}</p>
          <p class="text-3xl font-bold" :class="stat.color">{{ stat.value }}</p>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- Top Products -->
        <div class="bg-white rounded-2xl shadow-sm p-6">
          <h2 class="font-semibold text-lg text-gray-800 mb-4">🏆 Produk Terlaris</h2>
          <div v-if="revenue.top_products.length === 0" class="text-gray-400 text-sm">Belum ada data penjualan</div>
          <div v-else class="space-y-3">
            <div v-for="(p, i) in revenue.top_products" :key="p.name" class="flex items-center gap-3">
              <span class="text-2xl font-bold text-amber-200 w-8">{{ i + 1 }}</span>
              <div class="flex-1">
                <p class="font-medium text-gray-800">{{ p.name }}</p>
                <p class="text-sm text-gray-500">{{ p.quantity }} terjual</p>
              </div>
              <p class="font-bold text-amber-700">{{ formatPrice(p.revenue) }}</p>
            </div>
          </div>
        </div>

        <!-- Monthly Revenue -->
        <div class="bg-white rounded-2xl shadow-sm p-6">
          <h2 class="font-semibold text-lg text-gray-800 mb-4">📅 Revenue per Bulan</h2>
          <div v-if="revenue.monthly_revenue.length === 0" class="text-gray-400 text-sm">Belum ada data</div>
          <div v-else class="space-y-3">
            <div v-for="m in revenue.monthly_revenue.slice(0, 6)" :key="m.month" class="flex items-center gap-3">
              <span class="text-sm text-gray-500 w-20">{{ m.month }}</span>
              <div class="flex-1 bg-gray-100 rounded-full h-3">
                <div class="bg-amber-500 h-3 rounded-full" :style="{ width: barWidth(m.revenue) }"></div>
              </div>
              <span class="text-sm font-medium text-gray-700 w-32 text-right">{{ formatPrice(m.revenue) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '@/api'

const revenue = ref({ total_revenue: 0, total_orders: 0, paid_orders: 0, pending_orders: 0, top_products: [], monthly_revenue: [] })
const loading = ref(true)

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

const stats = computed(() => [
  { label: 'Total Revenue', value: formatPrice(revenue.value.total_revenue), color: 'text-green-600' },
  { label: 'Total Pesanan', value: revenue.value.total_orders, color: 'text-blue-600' },
  { label: 'Pesanan Dibayar', value: revenue.value.paid_orders, color: 'text-purple-600' },
  { label: 'Menunggu Bayar', value: revenue.value.pending_orders, color: 'text-orange-500' },
])

const maxRevenue = computed(() => Math.max(...revenue.value.monthly_revenue.map(m => m.revenue), 1))
function barWidth(rev) { return `${(rev / maxRevenue.value) * 100}%` }

onMounted(async () => {
  const res = await api.get('/orders/admin/revenue')
  revenue.value = res.data
  loading.value = false
})
</script>
