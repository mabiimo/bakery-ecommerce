<template>
  <div id="app">
    <Navbar v-if="!isAdminRoute" />
    <AdminLayout v-if="isAdminRoute" />
    <main v-else class="min-h-screen">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
    <Footer v-if="!isAdminRoute" />
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'
import Navbar from '@/components/common/Navbar.vue'
import Footer from '@/components/common/Footer.vue'
import AdminLayout from '@/components/admin/AdminLayout.vue'

const route = useRoute()
const auth = useAuthStore()
const cart = useCartStore()

const isAdminRoute = computed(() => route.path.startsWith('/admin'))

onMounted(async () => {
  if (auth.isLoggedIn) {
    await auth.fetchMe()
    await cart.fetchCart()
  }
})
</script>
