<template>
  <div class="p-8">
    <div class="flex items-center justify-between mb-8">
      <h1 class="font-display text-3xl font-bold text-gray-800">Manajemen Produk</h1>
      <button @click="openModal()" class="btn-primary">+ Tambah Produk</button>
    </div>

    <div class="bg-white rounded-2xl shadow-sm overflow-hidden">
      <table class="w-full">
        <thead class="bg-gray-50 text-gray-600 text-sm">
          <tr>
            <th class="text-left px-6 py-4">Produk</th>
            <th class="text-left px-6 py-4">Kategori</th>
            <th class="text-left px-6 py-4">Harga</th>
            <th class="text-left px-6 py-4">Stok</th>
            <th class="text-left px-6 py-4">Status</th>
            <th class="text-left px-6 py-4">Aksi</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-50">
          <tr v-for="p in products" :key="p.id" class="hover:bg-gray-50 transition-colors">
            <td class="px-6 py-4">
              <div class="flex items-center gap-3">
                <div class="w-12 h-12 rounded-lg overflow-hidden bg-amber-50">
                  <img v-if="p.image_url" :src="p.image_url" class="w-full h-full object-cover" />
                  <div v-else class="w-full h-full flex items-center justify-center text-xl">🎂</div>
                </div>
                <p class="font-medium text-gray-800">{{ p.name }}</p>
              </div>
            </td>
            <td class="px-6 py-4 text-gray-600">{{ p.category }}</td>
            <td class="px-6 py-4 font-medium text-amber-700">{{ formatPrice(p.price) }}</td>
            <td class="px-6 py-4">
              <span :class="p.stock <= 5 ? 'text-red-600 font-bold' : 'text-gray-700'">{{ p.stock }}</span>
            </td>
            <td class="px-6 py-4">
              <span :class="p.is_active ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'" class="badge">
                {{ p.is_active ? 'Aktif' : 'Nonaktif' }}
              </span>
            </td>
            <td class="px-6 py-4">
              <div class="flex gap-2">
                <button @click="openModal(p)" class="text-blue-600 hover:underline text-sm">Edit</button>
                <button @click="deleteProduct(p)" class="text-red-500 hover:underline text-sm">Hapus</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-2xl shadow-xl w-full max-w-lg max-h-[90vh] overflow-y-auto">
        <div class="p-6 border-b">
          <h2 class="font-semibold text-lg">{{ editingProduct ? 'Edit Produk' : 'Tambah Produk' }}</h2>
        </div>
        <form @submit.prevent="saveProduct" class="p-6 space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nama Produk</label>
            <input v-model="form.name" class="input-field" required />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Deskripsi</label>
            <textarea v-model="form.description" class="input-field" rows="2"></textarea>
          </div>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Harga (IDR)</label>
              <input v-model.number="form.price" type="number" class="input-field" required min="0" />
            </div>
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-1">Stok</label>
              <input v-model.number="form.stock" type="number" class="input-field" required min="0" />
            </div>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Kategori</label>
            <select v-model="form.category" class="input-field">
              <option value="">Pilih kategori</option>
              <option value="Cake">Cake</option>
              <option value="Pastry">Pastry</option>
              <option value="Cookies">Cookies</option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">URL Gambar</label>
            <input v-model="form.image_url" class="input-field" placeholder="https://..." />
          </div>
          <div v-if="editingProduct" class="flex items-center gap-2">
            <input v-model="form.is_active" type="checkbox" id="is_active" class="rounded" />
            <label for="is_active" class="text-sm text-gray-700">Produk Aktif</label>
          </div>
          <p v-if="error" class="text-red-500 text-sm">{{ error }}</p>
          <div class="flex gap-3 pt-2">
            <button type="button" @click="showModal = false" class="btn-secondary flex-1">Batal</button>
            <button type="submit" :disabled="saving" class="btn-primary flex-1">
              {{ saving ? 'Menyimpan...' : 'Simpan' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import api from '@/api'

const toast = useToast()
const products = ref([])
const showModal = ref(false)
const editingProduct = ref(null)
const saving = ref(false)
const error = ref('')

const emptyForm = () => ({ name: '', description: '', price: 0, stock: 0, category: '', image_url: '', is_active: true })
const form = ref(emptyForm())

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

async function load() {
  const res = await api.get('/products/admin/all')
  products.value = res.data
}

function openModal(p = null) {
  editingProduct.value = p
  form.value = p ? { ...p } : emptyForm()
  error.value = ''
  showModal.value = true
}

async function saveProduct() {
  saving.value = true
  error.value = ''
  try {
    if (editingProduct.value) {
      await api.put(`/products/${editingProduct.value.id}`, form.value)
      toast.success('Produk diperbarui!')
    } else {
      await api.post('/products', form.value)
      toast.success('Produk ditambahkan!')
    }
    showModal.value = false
    await load()
  } catch (e) {
    error.value = e.response?.data?.detail || 'Gagal menyimpan'
  } finally {
    saving.value = false
  }
}

async function deleteProduct(p) {
  if (!confirm(`Hapus produk "${p.name}"?`)) return
  try {
    await api.delete(`/products/${p.id}`)
    toast.success('Produk dihapus')
    await load()
  } catch (e) {
    toast.error('Gagal menghapus produk')
  }
}

onMounted(load)
</script>
