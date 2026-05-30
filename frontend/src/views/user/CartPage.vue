<template>
  <div class="max-w-4xl mx-auto px-4 py-10">
    <h1 class="font-display text-3xl font-bold text-amber-900 mb-8">Keranjang Belanja</h1>

    <div v-if="cart.items.length === 0" class="text-center py-20">
      <div class="text-6xl mb-4">🛒</div>
      <p class="text-gray-500 text-lg mb-6">Keranjang Anda masih kosong</p>
      <router-link to="/products" class="btn-primary">Mulai Belanja</router-link>
    </div>

    <div v-else class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- Items -->
      <div class="lg:col-span-2 space-y-4">
        <div v-for="item in cart.items" :key="item.id" class="card p-4 flex gap-4">
          <div class="w-20 h-20 rounded-lg overflow-hidden bg-amber-50 flex-shrink-0">
            <img v-if="item.product.image_url" :src="item.product.image_url" class="w-full h-full object-cover" />
            <div v-else class="w-full h-full flex items-center justify-center text-3xl">🎂</div>
          </div>
          <div class="flex-1">
            <h3 class="font-semibold text-gray-800">{{ item.product.name }}</h3>
            <p class="text-amber-700 font-bold">{{ formatPrice(item.product.price) }}</p>
            <div class="flex items-center gap-3 mt-2">
              <div class="flex items-center border border-gray-200 rounded-lg overflow-hidden text-sm">
                <button @click="updateQty(item, item.quantity - 1)" class="px-2 py-1 hover:bg-gray-50">−</button>
                <span class="px-3">{{ item.quantity }}</span>
                <button @click="updateQty(item, item.quantity + 1)" class="px-2 py-1 hover:bg-gray-50">+</button>
              </div>
              <button @click="removeItem(item.id)" class="text-red-400 hover:text-red-600 text-sm">Hapus</button>
            </div>
          </div>
          <div class="text-right font-bold text-gray-800">
            {{ formatPrice(item.product.price * item.quantity) }}
          </div>
        </div>
      </div>

      <!-- Summary -->
      <div class="card p-6 h-fit">
        <h2 class="font-semibold text-lg mb-4">Ringkasan</h2>
        <div class="flex justify-between text-gray-600 mb-2">
          <span>Subtotal ({{ cart.totalItems }} item)</span>
          <span>{{ formatPrice(cart.totalPrice) }}</span>
        </div>
        <div class="flex justify-between text-gray-600 mb-4">
          <span>Pengiriman</span>
          <span class="text-green-600">Gratis</span>
        </div>
        <hr class="mb-4" />
        <div class="flex justify-between font-bold text-lg mb-6">
          <span>Total</span>
          <span class="text-amber-700">{{ formatPrice(cart.totalPrice) }}</span>
        </div>
        <router-link to="/checkout" class="btn-primary block text-center py-3">
          Lanjut ke Checkout
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useToast } from 'vue-toastification'
import { useCartStore } from '@/store/cart'

const cart = useCartStore()
const toast = useToast()

function formatPrice(v) {
  return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(v)
}

async function updateQty(item, qty) {
  try {
    await cart.updateItem(item.id, qty)
  } catch (e) {
    toast.error(e.response?.data?.detail || 'Gagal update')
  }
}

async function removeItem(id) {
  await cart.removeItem(id)
  toast.info('Item dihapus dari keranjang')
}
</script>
