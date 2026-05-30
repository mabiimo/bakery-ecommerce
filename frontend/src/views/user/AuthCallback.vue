<template>
  <div class="min-h-screen flex items-center justify-center">
    <div class="text-center">
      <div class="text-5xl mb-4">🎂</div>
      <p class="text-gray-600">Memproses login...</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'
import { useToast } from 'vue-toastification'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const cart = useCartStore()
const toast = useToast()

onMounted(async () => {
  const token = route.query.token
  if (token) {
    auth.setToken(token)
    await auth.fetchMe()
    await cart.fetchCart()
    toast.success('Berhasil masuk dengan Google!')
    router.push(auth.isAdmin ? '/admin' : '/')
  } else {
    toast.error('Login gagal')
    router.push('/login')
  }
})
</script>
