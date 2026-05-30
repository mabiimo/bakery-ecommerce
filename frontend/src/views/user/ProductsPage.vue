<template>
  <div class="max-w-7xl mx-auto px-4 py-10">
    <h1 class="font-display text-4xl font-bold text-amber-900 mb-2">Menu Kami</h1>
    <p class="text-gray-500 mb-8">Pilih kue lezat pilihan Anda</p>

    <!-- Filters -->
    <div class="flex flex-wrap gap-3 mb-8">
      <button v-for="cat in ['Semua', 'Cake', 'Pastry', 'Cookies']" :key="cat"
        @click="selectedCategory = cat === 'Semua' ? '' : cat"
        :class="['px-4 py-2 rounded-full text-sm font-medium transition-colors',
          (selectedCategory === (cat === 'Semua' ? '' : cat))
            ? 'bg-amber-600 text-white'
            : 'bg-white text-gray-700 hover:bg-amber-50 border border-gray-200']">
        {{ cat }}
      </button>
      <input v-model="search" type="text" placeholder="Cari kue..." class="input-field max-w-xs" />
    </div>

    <div v-if="loading" class="text-center py-20 text-gray-400 text-xl">Memuat produk... 🎂</div>
    <div v-else-if="filtered.length === 0" class="text-center py-20 text-gray-400">
      <div class="text-5xl mb-4">🔍</div>
      <p>Produk tidak ditemukan</p>
    </div>
    <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
      <ProductCard v-for="p in filtered" :key="p.id" :product="p" />
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import api from '@/api'
import ProductCard from '@/components/user/ProductCard.vue'

const route = useRoute()
const products = ref([])
const loading = ref(true)
const selectedCategory = ref(route.query.category || '')
const search = ref('')

const filtered = computed(() => {
  return products.value.filter(p => {
    const matchCat = !selectedCategory.value || p.category === selectedCategory.value
    const matchSearch = !search.value || p.name.toLowerCase().includes(search.value.toLowerCase())
    return matchCat && matchSearch
  })
})

onMounted(async () => {
  const res = await api.get('/products')
  products.value = res.data
  loading.value = false
})
</script>
