<template>
  <div class="p-8">
    <h1 class="font-display text-3xl font-bold text-gray-800 mb-8">Manajemen Pesanan</h1>

    <!-- Filter -->
    <div class="flex gap-3 mb-6 flex-wrap">
      <button v-for="s in statusFilters" :key="s.value"
        @click="filterStatus = s.value"
        :class="['px-4 py-2 rounded-full text-sm font-medium transition-colors',
          filterStatus === s.value ? 'bg-amber-600 text-white' : 'bg-white text-gray-600 border border-gray-200 hover:bg-amber-50']">
        {{ s.label }}
      </button>
    </div>

    <div class="bg-white rounded-2xl shadow-sm overflow-hidden">
      <div v-if="loading" class="text-center py-20 text-gray-400">Memuat...</div>
      <table v-else class="w-full">
        <thead class="bg-gray-50 text-gray-600 text-sm">
          <tr>
            <th class="text-left px-6 py-4">#</th>
            <th class="text-left px-6 py-4">Pelanggan</th>
            <th class="text-left px-6 py-4">Total</th>
            <th class="text-left px-6 py-4">Status</th>
            <th class="text-left px-6 py-4">Tanggal</th>
            <th class="text-left px-6 py-4">Aksi</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-50">
          <tr v-for="o in filtered" :key="o.id" class="hover:bg-gray-50 transition-colors">
            <td class="px-6 py-4 font-medium text-gray-800">#{{ o.id }}</td>
            <td class="px-6 py-4 text-gray-600">{{ o.user_id }}</td>
            <td class="px-6 py-4 font-bold text-amber-700">{{ formatPrice(o.total_amount) }}</td>
            <td class="px-6 py-4">
              <select v-model="o.status" @change="updateStatus(o)" class="text-xs border border-gray-200 rounded-lg px-2 py-1 focus:outline-none focus:ring-1 focus:ring-amber-400">
                <option v-for="s in statusOptions" :key="s" :value="s">{{ statusLabel(s) }}</option>
              </select>
            </td>
            <td class="px-6 py-4 text-gray-500 text-sm">{{ formatDate(o.created_at) }}</td>
            <td class="px-6 py-4">
              <button @click="viewOrder(o)" class="text-amber-600 hover:underline text-sm">Detail</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Order Detail Modal -->
    <div v-if="selectedOrder" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-2xl shadow-xl w-full max-w-lg max-h-[90vh] overflow-y-auto">
        <div class="p-6 border-b flex justify-between items-center">
          <h2 class="font-semibold text-lg">Pesanan #{{ selectedOrder.id }}</h2>
          <button @click="selectedOrder = null" class="text-gray-400 hover:text-gray-600 text-xl">✕</button>
        </div>
        <div class="p-6 space-y-4">
          <div>
            <p class="text-sm text-gray-500">Alamat Pengiriman</p>
            <p class="font-medium">{{ selectedOrder.shipping_address }}</p>
          </div>
          <div v-if="selectedOrder.notes">
            <p class="text-sm text-gray-500">Catatan</p>
            <p>{{ selectedOrder.notes }}</p>
          </div>
          <div>
            <p class="text-sm text-gray-500 mb-2">Item</p>
            <div v-for="item in selectedOrder.items" :key="item.id" class="flex justify-between items-center py-2 border-b border-gray-50">
              <div>
                <p class="font-medium">{{ item.product.name }}</p>
                <p class="text-sm text-gray-500">{{ formatPrice(item.unit_price) }} × {{ item.quantity }}</p>
              </div>
              <p class="font-bold">{{ formatPrice(item.unit_price * item.quantity) }}</p>
            </div>
          </div>
          <div class="bg-amber-50 rounded-lg p-4 flex justify-between">
            <span class="font-semibold">Total</span>
            <span class="font-bold text-amber-700 text-xl">{{ formatPrice(selectedOrder.total_amount) }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import api from '@/api'

const toast = useToast()
const orders = ref([])
const loading = ref(true)
const filterStatus = ref('')
const selectedOrder = ref(null)

const statusOptions = ['pending', 'paid', 'processing', 'completed', 'cancelled']
const statusFilters = [
  { value: '', label: 'Semua' },
  { value: 'pending', label: 'Menunggu' },
  { value: 'paid', label: 'Dibayar' },
  { value: 'processing', label: 'Diproses' },
  { value: 'completed', label: 'Selesai' },
  { value: 'cancelled', label: 'Dibatalkan' },
]

const filtered = computed(() =>
  filterStatus.value ? orders.value.filter(o => o.status === filterStatus.value) : orders.value
)

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}
function formatDate(d) {
  return new Date(d).toLocaleDateString('id-ID', { day: 'numeric', month: 'short', year: 'numeric' })
}
function statusLabel(s) {
  const m = { pending: 'Menunggu', paid: 'Dibayar', processing: 'Diproses', completed: 'Selesai', cancelled: 'Dibatalkan' }
  return m[s] || s
}

async function updateStatus(order) {
  try {
    await api.put(`/orders/${order.id}/status`, { status: order.status })
    toast.success('Status diperbarui!')
  } catch {
    toast.error('Gagal update status')
  }
}

function viewOrder(o) {
  selectedOrder.value = o
}

onMounted(async () => {
  const res = await api.get('/orders')
  orders.value = res.data
  loading.value = false
})
</script>
