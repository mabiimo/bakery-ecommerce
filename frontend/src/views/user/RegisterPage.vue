<template>
  <div class="min-h-screen flex items-center justify-center px-4 py-12 bg-amber-50">
    <div class="w-full max-w-md">
      <div class="card p-8">
        <div class="text-center mb-8">
          <div class="text-5xl mb-3">🎂</div>
          <h1 class="font-display text-3xl font-bold text-amber-900">Buat Akun</h1>
          <p class="text-gray-500 mt-1">Bergabung dengan Sweet Bakery</p>
        </div>

        <button @click="googleLogin" class="w-full flex items-center justify-center gap-3 border border-gray-200 rounded-lg py-3 px-4 hover:bg-gray-50 transition-colors mb-6">
          <img src="https://www.google.com/favicon.ico" class="w-5 h-5" />
          <span class="font-medium text-gray-700">Daftar dengan Google</span>
        </button>

        <div class="flex items-center gap-3 mb-6">
          <div class="flex-1 h-px bg-gray-200"></div>
          <span class="text-gray-400 text-sm">atau</span>
          <div class="flex-1 h-px bg-gray-200"></div>
        </div>

        <form @submit.prevent="handleRegister" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nama Lengkap</label>
            <input v-model="form.full_name" type="text" class="input-field" placeholder="Nama Anda" required />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
            <input v-model="form.email" type="email" class="input-field" placeholder="email@contoh.com" required />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Password</label>
            <input v-model="form.password" type="password" class="input-field" placeholder="Min. 8 karakter" minlength="6" required />
          </div>
          <p v-if="error" class="text-red-500 text-sm">{{ error }}</p>
          <button type="submit" :disabled="loading" class="btn-primary w-full py-3">
            {{ loading ? 'Memproses...' : 'Buat Akun' }}
          </button>
        </form>

        <p class="text-center text-gray-500 text-sm mt-6">
          Sudah punya akun?
          <router-link to="/login" class="text-amber-600 font-medium hover:underline">Masuk</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from 'vue-toastification'
import { useAuthStore } from '@/store/auth'
import { useCartStore } from '@/store/cart'

const auth = useAuthStore()
const cart = useCartStore()
const router = useRouter()
const toast = useToast()

const form = ref({ full_name: '', email: '', password: '' })
const loading = ref(false)
const error = ref('')

async function handleRegister() {
  loading.value = true
  error.value = ''
  try {
    await auth.register(form.value.email, form.value.full_name, form.value.password)
    await cart.fetchCart()
    toast.success('Akun berhasil dibuat!')
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.detail || 'Gagal membuat akun'
  } finally {
    loading.value = false
  }
}

async function googleLogin() {
  const url = await auth.getGoogleLoginUrl()
  window.location.href = url
}
</script>
