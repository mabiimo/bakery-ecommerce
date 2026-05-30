<template>
  <nav class="bg-white shadow-sm sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-16">
        <!-- Logo -->
        <router-link to="/" class="flex items-center gap-2">
          <span class="text-2xl">🎂</span>
          <span class="font-display text-xl font-bold text-amber-700">Sweet Bakery</span>
        </router-link>

        <!-- Nav Links -->
        <div class="hidden md:flex items-center gap-6">
          <router-link to="/" class="text-gray-600 hover:text-amber-600 transition-colors">Beranda</router-link>
          <router-link to="/products" class="text-gray-600 hover:text-amber-600 transition-colors">Produk</router-link>
        </div>

        <!-- Right side -->
        <div class="flex items-center gap-4">
          <!-- Cart -->
          <router-link v-if="auth.isLoggedIn" to="/cart" class="relative p-2 text-gray-600 hover:text-amber-600">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"/>
            </svg>
            <span v-if="cart.totalItems > 0" class="absolute -top-1 -right-1 bg-amber-500 text-white text-xs w-5 h-5 rounded-full flex items-center justify-center font-bold">
              {{ cart.totalItems }}
            </span>
          </router-link>

          <!-- User menu -->
          <div v-if="auth.isLoggedIn" class="relative" @click.outside="menuOpen = false">
            <button @click="menuOpen = !menuOpen" class="flex items-center gap-2 text-gray-700 hover:text-amber-600">
              <img v-if="auth.user?.avatar_url" :src="auth.user.avatar_url" class="w-8 h-8 rounded-full" />
              <div v-else class="w-8 h-8 rounded-full bg-amber-200 flex items-center justify-center text-amber-700 font-bold text-sm">
                {{ auth.user?.full_name?.[0]?.toUpperCase() }}
              </div>
              <span class="hidden md:block text-sm font-medium">{{ auth.user?.full_name }}</span>
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
            </button>
            <div v-if="menuOpen" class="absolute right-0 mt-2 w-48 bg-white rounded-xl shadow-lg border border-gray-100 py-1 z-50">
              <router-link to="/orders" class="flex items-center gap-2 px-4 py-2 text-sm text-gray-700 hover:bg-amber-50" @click="menuOpen = false">
                📦 Pesanan Saya
              </router-link>
              <router-link v-if="auth.isAdmin" to="/admin" class="flex items-center gap-2 px-4 py-2 text-sm text-gray-700 hover:bg-amber-50" @click="menuOpen = false">
                ⚙️ Admin Panel
              </router-link>
              <hr class="my-1 border-gray-100" />
              <button @click="handleLogout" class="flex items-center gap-2 w-full px-4 py-2 text-sm text-red-600 hover:bg-red-50">
                🚪 Keluar
              </button>
            </div>
          </div>
          <div v-else class="flex items-center gap-2">
            <router-link to="/login" class="btn-secondary py-1.5 px-4 text-sm">Masuk</router-link>
            <router-link to="/register" class="btn-primary py-1.5 px-4 text-sm">Daftar</router-link>
          </div>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'

const auth = useAuthStore()
const cart = useCartStore()
const router = useRouter()
const menuOpen = ref(false)

function handleLogout() {
  auth.logout()
  cart.reset()
  menuOpen.value = false
  router.push('/')
}
</script>
