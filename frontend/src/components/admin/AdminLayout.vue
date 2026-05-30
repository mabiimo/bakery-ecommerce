<template>
  <div class="flex min-h-screen bg-gray-100">
    <!-- Sidebar -->
    <aside class="w-64 bg-amber-900 text-amber-100 flex flex-col">
      <div class="p-6 border-b border-amber-800">
        <div class="flex items-center gap-2">
          <span class="text-2xl">🎂</span>
          <div>
            <p class="font-display font-bold text-white">Sweet Bakery</p>
            <p class="text-xs text-amber-400">Admin Panel</p>
          </div>
        </div>
      </div>
      <nav class="flex-1 p-4 space-y-1">
        <router-link v-for="link in navLinks" :key="link.to" :to="link.to"
          class="flex items-center gap-3 px-4 py-3 rounded-lg transition-colors hover:bg-amber-800"
          active-class="bg-amber-800 text-white font-medium">
          <span>{{ link.icon }}</span>
          <span>{{ link.label }}</span>
        </router-link>
      </nav>
      <div class="p-4 border-t border-amber-800">
        <div class="flex items-center gap-3 mb-3">
          <div class="w-8 h-8 rounded-full bg-amber-700 flex items-center justify-center text-sm font-bold">
            {{ auth.user?.full_name?.[0]?.toUpperCase() }}
          </div>
          <div>
            <p class="text-sm font-medium text-white">{{ auth.user?.full_name }}</p>
            <p class="text-xs text-amber-400">Administrator</p>
          </div>
        </div>
        <router-link to="/" class="block text-xs text-amber-400 hover:text-amber-200 mb-1">← Kembali ke Toko</router-link>
        <button @click="logout" class="text-xs text-red-400 hover:text-red-200">🚪 Keluar</button>
      </div>
    </aside>

    <!-- Main content -->
    <main class="flex-1 overflow-auto">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'

const auth = useAuthStore()
const cart = useCartStore()
const router = useRouter()

const navLinks = [
  { to: '/admin/dashboard', icon: '📊', label: 'Dashboard' },
  { to: '/admin/products', icon: '🎂', label: 'Produk' },
  { to: '/admin/orders', icon: '📦', label: 'Pesanan' },
]

function logout() {
  auth.logout()
  cart.reset()
  router.push('/login')
}
</script>
