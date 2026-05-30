import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api'

export const useCartStore = defineStore('cart', () => {
  const items = ref([])

  const totalItems = computed(() => items.value.reduce((sum, i) => sum + i.quantity, 0))
  const totalPrice = computed(() => items.value.reduce((sum, i) => sum + i.product.price * i.quantity, 0))

  async function fetchCart() {
    const res = await api.get('/cart')
    items.value = res.data
  }

  async function addItem(product_id, quantity = 1) {
    await api.post('/cart', { product_id, quantity })
    await fetchCart()
  }

  async function updateItem(item_id, quantity) {
    await api.put(`/cart/${item_id}`, { quantity })
    await fetchCart()
  }

  async function removeItem(item_id) {
    await api.delete(`/cart/${item_id}`)
    await fetchCart()
  }

  async function clearCart() {
    await api.delete('/cart')
    items.value = []
  }

  function reset() {
    items.value = []
  }

  return { items, totalItems, totalPrice, fetchCart, addItem, updateItem, removeItem, clearCart, reset }
})
